#!/usr/bin/env python3
"""publish_diy_1202.py — DIY norsaq+bird-dart 上线管线:
①图源入位(3张Nansen公版插画+2张DPLA博物馆照→docs/assets/diy/, dpla缩到1600宽)
②{{fig:}}→正式图片语法 ③[[wikilink]]→md链接(未上线页降纯文本+待上线标注) ④修订记录撤出页面(施主1202令)"""
import re, os, shutil
from PIL import Image

ROOT = '/root/workspace/kayak-wiki'
STG = ROOT + '/pipeline/staging'
DOCS = ROOT + '/site-demo/docs'
IMG_DST = DOCS + '/assets/diy'
PAGES = [('diy-norsaq.md', 'norsaq.md'), ('diy-bird-dart.md', 'bird-dart.md')]
FIGS = [('raw/books/eskimo-life-nansen-1893/images/i039.jpg', 'i039.jpg'),
        ('raw/books/eskimo-life-nansen-1893/images/i040.jpg', 'i040.jpg'),
        ('raw/books/eskimo-life-nansen-1893/images/i042.jpg', 'i042.jpg'),
        ('pipeline/staging/img/fig-dpla-p2', 'fig-dpla-p2.jpg'),
        ('pipeline/staging/img/fig-dpla-p9', 'fig-dpla-p9.jpg')]

os.makedirs(IMG_DST, exist_ok=True)

# ① 图源入位
for src, name in FIGS:
    dst = os.path.join(IMG_DST, name)
    im = Image.open(os.path.join(ROOT, src)).convert('RGB')
    if im.width > 1600:
        im = im.resize((1600, int(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(dst, quality=86, optimize=True)
    print('[IMG]', name, im.size, os.path.getsize(dst), 'bytes')

WIKI = {
    '[[diy-bird-dart]]': '[复建一支格陵兰投掷镖](bird-dart.md)',
    '[[diy-norsaq]]': '[复刻一支 Norsaq](norsaq.md)',
    '[[hunting-gear-nansen]]': '《装备系统：技术规格参考》（待上线）',
    '[[hunting-day-boas]]': '《狩猎一日》（待上线）',
    '[[thule-origin]]': '《格陵兰因纽特人的起源》（待上线）',
}

for src_name, dst_name in PAGES:
    t = open(os.path.join(STG, src_name), encoding='utf-8').read()
    # ② {{fig:id}} *caption* → 图片+图注
    t = re.sub(r'\{\{fig:([\w-]+)\}\} \*(.+?)\*',
               r'![\2](../assets/diy/\1.jpg)\n\n*\2*', t)
    # ③ wikilinks
    for k, v in WIKI.items():
        t = t.replace(k, v)
    # ④ 修订记录节撤除(到文件尾或下一级标题)
    t = re.sub(r'\n## 修订记录\n[\s\S]*$', '\n', t).rstrip('\n') + '\n'
    # 发布日期
    t = t.replace('updated: 2026-11-15', 'updated: 2026-12-02').replace('updated: 2026-11-16', 'updated: 2026-12-02')
    dst = os.path.join(DOCS, 'diy', dst_name)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write(t)
    left_fig = t.count('{{fig')
    left_wiki = t.count('[[')
    print('[PAGE]', dst_name, '残留{{fig:', left_fig, '残留[[:', left_wiki, '字节:', len(t.encode()))
