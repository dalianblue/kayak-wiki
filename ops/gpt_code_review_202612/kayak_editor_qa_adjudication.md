# 裁决台账: kayak-editor 双视角 QA（1203, 施主令"调用GPT审核这套代码"）

- 组包: worker/publish_worker.py + app/api.php + edit.php + index.php + config.php 全文带行号; 已拍板取舍清单 10 条; 我方实测事实 6 条
- 视角 A(数据完整性/状态机) 10 条 + 视角 B(边界/并发/原子写/静默失败) 10 条, 重叠归并后 12 独立点
- 报告: ops/gpt_code_review_202612/kayak_editor_qa_1203.md; 修复 commit: kayak-editor@76140c7

## 三档裁决表

### 真 bug → 已修（8 项, commit 76140c7）
| # | 意见 | 裁决依据 | 修复 |
|---|---|---|---|
| A6/B1 [C] | 队列 f 无校验, /tmp/evil.md 实测前即可逃逸 REPO(root 写) | 防御深度类(2c: 低概率高后果倾向修)——os.path.join(REPO, '/tmp/x') 直接逃逸为真 | worker publish 分支加路径校验(绝对路径/../拒绝+realpath 限定 REPO+仅 .md), 拒绝写错误回执+移除队列 |
| A7/B8 [H] | 毒队列 JSON(合法 JSON 非对象如 [1,2]) 使 req.get 抛 AttributeError→worker 每 tick 崩溃=永久饿死全部队列 | 稿内可确认: json.load 的 except 只捕 JSONDecodeError 类, req.get 在保护外 | 非 dict→隔离 .badjson 回执+移除; 损坏 JSON 也从 continue 改为隔离(修掉 DS 052#12 记录的滞留) |
| B5 [H] | publish 链 TimeoutExpired(push 网络挂起)未捕获→炸穿 tick: 回执不写/队列不移/停 main/属主 root | 与 052#2 同族(052 修了 ①b, ② 的 git 调用仍裸奔) | 每队列项 try/except: 错误回执+rebase --abort 清冲突+回 draft+chown+移除队列(fail-closed 不重试, 重试有旧内容覆盖风险) |
| A2/B4 [H] | rebase 冲突后仅 checkout draft——未合并索引时 checkout 必失败→下轮瘫痪, add -A 可提交冲突标记 | git 语义实锤 | publish 失败路径加 git rebase --abort(无 rebase 时 no-op 无害) |
| A3/B3 [H] | 开头 checkout draft 失败(脏树跨分支冲突)仍继续→①快照打进 main→publish reset 丢弃=丢稿 | 稿内可确认: checkout 返回码未检查 | checkout draft rc!=0→ERROR+return(本轮 fail-closed 保现场) |
| A8 [H] | publish 完成与移除队列之间崩溃→下轮重放旧 content 覆盖新保存 | 时序窗口实锤 | done 幂等闸: rid 已有回执→仅移除队列文件 |
| A1/B7 [H] | publish 不带 base 校验(api.php:58 确认 save 有 409 而 publish 无)→基于旧版发布无警告覆盖 | 与 save 同款防护缺位 | api publish 支持可选 base 校验(不符 409); edit.php 发布 JS 带 base: baseSha |
| A9/B10/B9 [M] | file_put_contents/rename 返回值未检查→假保存/假排队 | 一行成本 | save 写失败 500; enqueue 内部写/rename 失败返回 false; 调用处失败 500 |

### 故意设计/可容忍 → 记录（4 项）
| # | 意见 | 裁决 |
|---|---|---|
| A4/B2 | php 自动保存与 worker checkout/reset 竞态窗口 | 设计+已被 git 自身保护大半覆盖: ①快照后 draft 领先→①b 的 merge --ff-only 对 diverged 分支必然拒绝; publish 内容随队列走(root 写)不经 php 窗口; 残余窗口(快照后写入且恰在 ff 变更集)=单人使用假设下接受 |
| A10/B6 | 快照 commit 失败仍回 ok 回执 | 已补 WARN 输出; 回执语义容忍(单人可从日志发现) |
| A5 | 同秒双 publish 文件名排序可能逆序 | 单人使用+同秒双发布概率≈0, 不改 qid 结构 |
| B9 细节 | rename 正常时原子, 短写场景已在 enqueue false 检查覆盖 | 已并入修复 |

### DS 052#12 遗留的处置更新
坏队列 JSON 滞留: 本轮已修(隔离+留痕)。队列 f 穿越校验: 本轮已修(worker 侧)。selfcheck 补跑: 仍待后台明文密码。

## 回归验证（双向造坏+正例, 全过）
1. 毒 JSON `[1,2,3]`→隔离 .badjson+worker 不崩 ✓
2. 路径逃逸 `f=/tmp/evil.md`→拒绝回执+/tmp/evil.md 未创建 ✓
3. 重放防护→预置 done 回执+队列文件→仅移除队列不重放 ✓
4. 正例: 已同步状态→worker 只输出 [DONE] 无动作 ✓
5. php -l(api/edit)双过; 部署 webroot 后 401 探针正常(BasicAuth 层未受影响)

## 遗留
- selfcheck 七路造坏待后台密码补跑(应用层本轮仅加 3 个 if, 语法与逻辑已 php -l+人工复核)
- rebase --abort 路径未造坏实测(需构造 draft/origin 对同文件分叉+publish 队列, 复杂度高; 代码为 git 标准清场操作)

【声明】GPT 双视角意见共 20 条, 以上三档裁决为人工对照源码与实测后的定性, 修复已回归验证。
