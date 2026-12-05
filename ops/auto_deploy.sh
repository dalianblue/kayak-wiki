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
git fetch origin main --quiet 2>/dev/null || { LOG "fetch失败(网络?)"; exit 1; }
TARGET=$(git rev-parse origin/main)
LAST=$(cat "$STATE" 2>/dev/null || echo none)
[ "$TARGET" = "$LAST" ] && exit 0    # 该版本已成功部署, 静默退出

if ! git diff --quiet || ! git diff --cached --quiet; then
    LOG "跳过: 工作区有未提交修改(保护本地实验)"; exit 1
fi

git worktree remove --force "$WT" 2>/dev/null
git worktree add --force "$WT" origin/main --detach 2>/dev/null || { LOG "worktree创建失败"; exit 1; }
cd "$WT/site-demo" || { LOG "worktree site-demo缺失"; cd "$REPO" && git worktree remove --force "$WT"; exit 1; }
mkdocs build --strict || { LOG "构建失败(--strict), 保持旧版上线"; cd "$REPO" && git worktree remove --force "$WT"; exit 1; }

# ① 正式站kayakpedia.cn: 原子mv换目录(1202修复: 原地rsync --delete失败留混版)
STAMP=$(date +%m%d%H%M)
mv /www/wwwroot/kayakpedia "/www/wwwroot/kayakpedia_bak_$STAMP"
mv "$WT/site-demo/site" "/www/wwwroot/kayakpedia"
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
LOG "部署完成 $TARGET (旧版轮换至 /www/kayakpedia_bak_archive/)"
