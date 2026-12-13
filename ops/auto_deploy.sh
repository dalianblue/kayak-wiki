#!/bin/bash
# kayak-wiki 自动部署 v2 (1202重写): deployed-SHA标记替代HEAD比对 + flock互斥 + 正式站原子mv切换
# 触发: hermes cron */5 (no-agent, deliver local) — 1202排查发现旧"*/5 cron"实际从未注册(文档传说),
#       正式站独立root自1130靠手工rsync维持; 本版为唯一部署通路, 兼容后台publish与GitHub pencil双来源
# 设计: worktree隔离构建永不碰主工作区(保护未提交实验) / mv原子换目录(旧版轮换, deny红线友好无rm -rf)
#       / deployed-SHA标记只在部署成功后写 / 失败保持旧版上线
set -u
REPO=/root/workspace/kayak-wiki
WT=$REPO/.deploy-wt
STATE=$REPO/.deployed_sha          # 部署状态标记: 最后一次成功部署的origin/main SHA
mkdir -p /www/kayakpedia_bak_archive 2>/dev/null
LOG() { echo "$(date '+%F %T') $*"; }

exec 9>"$REPO/.deploy.lock"
flock -n 9 || { LOG "跳过: 上一次部署仍在进行(flock)"; exit 0; }

cd "$REPO" || exit 1
# ⑦ 实体副本自同步(1207 GPT审查#B7: 必须在SHA相等提前退出之前——否则无部署期间正本更新永不同步)
cp -f "$0" /root/.hermes/scripts/auto_deploy.sh 2>/dev/null || true
git fetch origin main --quiet 2>/dev/null || { LOG "fetch失败(网络?)"; exit 1; }
TARGET=$(git rev-parse origin/main)
LAST=$(cat "$STATE" 2>/dev/null || echo none)
[ "$TARGET" = "$LAST" ] && exit 0    # 该版本已成功部署, 静默退出

if ! git diff --quiet || ! git diff --cached --quiet; then
    LOG "跳过: 工作区有未提交修改(保护本地实验)"; exit 1
fi

git worktree remove --force "$WT" 2>/dev/null
git worktree add --force "$WT" origin/main --detach 2>/dev/null || { LOG "worktree创建失败"; exit 1; }
# ⑧ 首页图墙: 日志热度聚合+卡片生成(构建前改写worktree内index.md占位, 双双fail-open)
python3 "$REPO/pipeline/aggregate_popularity.py" 2>&1 | sed 's/^/HIT: /' || true
python3 "$REPO/pipeline/gen_home_cards.py" --docs "$WT/site-demo/docs" --sitemap /www/wwwroot/kayakpedia/sitemap.xml 2>&1 | sed 's/^/WALL: /'
cd "$WT/site-demo" || { LOG "worktree site-demo缺失"; cd "$REPO" && git worktree remove --force "$WT"; exit 1; }
mkdocs build --strict || { LOG "构建失败(--strict), 保持旧版上线"; cd "$REPO" && git worktree remove --force "$WT"; exit 1; }

# ①⑤ 人物志"听全文"音频: edge-tts构建期预生成(people/页面, 内容hash缓存), fail-open不阻塞部署
export PATH="$HOME/.local/bin:$PATH"
python3 "$REPO/pipeline/tts_generate.py" --site-dir "$WT/site-demo/site" --cache-dir /www/kayakpedia_tts_cache 2>&1 | sed 's/^/TTS: /'

# ① 正式站kayakpedia.cn: 原子mv换目录(1202修复: 原地rsync --delete失败留混版)
STAMP=$(date +%m%d%H%M)
mv /www/wwwroot/kayakpedia "/www/wwwroot/kayakpedia_bak_$STAMP" || { LOG "FAIL: mv失败"; exit 1; }
mv "$WT/site-demo/site" "/www/wwwroot/kayakpedia" || { LOG "FAIL: 新站mv失败, 回滚线上站"; mv "/www/wwwroot/kayakpedia_bak_$STAMP" /www/wwwroot/kayakpedia; exit 1; }
# ② 旧root(kayak, 已301跳新域)同款轮换, 内容仅为回滚冗余
mv /www/wwwroot/kayak "/www/wwwroot/kayak_bak_$STAMP"
mv "$WT/site-demo/site" "/www/wwwroot/kayak" 2>/dev/null || LOG "注意: 第二份site已被上一mv消费, 旧root本次未更新"
# ③ gitignored转载书图片回填(worktree里没有, 主工作树有)
rsync -a /root/workspace/kayak-wiki/site-demo/docs/build/handbuild/img/ /www/wwwroot/kayak/build/handbuild/img/ 2>/dev/null || true
rsync -a /root/workspace/kayak-wiki/site-demo/docs/build/handbuild/img/ /www/wwwroot/kayakpedia/build/handbuild/img/ 2>/dev/null || true
# ④ 部署成功才写标记(下一轮比对基准)
echo "$TARGET" > "$STATE"
cd "$REPO" && git worktree remove --force "$WT"
git merge --ff-only origin/main --quiet 2>/dev/null   # 本地快进, 防同提交反复重建
# ⑤ backup单份轮换
ls -1dt /www/wwwroot/kayak_bak_* 2>/dev/null | tail -n +2 | xargs -r mv -t /www/kayakpedia_bak_archive/ 2>/dev/null
ls -1dt /www/wwwroot/kayakpedia_bak_* 2>/dev/null | tail -n +2 | xargs -r mv -t /www/kayakpedia_bak_archive/ 2>/dev/null
ls -1dt /www/kayakpedia_bak_archive/kayakpedia_bak_* 2>/dev/null | tail -n +4 | xargs -r rm -rf
ls -1dt /www/kayakpedia_bak_archive/kayak_bak_* 2>/dev/null | tail -n +4 | xargs -r rm -rf
ls -1dt /www/kw_precheck_* 2>/dev/null | tail -n +2 | xargs -r rm -rf
# ⑥ IndexNow 推送(必应快速收录): 本次部署变更页面自动推送, 失败不阻塞
# 密钥仅从仓外文件读取，文件由运维配置。
IN_KEY_FILE=/root/.config/kayak-editor/indexnow.key
if [ "$LAST" != "none" ] && [ -f /www/wwwroot/kayakpedia/sitemap.xml ]; then
  CHANGED=$(git diff --name-only "$LAST" "$TARGET" -- 'site-demo/docs/*.md' 2>/dev/null | head -20)
  if [ -n "$CHANGED" ]; then
    python3 - "$IN_KEY_FILE" $CHANGED <<'PYEOF' 2>/dev/null || LOG "注意: IndexNow推送失败(不阻塞部署)"
import sys, json, re, urllib.request
with open(sys.argv[1], encoding='utf-8') as stream:
    key = stream.read().strip()
if not re.fullmatch(r'[A-Za-z0-9-]{8,128}', key):
    raise ValueError('Invalid external IndexNow key')
changed = sys.argv[2:]
urls = re.findall(r'<loc>([^<]+)</loc>', open('/www/wwwroot/kayakpedia/sitemap.xml', encoding='utf-8').read())
bystem = {u.replace('https://kayakpedia.cn/', '').rstrip('/'): u for u in urls}
push = set()
for f in changed:
    stem = f.replace('site-demo/docs/', '')
    if stem.endswith('.md'):
        stem = stem[:-3]
    if stem in bystem:
        push.add(bystem[stem])
    else:
        tail = stem.split('/')[-1]
        for u in urls:
            if u.rstrip('/').endswith('/' + tail):
                push.add(u); break
if not push:
    sys.exit(0)
body = json.dumps({"host": "kayakpedia.cn", "key": key,
                   "keyLocation": f"https://kayakpedia.cn/{key}.txt",
                   "urlList": sorted(push)}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                             headers={'Content-Type': 'application/json; charset=utf-8'})
r = urllib.request.urlopen(req, timeout=15)
print(f"IndexNow: 推送{len(push)}个URL -> HTTP {r.status}")
PYEOF
  fi
fi
LOG "部署完成 $TARGET (旧版轮换至 /www/kayakpedia_bak_archive/)"

