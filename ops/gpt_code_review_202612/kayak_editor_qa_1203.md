

# 视角A (2026-12-03 22:17:57, model=gpt-6.1-sol)

1. [H] app/api.php:58-59、worker/publish_worker.py:70-74：发布可用旧内容覆盖新版本。依据：请求不校验或携带base，排队期间的保存、①b同步结果均可被覆盖。

2. [H] worker/publish_worker.py:84-101：rebase冲突后未退出冲突状态，后续快照可能提交冲突标记。依据：仅checkout draft不等于abort；下轮add -A可将冲突文件标为已解决。

3. [H] worker/publish_worker.py:29-35,78-82：未确认回到draft及快照成功便继续发布，存在丢稿路径。依据：checkout失败仍提交；若内容落在main，随后reset可丢弃该提交。

4. [H] app/api.php:30-34、worker/publish_worker.py:81-85：自动保存仍可能被发布链覆盖。依据：PHP不参与worker锁，保存可发生在checkout main之后、reset --hard之前。

5. [M] app/config.php:101、worker/publish_worker.py:58：同秒发布请求可能逆序执行，最终留下旧内容。依据：ID秒后为随机数，按文件名排序不能保持实际投递先后。

6. [C] worker/publish_worker.py:67-74：篡改队列可让root覆盖仓外文件或Git元数据。依据：绝对路径、../及符号链接均未校验；写入目标也未限定为可发布Markdown。

7. [H] worker/publish_worker.py:60-65：合法JSON也能成为持续阻塞后续队列的毒消息。依据：[]或null通过解析后在req.get处崩溃，文件不移除，下轮继续触发。

8. [H] worker/publish_worker.py:104-106：发布完成与移除队列之间崩溃，会重放旧内容覆盖新稿。依据：下轮不检查已有done回执，先快照新保存，再重新执行旧publish写入。

9. [M] app/api.php:34-39、app/config.php:103-105：文件或队列落盘失败仍返回成功，造成假保存、假排队。依据：file_put_contents及rename返回值均未检查，qid照常返回。

10. [M] worker/publish_worker.py:31-35,102-103：commit回执不保证对应操作已提交。依据：删除可发生在本轮快照之后、队列枚举之前，且快照失败也未阻止成功回执。

# 视角B (2026-12-03 22:18:44, model=gpt-6.1-sol)

1. [C] worker/publish_worker.py:67-74：可伪造队列实现root任意文件覆盖。依据：www可投队列，worker未复验f；绝对路径、../及符号链接均可逃逸REPO。

2. [H] app/api.php:30-34：自动保存仍可能被worker截断快照或覆盖。依据：SHA检查与写入不原子，LOCK_EX不约束git；①后至checkout/reset前仍允许PHP写入。

3. [H] worker/publish_worker.py:29-35：入口切分支失败后仍可能向main打快照，随后被reset丢弃。依据：checkout返回码未检查，后续直接add/commit。

4. [H] worker/publish_worker.py:84-101：rebase冲突后不能保证回draft，下轮可能提交冲突现场。依据：未abort，checkout返回码被忽略；存在未合并索引时checkout会失败。

5. [H] worker/publish_worker.py:90-109：发布超时可留下main分支及root属主，阻断后续请求。依据：TimeoutExpired未捕获，回draft、回执及末尾chown均无finally保障。

6. [H] worker/publish_worker.py:31-35,102-106：commit请求可能未提交却成功出队。依据：快照commit失败未传播，且①后新发生的删除未再快照，仍统一回ok并删队列。

7. [H] app/api.php:58-59；worker/publish_worker.py:70-74：旧发布请求可覆盖入队后的新编辑，绕过冲突保护。依据：publish不携带base，消费时直接覆盖文件；保存409也不阻止发布。

8. [M] worker/publish_worker.py:60-65：坏队列不仅滞留，还可持续饿死后续请求。依据：损坏JSON永久continue；合法JSON若为数组/null，req.get抛异常，每轮在同一文件退出。

9. [M] app/config.php:103-105：投递失败仍返回“已排队”。依据：临时文件写入及rename结果均未检查；正常rename虽原子，短写仍可被提升为永久坏JSON。

10. [M] app/api.php:34-37：保存失败仍返回成功，前端可误认为内容已落盘。依据：未检查file_put_contents返回值；权限翻转、磁盘满或短写后仍输出ok=true。