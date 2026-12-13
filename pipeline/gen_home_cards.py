#!/usr/bin/env python3
"""gen_home_cards.py — 首页图墙卡片生成(构建期, 在worktree内改写index.md占位)
输入: docs目录(含frontmatter的md)+主编序home_order.yaml+热度表home_popularity.json
输出: 把 docs/index.md 里的 <!--HOME_WALL--> 占位替换为服务端渲染的卡片墙(纯HTML+内联样式+排序JS)
设计: ①默认序=编辑推荐(服务端渲染, 百度可爬) ②排序切换=客户端DOM重排(渐进增强)
     ③无图页用栏目兜底图 ④CI干净树不跑本脚本=占位退化, 构建仍绿
"""
import argparse, html, json, os, posixpath, re, sys
import yaml

CAT = {'evolution': '演变路线', 'greenland': '格陵兰专栏', 'diy': 'DIY复建', 'build': '建造',
       'people': '人物志', 'seakayak': '海洋舟旅行', 'blog': '划行日志'}
FALLBACK_COVER = {
    '演变路线': '/assets/arctic-origin/krabbe_women_boats.jpg',
    '格陵兰专栏': '/assets/thule/fig-covering-kayak.jpg',
    '装备': '/assets/evolution/pfd-ninja.jpg',
    'DIY复建': '/assets/diy/i039.jpg',
    '人物志': '/assets/people/why-kayaking-selfie.jpg',
    '建造': '/assets/evolution/faltboot.jpg',
    '海洋舟旅行': '/assets/arctic-origin/krabbe_ammassalik.jpg',
    '划行日志': '/assets/people/why-kayaking-selfie.jpg',
    '新手入门': '/assets/logo-share.jpg',
    '澎逸': '/assets/logo-share.jpg',
}
IMG_EXT = re.compile(r'\.(jpe?g|png|webp)$', re.I)


def parse_fm(text):
    m = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception:
        fm = {}
    return fm, text[m.end():]


def first_cover(rel, body):
    """正文首图: 同时认 markdown ![]() 与 HTML <img src>(1207规范: HTML内联img用根绝对路径)"""
    candidates = [m.group(1) for m in re.finditer(r'!\[[^\]]*\]\(([^)\s]+)', body)]
    candidates += [m.group(1) for m in re.finditer(r'<img[^>]+src="([^"]+)"', body)]
    for href in candidates:
        if href.startswith('http'):
            continue
        if not IMG_EXT.search(href):
            continue
        if href.startswith('/'):
            p = href.lstrip('/')
        else:
            p = posixpath.normpath(posixpath.join(posixpath.dirname(rel), href))
        if 'assets/' not in p:
            continue
        if 'logo' in p or 'timeline' in p:
            continue
        return '/' + p
    return None


def load_bystem(sitemap_path):
    """sitemap→{去后缀path: 完整URL} (与部署脚本IndexNow同款映射)"""
    bystem = {}
    try:
        urls = re.findall(r'<loc>([^<]+)</loc>', open(sitemap_path, encoding='utf-8').read())
        for u in urls:
            bystem[u.replace('https://kayakpedia.cn/', '').rstrip('/')] = u
    except Exception:
        pass
    return bystem


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--docs', required=True)
    ap.add_argument('--order', default=None)
    ap.add_argument('--popularity', default=None)
    ap.add_argument('--sitemap', default='/www/wwwroot/kayakpedia/sitemap.xml')
    a = ap.parse_args()
    docs = os.path.abspath(a.docs)
    here = os.path.dirname(os.path.abspath(__file__))
    order_path = a.order or os.path.join(here, 'home_order.yaml')
    pop_path = a.popularity or os.path.join(here, 'home_popularity.json')

    cfg = yaml.safe_load(open(order_path, encoding='utf-8')) or {}
    order_list = cfg.get('order') or []
    exclude = set(cfg.get('exclude') or [])
    cat_over = cfg.get('cats') or {}
    # 结构性排除: 章节页/教程子页/综述子页防刷屏(总目录型 hub 已由 index 规则覆盖)
    builtin_exclude = re.compile(r'^(build/handbuild/ch\d+|build/pengyi/(tutorial|survey)/)')
    try:
        pop = json.load(open(pop_path, encoding='utf-8'))
    except Exception:
        pop = {}
    bystem = load_bystem(a.sitemap)

    order_idx = {p: i for i, p in enumerate(order_list)}
    cards, appended = [], []
    for root, dirs, files in os.walk(docs):
        dirs[:] = [d for d in dirs if d not in ('site', 'assets')]
        for fn in files:
            if not fn.endswith('.md'):
                continue
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, docs).replace(os.sep, '/')
            if rel in exclude or rel == 'index.md' or rel.endswith('/index.md'):
                continue
            if builtin_exclude.match(rel):
                continue
            if rel.startswith('blog/posts/') and '/index.md' not in rel:
                pass  # blog文章进墙
            text = open(full, encoding='utf-8').read()
            fm, body = parse_fm(text)
            title = str(fm.get('title') or '').strip()
            if not title:
                continue
            desc = str(fm.get('description') or '').strip()
            date = str(fm.get('updated') or fm.get('created') or fm.get('date') or '')
            top = rel.split('/')[0]
            cat = cat_over.get(rel) or CAT.get(top) or ('澎逸' if 'pengyi' in rel else '新手入门')
            cover = first_cover(rel, body)
            if not cover:
                cover = FALLBACK_COVER.get(cat, '/assets/logo-share.jpg')
            stem = rel[:-3]
            href = bystem.get(stem)
            if not href:
                tail = stem.split('/')[-1]
                for k, u in bystem.items():
                    if k.rstrip('/').endswith('/' + tail):
                        href = u
                        break
            if not href:
                href = '/' + stem + '/'
            key = href.replace('https://kayakpedia.cn/', '').rstrip('/')
            views = int(pop.get(key, 0))
            card = {'rel': rel, 'title': title, 'desc': desc, 'date': date,
                    'cat': cat, 'cover': cover, 'href': href, 'views': views}
            if rel in order_idx:
                cards.append((order_idx[rel], card))
            else:
                appended.append((date, card))
    cards.sort(key=lambda t: t[0])
    appended.sort(key=lambda t: t[0], reverse=True)
    final = [c for _, c in cards] + [c for _, c in appended]
    if not final:
        print('WALL: 零卡片, 跳过'); return

    esc = html.escape
    items = []
    for i, c in enumerate(final):
        meta_r = f'<span class="hw-hot">🔥 {c["views"]}</span>' if c['views'] > 0 else f'<span class="hw-date">{esc(c["date"])}</span>'
        items.append(
            f'<a class="hcard" href="{esc(c["href"], quote=True)}" data-cur="{i}" data-date="{esc(c["date"], quote=True)}" data-views="{c["views"]}">'
            f'<img src="{esc(c["cover"], quote=True)}" alt="" loading="lazy">'
            f'<div class="hpad"><div class="hw-top"><span class="hcat">{esc(c["cat"])}</span>{meta_r}</div>'
            f'<div class="htitle">{esc(c["title"])}</div>'
            + (f'<div class="hdesc">{esc(c["desc"])}</div>' if c['desc'] else '')
            + '</div></a>')
    frag = '''<div class="hw-root">
<style>
.hw-root{margin-top:6px}
.hw-pills{display:flex;background:var(--hw-pillbg,#efe9da);border-radius:999px;padding:3px;width:max-content;max-width:100%}
.hw-pill{border:0;background:transparent;padding:6px 14px;border-radius:999px;font-size:13px;color:var(--hw-muted,#7a6c50);cursor:pointer}
.hw-pill.on{background:var(--hw-cardbg,#fffdf8);color:var(--hw-fg,#2b2620);font-weight:600;box-shadow:0 1px 3px rgba(0,0,0,.12)}
.hw-hint{font-size:11px;color:var(--hw-muted,#a5946f);margin:6px 0 10px}
.hwall{column-count:2;column-gap:12px}
@media (min-width:900px){.hwall{column-count:3}}
@media (min-width:1280px){.hwall{column-count:4}}
.hcard{display:block;break-inside:avoid;background:var(--hw-cardbg,#fffdf8);border:1px solid var(--hw-border,#e8dfc9);border-radius:12px;overflow:hidden;text-decoration:none;color:var(--hw-fg,#2b2620);margin-bottom:12px;box-shadow:0 1px 4px rgba(0,0,0,.07)}
.hcard:hover{border-color:#c9b98c}
.hcard img{width:100%;display:block;aspect-ratio:16/9;object-fit:cover;background:#eee7d6}
.hpad{padding:10px 11px 12px}
.hw-top{display:flex;justify-content:space-between;align-items:center;gap:6px}
.hcat{font-size:10px;color:#8a6d3b;background:#f0e6cf;padding:2px 8px;border-radius:999px}
.hw-hot,.hw-date{font-size:10px;color:#a5946f}
.htitle{font-size:13.5px;font-weight:700;line-height:1.45;margin-top:6px}
.hdesc{font-size:11px;color:#8d8065;margin-top:4px;line-height:1.5;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
[data-md-color-scheme="slate"] .hw-root{--hw-pillbg:#2a3038;--hw-muted:#93a1b8;--hw-cardbg:#1e2430;--hw-border:#333c4d;--hw-fg:#d8dee6}
[data-md-color-scheme="slate"] .hcat{color:#c9b98c;background:#2a3038}
[data-md-color-scheme="slate"] .hdesc{color:#93a1b8}
[data-md-color-scheme="slate"] .hcard img{background:#242a33}
/* 施主1212令: 首页不显示material注入的站名h1(首页), 首行=图墙 */
.md-content h1{display:none}
/* 顶距收紧: 首行贴住顶部菜单(默认24px双padding+36px标题上边距全收) */
.md-content__inner{margin-top:0;padding-top:6px}
.md-typeset{padding-top:0}
.md-content h2{margin-top:0}
.md-main__inner{margin-top:6px}
</style>
<div class="hw-pills" id="hw-pills"><button class="hw-pill on" data-m="ed">编辑推荐</button><button class="hw-pill" data-m="new">最新</button><button class="hw-pill" data-m="hot">热门</button></div>
<div class="hw-hint" id="hw-hint">站长策展序</div>
<div class="hwall" id="hwall">''' + '\n'.join(items) + '''</div>
</div>
<script>
(function(){
  var _h=document.querySelector('.md-content h1'); if(_h) _h.remove();
  var root=document.getElementById('hwall'); if(!root) return;
  var cards=[].slice.call(root.querySelectorAll('.hcard'));
  var hints={ed:'站长策展序',new:'按发表/更新时间倒序',hot:'按近30天真实阅读量(构建时聚合,剔蜘蛛)'};
  function render(m){
    var list=cards.slice();
    if(m==='new') list.sort(function(a,b){return (b.dataset.date||'').localeCompare(a.dataset.date||'')});
    if(m==='hot') list.sort(function(a,b){return (+b.dataset.views||0)-(+a.dataset.views||0)});
    list.forEach(function(c){root.appendChild(c)});
    document.getElementById('hw-hint').textContent=hints[m];
  }
  document.getElementById('hw-pills').addEventListener('click',function(e){
    var b=e.target.closest('.hw-pill'); if(!b) return;
    [].forEach.call(document.querySelectorAll('.hw-pill'),function(p){p.classList.remove('on')});
    b.classList.add('on'); render(b.dataset.m);
  });
})();
</script>'''

    idx = os.path.join(docs, 'index.md')
    text = open(idx, encoding='utf-8').read()
    if '<!--HOME_WALL-->' in text:
        text = text.replace('<!--HOME_WALL-->', frag)
    elif 'hw-root' in text:
        print('WALL: 占位已被替换(重复运行), 跳过'); return
    else:
        print('WALL: index.md无占位符!'); sys.exit(1)
    # 施主1212令: 首页不显示H1站名标题——material会在md无H1时自动注入nav标题h1(首页), 构建期剥除
    text, n_h1 = re.subn(r'<h1[^>]*>[^<]*</h1>\s*', '', text)
    if n_h1:
        print(f'WALL: 剥除material注入的h1×{n_h1}')
    open(idx, 'w', encoding='utf-8').write(text)
    print(f'WALL: {len(final)}卡入墙(策展{len(cards)}+追加{len(appended)}), 热度来源{sum(1 for c in final if c["views"]>0)}卡')

if __name__ == '__main__':
    main()
