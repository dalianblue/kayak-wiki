#!/usr/bin/env python3
"""Notify once per crawler and day when nginx records crawler visits."""

import datetime
import json
import os
import re
import sys
import tempfile


LOG_PATH = "/www/wwwlogs/kayakpedia.cn.log"
STATE_PATH = "/www/seo_watch_state.json"

MONTHS = (
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
)

QUOTED_FIELD = r'(?:\\.|[^"\\])*'
COMBINED_LINE = re.compile(
    r'^\S+\s+\S+\s+\S+\s+'
    r'\[(?P<date>\d{2}/[A-Za-z]{3}/\d{4}):[^\]]+\]\s+'
    r'"(?P<request>' + QUOTED_FIELD + r')"\s+'
    r'\d{3}\s+\S+\s+'
    r'"' + QUOTED_FIELD + r'"\s+'
    r'"(?P<ua>' + QUOTED_FIELD + r')"(?:\s.*)?$'
)


def warn(message):
    print("SEO-WARN " + " ".join(str(message).split())[:240], flush=True)


def today_string():
    now = datetime.datetime.now()
    return "{:02d}/{}/{:04d}".format(
        now.day, MONTHS[now.month - 1], now.year
    )


def collect_visits(today):
    visits = {
        "bing": {"count": 0, "samples": []},
        "baidu": {"count": 0, "samples": []},
    }
    # Keep separate UA counters while counting each Bing request only once.
    ua_counts = {"bingbot": 0, "baiduspider": 0, "bingpreview": 0}

    with open(LOG_PATH, "r", encoding="utf-8", errors="replace") as log:
        for line in log:
            match = COMBINED_LINE.match(line.rstrip("\r\n"))
            if match is None or match.group("date") != today:
                continue

            ua = match.group("ua").lower()
            matched = {token: token in ua for token in ua_counts}
            for token, present in matched.items():
                if present:
                    ua_counts[token] += 1

            crawlers = []
            if matched["bingbot"] or matched["bingpreview"]:
                crawlers.append("bing")
            if matched["baiduspider"]:
                crawlers.append("baidu")
            if not crawlers:
                continue

            request_parts = match.group("request").split()
            path = request_parts[1] if len(request_parts) >= 2 else None

            for crawler in crawlers:
                visit = visits[crawler]
                visit["count"] += 1
                if (
                    path is not None
                    and path not in visit["samples"]
                    and len(visit["samples"]) < 3
                ):
                    visit["samples"].append(path)

    return visits


def load_state():
    try:
        with open(STATE_PATH, "r", encoding="utf-8") as source:
            state = json.load(source)
    except FileNotFoundError:
        state = {}
        missing = True
    else:
        missing = False

    if not isinstance(state, dict):
        raise ValueError("state 必须是 JSON object")

    for crawler in ("bing", "baidu"):
        last_key = crawler + "_last_notified"
        seen_key = crawler + "_seen_dates"
        state.setdefault(last_key, None)
        state.setdefault(seen_key, [])

        last = state[last_key]
        seen = state[seen_key]
        if last is not None and not isinstance(last, str):
            raise ValueError("{} 必须是字符串或 null".format(last_key))
        if not isinstance(seen, list) or any(
            not isinstance(date, str) for date in seen
        ):
            raise ValueError("{} 必须是字符串数组".format(seen_key))

    return state, missing


def save_state(state):
    """Atomically replace state; callers handle write failures explicitly."""
    temporary_path = None
    try:
        directory = os.path.dirname(STATE_PATH)
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=directory,
            prefix=".seo_watch_state.",
            suffix=".tmp",
            delete=False,
        ) as destination:
            temporary_path = destination.name
            os.fchmod(destination.fileno(), 0o644)
            json.dump(state, destination, ensure_ascii=False, indent=2)
            destination.write("\n")
            destination.flush()
            os.fsync(destination.fileno())

        os.replace(temporary_path, STATE_PATH)
        temporary_path = None
    finally:
        if temporary_path is not None:
            try:
                os.unlink(temporary_path)
            except OSError as exc:
                warn("state临时文件清理失败: {}".format(exc))


def main():
    if len(sys.argv) != 1:
        warn("不接受参数")
        return 1

    today = today_string()
    try:
        visits = collect_visits(today)
    except FileNotFoundError:
        warn("access log缺失")
        return 0
    except OSError as exc:
        warn("access log读取失败: {}".format(exc))
        return 1

    try:
        state, state_missing = load_state()
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        warn("state读取失败: {}".format(exc))
        return 1

    changed = state_missing
    notifications = []

    for crawler, label in (("bing", "必应"), ("baidu", "百度")):
        visit = visits[crawler]
        last_key = crawler + "_last_notified"
        seen_key = crawler + "_seen_dates"

        if visit["count"] <= 0 or state[last_key] == today:
            continue

        notifications.append(
            "SEO: {}爬虫今日首次来访, {}次请求(样本: {})".format(
                label,
                visit["count"],
                ",".join(visit["samples"]),
            )
        )
        state[last_key] = today
        if today not in state[seen_key]:
            state[seen_key].append(today)
        changed = True

    for notification in notifications:
        print(notification, flush=True)

    if changed:
        try:
            save_state(state)
        except (OSError, ValueError, TypeError, RecursionError) as exc:
            # Notification delivery takes precedence over state persistence.
            warn("state写入失败: {}".format(exc))

    return 0


if __name__ == "__main__":
    sys.exit(main())
