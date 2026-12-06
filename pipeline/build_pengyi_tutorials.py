#!/usr/bin/env python3
"""澎逸教程批量构建器: /tmp/pengyi_md/*.md → docs/build/pengyi/tutorial/ 页面 + 本地化资产
照录口径: 正文逐字保留, 去公众号界面元素与商业页脚; 图按原位嵌入(GIF转MP4循环播放)
"""
import json, os, re, shutil, subprocess

REPO = "/root/workspace/kayak-wiki"
DOCS = f"{REPO}/site-demo/docs"
ASSETS = f"{DOCS}/assets/pengyi-tutorial"
ORIG = f"{REPO}/source_docs/pengyi-tutorial-orig"
MD = "/tmp/pengyi_md"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Referer": "https://mp.weixin.qq.com/"}
FF = "/root/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg"

CHROME_EXACT = {
    "Original澎逸折叠皮划艇澎逸折叠皮划艇", "澎逸运动用品", "澎逸折叠皮划艇",
    "在小说阅读器读本章", "去阅读", "在公众号小说中沉浸阅读",
    "预览时标签不可点", "不喜欢", "Scan to Follow", "Got It",
    "CancelAllow", "×分析", "使用完整服务", "微信扫一扫可打开此内容，",
    "选择留言身份", "wxa-pcopensdk", "​", "", "Like", "Share", "Boost", "Comment",
}
FOOTER_MARKERS = ["苏州澎逸运动用品有限公司", "预览时标签不可点"]
DATE_RE = re.compile(r"^_.*_\s*$")
IMG_RE = re.compile(r"^!\[([^\]]*)\]\((https://mmbiz\.qpic\.cn/[^)]+)\)\s*$")

def download(url, dest):
    import urllib.request
    req = urllib.request.Request(url, headers=UA)
    data = urllib.request.urlopen(req, timeout=60).read()
    open(dest, "wb").write(data)
    return len(data)

def gif2mp4(src, dst):
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", src,
                    "-movflags", "faststart", "-pix_fmt", "yuv420p",
                    "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
                    "-c:v", "libx264", "-crf", "25", "-an", dst], check=True)
    return os.path.getsize(dst)

def clean_lines(raw):
    lines = raw.split("\n")
    # 去H1与作者卡头(到第一条正文段: 第一个非chrome非日期行)
    body, started = [], False
    for ln in lines:
        t = ln.strip()
        if not started:
            if t.startswith("# ") or t in CHROME_EXACT or DATE_RE.match(t):
                continue
            started = True
        body.append(ln)
    # 截掉商业页脚及之后的一切
    cut = len(body)
    for i, ln in enumerate(body):
        if any(m in ln for m in FOOTER_MARKERS):
            cut = i
            break
    body = body[:cut]
    # 逐行过滤chrome与交互残留
    out = []
    for ln in body:
        t = ln.strip()
        if t in CHROME_EXACT or DATE_RE.match(t):
            continue
        out.append(ln)
    # 折叠3+连续空行
    res, blank = [], 0
    for ln in out:
        if ln.strip() == "":
            blank += 1
            if blank > 2:
                continue
        else:
            blank = 0
        res.append(ln)
    return "\n".join(res).strip()

def build(entry, kind):
    slug, no, title, url = entry["slug"], entry.get("no"), entry["title"], entry["url"]
    raw = open(f"{MD}/{slug}.md").read()
    # 行内图片先归位成独立行(防整行正则漏网: 表格内/列表内嵌图)
    raw = re.sub(r'(!\[[^\]]*\]\(https://mmbiz\.qpic\.cn/[^)]+\))', r'\n\1\n', raw)
    body = clean_lines(raw)
    # 提取图片行, 下载→转码→替换为嵌入块
    lines = body.split("\n")
    img_n = 0
    step_n = 0
    new_lines = []
    sizes = []
    for ln in lines:
        m = IMG_RE.match(ln.strip())
        if m:
            img_n += 1
            ext = "jpg" if "wx_fmt=jpeg" in m.group(2) or "wx_fmt=jpg" in m.group(2) else \
                  "png" if "wx_fmt=png" in m.group(2) else \
                  "gif" if "wx_fmt=gif" in m.group(2) else "jpg"
            if kind == "lesson":
                if img_n == 1 and ext == "jpg":
                    name = f"lesson{no:02d}-cover.jpg"
                    local_kind = "img"
                else:
                    step_n += 1
                    name = f"lesson{no:02d}-step{step_n}"
                    local_kind = "gif" if ext == "gif" else f"img{ext}"
            else:
                name = f"{slug}-img{img_n}"
                local_kind = "gif" if ext == "gif" else f"img{ext}"
            src_path = f"{ORIG}/{'lesson%02d' % no if kind == 'lesson' else slug}/{name}.{ext}" if local_kind != "img" or ext == "jpg" else f"{ORIG}/{'lesson%02d' % no if kind == 'lesson' else slug}/{name}.{ext}"
            os.makedirs(os.path.dirname(src_path), exist_ok=True)
            n = download(m.group(2), src_path)
            sizes.append((name, ext, n))
            if ext == "gif":
                if local_kind == "gif" or kind == "special":
                    step_name = name
                mp4 = f"{ASSETS}/{name}.mp4" if local_kind == "gif" or kind == "special" else f"{ASSETS}/{name}.mp4"
                # 统一: gif→<slugprefix>-stepK.mp4
                mp4 = f"{ASSETS}/{name}.mp4"
                sz = gif2mp4(src_path, mp4)
                sizes[-1] = (name + ".mp4", "mp4", sz)
                new_lines.append(
                    f'<video src="/assets/pengyi-tutorial/{name}.mp4" autoplay loop muted playsinline '
                    f'style="width:100%;max-width:480px;display:block;margin:8px auto;border-radius:6px"></video>')
            else:
                if local_kind == "img":
                    cover_name = name
                    new_lines.append(f"![课程封面](/assets/pengyi-tutorial/{name})")
                else:
                    new_lines.append(f"![{title}配图{img_n}](/assets/pengyi-tutorial/{name}.{ext})")
                shutil.copyfile(src_path, f"{ASSETS}/{name}.{ext}")
        else:
            new_lines.append(ln)
    body = "\n".join(new_lines).strip()
    desc = f"澎逸吴树升20课动画教程{title.split(' ',1)[-1]}——动画演示讲解,经授权转载。" if kind == "lesson" else f"澎逸吴树升{title}——经授权转载。"
    fm = f"""---
title: "澎逸动画教程·{title}"
description: {desc}
created: 2026-12-06
type: entity
tags: [澎逸, 教程, 皮划艇]
rights: used-with-permission  # 澎逸吴树升授权转载(施主转达); 原文自带"欢迎转载 注明出处"
license: © 澎逸 吴树升 — 授权本站转载
confidence: high
contested: false
---

# {title}

*皮划艇基础教程-动画演示版 · [总目录](index.md)*

{body}

---

**文/动画:澎逸 吴树升**([吴树升简介](../author.md)) · 原文刊于"澎逸运动用品"公众号,[查看原文]({url}) · 经授权转载,版权归澎逸吴树升所有
"""
    page = f"{DOCS}/build/pengyi/tutorial/{slug}.md"
    open(page, "w").write(fm)
    return img_n, step_n, sizes

man = json.load(open(f"{REPO}/pipeline/pengyi_tutorial_manifest.json"))
report = []
for l in man["lessons"]:
    if l.get("done"):
        continue
    try:
        img_n, step_n, sizes = build(l, "lesson")
        l["done"] = True
        report.append(f"{l['slug']}: 图{img_n}(MP4×{step_n}) sizes={[(s[0], s[2]) for s in sizes]}")
    except Exception as e:
        report.append(f"{l['slug']}: FAIL {str(e)[:100]}")
for s in man["specials"]:
    try:
        img_n, step_n, sizes = build(s, "special")
        s["done"] = True
        report.append(f"{s['slug']}: 图{img_n}(MP4×{step_n}) sizes={[(x[0], x[2]) for x in sizes]}")
    except Exception as e:
        report.append(f"{s['slug']}: FAIL {str(e)[:100]}")
json.dump(man, open(f"{REPO}/pipeline/pengyi_tutorial_manifest.json", "w"), ensure_ascii=False, indent=1)
print("\n".join(report))
