#!/usr/bin/env python3
"""aggregate_popularity.py v2 — 首页图墙·热度增量台账
v1缺陷(施主1212指出): 每次部署从当前nginx日志全量重算, 日志轮转/删除后热度历史断裂。
v2设计: 持久台账(增量折叠+游标续读)——
  - 台账 /www/kayakpedia_stats/views_ledger.json: totals{路径:累计阅读} + daily{路径:{日期:数}} + cursor{inode,offset}
  - 每次运行只处理上次游标之后的新日志行(轮转=换inode/文件变小→从头读新文件, 旧行已折叠不重算)
  - 200+304计一次阅读; 剔蜘蛛/爬虫/监控UA与资产请求; daily桶保留90天(过期修剪, totals永续)
  - 迁移: 首次运行若无台账但有旧版home_popularity.json, 以其为种子(不归零)
  - 输出: home_popularity.json={路径:累计阅读}(gen构建时注入图墙)
fail-open: 日志/台账异常不阻塞部署。
"""
import argparse, json, os, re, sys
from datetime import datetime, timedelta

LINE = re.compile(r'\S+ \S+ \S+ \[([^\]]+)\] "(\w+) ([^" ]+) HTTP/[^"]*" (\d{3}) \S+ "[^"]*" "([^"]*)"')
BOT = re.compile(r'spider|bot|crawl|slurp|curl|wget|python|okhttp|monitor|HeadAre|facebook|preview|feeder|fetch|Charlest|dia', re.I)
ASSET = re.compile(r'\.(jpg|jpeg|png|webp|gif|svg|css|js|json|xml|txt|ico|mp3|mp4|woff2?|ttf|php)(\?|$)', re.I)
STATS_DIR = '/www/kayakpedia_stats'
KEEP_DAYS = 90


def load_ledger(path, seed_path):
    if os.path.exists(path):
        try:
            return json.load(open(path, encoding='utf-8'))
        except Exception:
            pass
    led = {'totals': {}, 'daily': {}, 'cursor': {}}
    # 迁移种子: 旧版全量重算的JSON当作初始累计(避免台账首建归零)
    try:
        seed = json.load(open(seed_path, encoding='utf-8'))
        led['totals'] = dict(seed)
        for k, v in seed.items():
            led['daily'][k] = {}
        print(f'HIT: 以旧热度表为种子迁移{len(seed)}项累计')
    except Exception:
        pass
    return led


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', default='/www/wwwlogs/kayakpedia.cn.log')
    ap.add_argument('--days', type=int, default=30)
    ap.add_argument('--out', default=None)
    ap.add_argument('--ledger', default=os.path.join(STATS_DIR, 'views_ledger.json'))
    ap.add_argument('--seed', default=None)
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    out = a.out or os.path.join(here, 'home_popularity.json')
    seed = a.seed or os.path.join(here, 'home_popularity.json')

    os.makedirs(STATS_DIR, exist_ok=True)
    fresh = not os.path.exists(a.ledger)
    led = load_ledger(a.ledger, seed)
    totals, daily = led.setdefault('totals', {}), led.setdefault('daily', {})
    cur = led.setdefault('cursor', {})
    if fresh and totals and not cur and os.path.exists(a.log):
        # 种子迁移防双计: 种子来自当前日志已处理部分, 游标直接指到EOF, 之后只增量
        st0 = os.stat(a.log)
        cur['inode'], cur['offset'] = st0.st_ino, st0.st_size
        print(f'HIT: 游标初始化至日志EOF(offset={st0.st_size})')

    new_lines = added = 0
    try:
        st = os.stat(a.log)
        inode, size = st.st_ino, st.st_size
        # 游标判定: 同一文件且有游标→续读; 换inode或文件变小(轮转/截断)→从头读新文件
        offset = cur.get('offset', 0) if (cur.get('inode') == inode and cur.get('offset', 0) <= size) else 0
        with open(a.log, 'rb') as f:
            if offset:
                f.seek(offset)
            raw = f.read()
        cur['inode'], cur['offset'] = inode, offset + len(raw)
        for line in raw.decode('utf-8', errors='ignore').splitlines():
            new_lines += 1
            m = LINE.match(line)
            if not m:
                continue
            t, method, path, status, ua = m.groups()
            if method != 'GET' or status not in ('200', '304') or BOT.search(ua):
                # 304=协商缓存命中的重访, 同样是一次真实阅读; 蜘蛛/爬虫/监控UA剔除
                continue
            try:
                dt = datetime.strptime(t.split(' +')[0], '%d/%b/%Y:%H:%M:%S')
            except ValueError:
                continue
            p = path.split('?')[0]
            if ASSET.search(p) or p in ('/', '/index.html') or not p.endswith('/'):
                continue
            key = p.strip('/')
            d = dt.strftime('%Y-%m-%d')
            totals[key] = totals.get(key, 0) + 1
            daily.setdefault(key, {})
            daily[key][d] = daily[key].get(d, 0) + 1
            added += 1
        # daily桶修剪(超KEEP_DAYS天的不参与近期热度, totals已永续)
        horizon = (datetime.now() - timedelta(days=KEEP_DAYS)).strftime('%Y-%m-%d')
        for k in list(daily.keys()):
            for d in list(daily[k].keys()):
                if d < horizon:
                    del daily[k][d]
    except FileNotFoundError:
        print(f'HIT: 日志不存在({a.log}), 台账保持({len(totals)}项累计)')
    except Exception as e:
        print(f'HIT: 解析异常({repr(e)[:80]}), 台账保持')
        sys.exit(0)

    json.dump(led, open(a.ledger, 'w', encoding='utf-8'), ensure_ascii=False)
    result = {k: v for k, v in sorted(totals.items(), key=lambda kv: -kv[1])}
    json.dump(result, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    top = list(result.items())[:6]
    print(f'HIT: 新行{new_lines}·新增文章阅读{added}(累计{len(totals)}路径), top: {top}')

if __name__ == '__main__':
    main()
