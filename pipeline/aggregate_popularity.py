#!/usr/bin/env python3
"""aggregate_popularity.py — 首页图墙·热门度聚合(nginx日志→JSON)
解析 kayakpedia.cn 访问日志, 统计近N天文章页真实阅读(GET+200, 剔蜘蛛/爬虫/监控UA),
输出 path→views JSON 供 gen_home_cards.py 构建时注入。fail-open: 日志缺失/异常时输出空表。
"""
import argparse, json, re, sys, time
from collections import Counter
from datetime import datetime, timedelta

LINE = re.compile(r'\S+ \S+ \S+ \[([^\]]+)\] "(\w+) ([^" ]+) HTTP/[^"]*" (\d{3}) \S+ "[^"]*" "([^"]*)"')
BOT = re.compile(r'spider|bot|crawl|slurp|curl|wget|python|okhttp|monitor|HeadAre|facebook|preview|feeder|fetch|Charlest|dia', re.I)
ASSET = re.compile(r'\.(jpg|jpeg|png|webp|gif|svg|css|js|json|xml|txt|ico|mp3|mp4|woff2?|ttf|php)(\?|$)', re.I)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', default='/www/wwwlogs/kayakpedia.cn.log')
    ap.add_argument('--days', type=int, default=30)
    ap.add_argument('--out', default=None)
    a = ap.parse_args()
    out = a.out or __import__('os').path.join(__import__('os').path.dirname(__file__), 'home_popularity.json')
    views = Counter()
    days = set()
    n_lines = 0
    since = datetime.now() - timedelta(days=a.days)
    try:
        with open(a.log, encoding='utf-8', errors='ignore') as f:
            for line in f:
                n_lines += 1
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
                if dt < since:
                    continue
                days.add(dt.strftime('%Y-%m-%d'))
                p = path.split('?')[0]
                if ASSET.search(p) or p in ('/', '/index.html'):
                    continue
                if not p.endswith('/'):
                    continue
                key = p.strip('/')
                views[key] += 1
    except FileNotFoundError:
        print(f'HIT: 日志不存在({a.log}), 输出空热度表')
    result = {k: v for k, v in views.most_common()}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    top = list(result.items())[:8]
    print(f'HIT: 日志{n_lines}行, 覆盖{len(days)}天({min(days) if days else "-"}~{max(days) if days else "-"}), 页面热度{len(result)}项, top: {top}')

if __name__ == '__main__':
    main()
