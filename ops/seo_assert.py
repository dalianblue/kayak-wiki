#!/usr/bin/env python3
"""Assert SEO invariants through the local nginx HTTPS endpoint."""

import subprocess
import sys


DOMAIN = "kayakpedia.cn"

# Public HTML verification identifiers, not secret credentials.
BAIDU_VERIFICATION = "codeva-ySeMtEXyaK"
BING_VERIFICATION = "72E9265071AF2DC339DAA4F9D32A661C"


def summarize(value):
    """Return a single-line diagnostic of at most 120 characters."""
    return " ".join(str(value).split())[:120]


def fetch(path):
    """Return (HTTP status code, response text), including transport failures."""
    command = [
        "curl",
        "-sk",
        "--resolve",
        "{}:443:127.0.0.1".format(DOMAIN),
        "--max-time",
        "20",
        "--write-out",
        "\n%{http_code}",
        "https://{}{}".format(DOMAIN, path),
    ]
    try:
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=20,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return 0, "curl 超时(20s)"
    except OSError as exc:
        return 0, "curl 执行失败: {}".format(summarize(exc))

    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        return 0, "curl exit={}: {}".format(
            result.returncode, summarize(detail or "连接层失败")
        )

    output = result.stdout.decode("utf-8", errors="replace")
    body, separator, status = output.rpartition("\n")
    if not separator or len(status) != 3 or not status.isascii() or not status.isdigit():
        return 0, "curl 返回的 HTTP 状态码无效"

    code = int(status)
    if code == 0:
        return 0, "curl 未获得 HTTP 响应"
    return code, body


def main():
    if len(sys.argv) != 1:
        print("SEO-FAIL CLI: 不接受参数")
        return 1

    failures = []

    def check_contains(name, response, needles):
        code, body = response
        missing = [needle for needle in needles if needle not in body]
        if code == 200 and not missing:
            return
        if code == 0:
            detail = "HTTP=000; {}".format(body)
        else:
            detail = "HTTP={}; 未找到={}".format(
                code, ", ".join(missing) if missing else "无"
            )
        failures.append((name, detail))

    homepage = fetch("/")
    check_contains(
        "百度验证标签",
        homepage,
        ['baidu-site-verification" content="' + BAIDU_VERIFICATION],
    )
    check_contains(
        "必应验证标签",
        homepage,
        ['msvalidate.01" content="' + BING_VERIFICATION],
    )

    check_contains(
        "robots.txt",
        fetch("/robots.txt"),
        ["Sitemap: https://kayakpedia.cn/sitemap.xml"],
    )

    sitemap_code, sitemap_body = fetch("/sitemap.xml")
    loc_count = sitemap_body.count("<loc>")
    if sitemap_code != 200 or loc_count < 100:
        detail = "HTTP={:03d}; <loc>数量={}".format(sitemap_code, loc_count)
        if sitemap_code == 0:
            detail += "; " + sitemap_body
        failures.append(("sitemap.xml", detail))

    check_contains(
        "首页SEO元信息",
        homepage,
        ['property="og:description"', 'rel="canonical"'],
    )

    check_contains(
        "人物志双图锚",
        fetch("/people/why-kayaking/"),
        ["/assets/people/why-kayaking-selfie.jpg"],
    )

    for name, detail in failures:
        print("SEO-FAIL {}: {}".format(name, summarize(detail)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
