#!/usr/bin/env python3
"""gpt_consult_wxshare_cause_1205.py — 分享卡故障原因定案·GPT第二轮会诊(施主1205令'问问GPT确定原因')
新证据: 施主补充时间线(昨晚好→两页上线后故障→自愈) + 恢复发生在v9期间(诊断A卡片=v9 JS产出)的校正
输出: ops/gpt_code_review_202612/wxshare_cause_consult_1205.md ; exit 2 = 空产出
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

PROMPT = """你是微信生态与移动端分享机制的技术顾问。这是我(站点运维方)向你提交的**第二轮会诊**, 目标=尽可能确定一桩微信分享卡故障的原因。第一轮你已给出判别框架(报告见附录思路, 本轮直接给结论级分析)。

## 案件完整时间线(已核实, 精确到分)
设备P=站长的OpenHarmony 7.0手机, 微信Android版8.0.23.48(ArkWeb内核, MMWEBSDK/202610090003); 设备C=微信PC端。域名D=kayakpedia.cn(2026-12-01备案上线, 12-02起分享卡正常, 12-04施主真机复核正常)。

- **12-04 白天-傍晚**: 站点密集发布(6个新页面: 折叠艇两个品牌专题+北极起源+现代格陵兰×2+阿留申猎帽), 触发18次部署(17:40-23:27)与微信爬虫多轮抓取; 期间施主多次真机验证分享卡**正常**。
- **12-04 23:22-23:40**: 最后两个新页(Feathercraft专题+Klepper专题)上线(og meta完整)。**施主确认: 昨天晚上(此批页面生成之后)分享卡仍是好的。**
- **12-05 00:00-06:00**: 站点零变更, 无人访问测试。
- **12-05 06:12**: 微信爬虫(UA=Nexus 5)抓取fc页, 页面JS在其内执行并成功取得签名(beacon实录)。
- **12-05 06:48**: 设备P打开fc页: v8探针 boot+sign_raw ok, 零错误。施主随后报告: 粘贴转发无卡, 接收端(文件传输助手)=纯文本气泡; 页内转发面板=裸URL形态。
- **12-05 08:29**: 另一爬虫源(180.163.30.100抓页+39.170.2.66抓内容图)刷新裸URL快照。
- **12-05 08:51**: 我方部署v9诊断JS(正向探针: config_called/ready/分享数据设置success/config_timeout守卫/旧接口注册回传, 外加判别标题前缀"诊断A-1205")。
- **12-05 09:03**: 设备P打开fc页(此时施主仍报"所有页面都无卡"): **v9正向链全绿**——config_called→ready→appshare_set:success→timeline_set:success→oldmenu_set:ok, 零wx.error零超时; 且另一页面(kayak-1987)同样全绿。
- **12-05 ~10:00前后**: 施主报告"现在手机端分享卡片也可以了, 但是前面都带一个诊断A的标志"。**关键校正: 带"诊断A"前缀的卡片只可能由v9版JS产生(该前缀是v9新增, v10恰是撤除它的)——故恢复发生在v9在线期间, 早于v10部署。** 施主最初表述"升级到V10之后才好"系归因偏差。
- **12-05 ~10:30**: 我方部署v10(撤探针撤前缀恢复成功静默)。此后施主未再报异常。
- **12-05 全程**: PC端(设备C)分享同域名URL始终有卡, 包括设备P故障窗口内。站点侧全程零故障(页面200/og完整/签名ok/ticket 06:48新鲜拉取errcode=0)。

## 施主补充的关键关联(其原话大意)
"昨天晚上都是好的, 后来我们生成了两个页面之后, 出现了故障。" ——即故障起点与12-04深夜最后两页的发布在他记忆中相邻。但注意: 若发布即致故障, "昨晚好的"与23:40部署的先后需要他复核(不排除他23:40前测的卡、之后未再测); 且23:40后到06:12之间站点零变更。

## 我方的候选机制(第一轮会诊后余下三个)
A. 设备P微信App内webview分享桥临时状态损坏(JS注册成功但原生侧未消费; 进程重启/内部状态过期即愈)。
B. 微信对账号或域名的临时卡片策略降级(反滥用/新域名信任分/重评窗口), 期满恢复——但设备C同期正常, 除非策略按客户端平台区分。
C. 设备P本地无卡快照缓存(06:12无快照期的粘贴形态被客户端缓存), 缓存过期后恢复。

## 请回答(编号, 每条给确定性高/中/低)
1. 结合完整时间线, 对A/B/C给概率排序与理由。特别注意三个证据点如何影响排序: ①设备C同期正常 ②故障期间设备P的JS-SDK注册全绿 ③恢复发生在v9在线期间且施主未记录做过重启/清缓存等动作。
2. 微信是否存在已知的这类机制: **站点集中发布多个新URL后, 触发平台对该域名的临时性卡片重评/降级窗口**(数小时级), 期间部分客户端转发降级为文本? 若存在, 触发条件与窗口时长有无社区/官方口径? 若不确定, 明说不确定。
3. "故障起点与深夜发布相邻"这个关联, 有没有可能的真实因果链(如: 新URL集中出现→爬虫行为变化→客户端快照状态变化)? 还是更可能只是记忆相关(深夜发布与次日发现故障之间的空窗)?
4. 给一个"若复发, 第一时间采集什么"的最小清单(≤5项), 使下次能在1小时内把A/B/C切开。
5. 你能否给本案一个最终的原因表述(确定性标注), 达到"诚实且可辩护"的最大限度?
"""

MAXTOK = 16000
url = cfg['base'].rstrip('/') + '/v1/chat/completions'
body = json.dumps({'model': cfg['model'], 'max_completion_tokens': MAXTOK,
                   'messages': [{'role': 'user', 'content': PROMPT}]}).encode()
req = urllib.request.Request(url, data=body, headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + cfg['key']})
t0 = time.time()
with urllib.request.urlopen(req, timeout=280) as r:
    d = json.loads(r.read())
ch = d['choices'][0]
content = ch['message'].get('content') or ''
usage = d.get('usage', {})
print(f"finish={ch.get('finish_reason')} completion={usage.get('completion_tokens')} latency={time.time()-t0:.0f}s")
if not content.strip():
    print('FAIL: 空content'); sys.exit(2)
final = '/root/workspace/ops/gpt_code_review_202612/wxshare_cause_consult_1205.md'
open(final, 'w').write(f"# GPT第二轮会诊: 分享卡故障原因定案(1205 {time.strftime('%H:%M')})\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
