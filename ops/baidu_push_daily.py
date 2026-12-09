#!/usr/bin/env python3
"""baidu_push_daily.py — kayakpedia.cn 百度普通收录API每日配额推送(1209立).

每日推送至多quota_per_day条未推送的sitemap URL(首页与目录枢纽优先)。
成功静默exit 0; 失败/异常输出FAIL行(cron deliver weixin直推微信)。
状态=/www/baidu_push_state.json; token=/www/kayakpedia_secrets/baidu_token(600, 密钥零入库不入git)。
配额: 普通收录10条/日(1209实测); 'over quota'=当日耗尽属正常静默收口。
"""

import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
from typing import Any, NoReturn

# 自同步: 仓内正本 → cron执行副本(与其他cron脚本同一纪律)
_MASTER = "/root/workspace/kayak-wiki/ops/baidu_push_daily.py"
try:
    if os.path.realpath(__file__) != os.path.realpath(_MASTER) and os.path.exists(_MASTER):
        if open(_MASTER, "rb").read() != open(__file__, "rb").read():
            shutil.copyfile(_MASTER, __file__)
            sys.stderr.write("self-synced from master; rerun to execute new version\n")
            sys.exit(0)
except Exception:
    pass

TOKEN_PATH = "/www/kayakpedia_secrets/baidu_token"
STATE_PATH = "/www/baidu_push_state.json"
SITEMAP_URL = "https://kayakpedia.cn/sitemap.xml"
PUSH_ENDPOINT = "http://data.zz.baidu.com/urls?site=https://kayakpedia.cn&token={token}"
HUB_FIRST = ["https://kayakpedia.cn/"]
MAX_HUB_DEPTH = 4  # 目录枢纽页判定: URL斜杠数


def fail(message) -> NoReturn:
    print("BAIDU-PUSH FAIL " + " ".join(str(message).split())[:300], flush=True)
    sys.exit(1)


def load_json(path, default) -> Any:
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return default
    except Exception as exc:
        fail("state/token 读取失败: " + repr(exc))


def fetch_sitemap_urls() -> list:
    with urllib.request.urlopen(SITEMAP_URL, timeout=30) as resp:
        body = resp.read().decode("utf-8")
    return re.findall(r"<loc>(.*?)</loc>", body)


def ordered_urls(urls, pushed):
    pending = [u for u in urls if u not in pushed]
    hubs = [u for u in pending if u in HUB_FIRST or u.count("/") <= MAX_HUB_DEPTH]
    hubs.sort(key=lambda u: (u not in HUB_FIRST, u.count("/"), u))
    rest = [u for u in pending if u not in hubs]
    return hubs + rest


def push_batch(endpoint, batch) -> dict:
    req = urllib.request.Request(
        endpoint,
        data="\n".join(batch).encode("utf-8"),
        headers={"Content-Type": "text/plain"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        try:
            body = json.loads(exc.read().decode("utf-8"))
        except Exception:
            body = {}
        return {"http_error": exc.code, "message": body.get("message", "")}


def main():
    state = load_json(STATE_PATH, {"pushed": [], "quota_per_day": 10})
    token = ""
    try:
        with open(TOKEN_PATH, encoding="utf-8") as fh:
            token = fh.read().strip()
    except FileNotFoundError:
        fail("token文件缺失: " + TOKEN_PATH)
    if not token:
        fail("token文件为空: " + TOKEN_PATH)
    endpoint = PUSH_ENDPOINT.format(token=token)

    try:
        urls = fetch_sitemap_urls()
    except Exception as exc:
        fail("sitemap拉取失败: " + repr(exc))
    if not urls:
        fail("sitemap零URL")

    pushed = set(state.get("pushed", []))
    quota = int(state.get("quota_per_day", 10))
    ordered = ordered_urls(urls, pushed)
    if not ordered:
        sys.exit(0)  # 全部已推, 静默

    batch = ordered[:quota]
    result = push_batch(endpoint, batch)
    if result.get("http_error") == 400 and result.get("message") == "over quota":
        sys.exit(0)  # 当日配额耗尽, 正常静默(明日续推)
    if "success" not in result:
        fail("推送异常: " + json.dumps(result, ensure_ascii=False)[:280])

    ok = int(result.get("success", 0))
    if ok == 0:
        fail("推送返回success=0: " + json.dumps(result, ensure_ascii=False)[:280])
    pushed.update(batch[:ok])
    state["pushed"] = sorted(pushed)
    state["last_push_date"] = __import__("datetime").date.today().isoformat()
    state["quota_per_day"] = quota
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(state, fh, ensure_ascii=False, indent=1)
    os.replace(tmp, STATE_PATH)
    sys.exit(0)  # 成功静默(纪律: 失败才发声)


if __name__ == "__main__":
    main()
