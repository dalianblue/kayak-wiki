#!/usr/bin/env python3
"""gpt_review_modern_kayaks_1205.py — 现代皮划艇双页·GPT事实审稿
输出: ops/gpt_code_review_202612/modern_kayaks_review_1205.md
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

FACT = """## 研究底稿(已核来源摘要)
**SKUK**(官网+官方选购指南2023-03+Telegraph 2013+The Times 2006): 创始人Nigel Dennis, 威尔士Anglesey, 前身NDK; 21型产品线; 第一条艇=Romany(现以Romany Classic延续, 485cm/54cm/参考划手约170cm/70kg); 官网原话"For a long time, larger and smaller paddlers were forced to use kayaks ill fitted to their stature"; 谱系Echo(超小)→Romany LV(娇小)→Romany Classic→Explorer(约180cm/85kg)→Explorer HV(甲板加高35mm+knee bumps, 约185cm/88kg)→Romany Surf(约185cm/90kg)→Romany Excel(约195cm/95kg)→Excel Expedition(533cm/57cm/约198cm/100kg); Dennis=1980与Paul Caffyn环英国本岛(本站③站已核)+救生艇30年义务舵手; 卖复合艇给格陵兰因纽特猎人(Telegraph 2013: "把皮划艇重新带回格陵兰"); 形线=fish-form+垂直侧壁+中等硬折线+上翘艏艉(选购指南口径)。
**P&H**(官网history+Pyranha 40周年+PaddlingMag 2022-01-23+官方选购指南): 1968年Patrick与Harrison创立; 1975年从Pyranha授权代工Orinoco; 1979年首款海划艇Umnak与Icefloe(Derek C. Hutchinson设计; 两型年代是否同年未核); 90年代中期Capella聚乙烯海划艇; 1997复合Capella; 2003年Dave Patrick退休售予Pyranha(PaddlingMag记2004年完成收购); Pyranha=1971年Graham Mackereth创立的白水艇厂; Pyranha史称"第一家把座椅/大腿支撑/backband做成可调的厂商"(Pyranha官网40周年史口径); Acrobat=可调座椅+大腿抓握; Cetus官方="用白水设计思维开发的新一代海划艇"; Delphin官方回顾="座姿偏向赛艇式高膝, 配白水艇的强抓覆outfitting"(注: 赛艇有滑座, 海划无); P&H Connect座椅系(Virgo"excellently adjustable Connect seat"; Valkerie=Connect 30+棘轮背带)。
**WaterField**(wfkayaks官网+琵琶湖カヌーセンター+paddle-quest 2026-05): 1990年诞生的九州熊本厂商; 经销商口径"适合日本人体型的コックピット仕样"+"日本海划市场份额领先"(经销商口径); 全部按订单生产(颜色/艤装定制); 代表型知床485×58.5cm FRP约20kg。
**Epic**(kayakracer.blogspot 2008-12-13 Barton自述+ChinaCSR 2008-12-11+Scott Bader新闻稿2009-11+maigoo工商快照2025-04+Panjiva提单): 创始人Greg Barton(两枚奥运金牌)+Oscar Chalupsky(Molokai海洋赛多次冠军, 常见履历口径11-12次); 2005年委托富阳Flying Eagle代工; 2008年模具移交纠纷(对方索款, Epic诉至杭州中院, Barton自述口径); 2008-10-16成立全资子公司杭州爱派克船艇有限公司(富阳区, 注册资本100万美元, 约1万平米厂, 2009年1月投产); 主要出口美澳欧; 2026年中杭州工厂停业=站长行业口径(公开工商快照2025-04仍"在营", 未检索到公开报道)。
**BoréalDesign**(官网about+PaddlingMag 2026-03-26 Storm 17评测+in4adventure 2025-08-31评测): 加拿大1991年创立; 2012年被Kayak Distribution(魁北克, 旗下Riot)收购; 2017年并入Seaward热塑部门(Storm系列); 2023年KD购入Current Designs滚塑部门; Flex 4座椅(Drytech面料)=PaddlingMag 2026评测"multi-way adjustable, crowd-pleasing padded throne, 随划桨左右同步弹性弯曲"+"instantly comfortable and intuitive"; Storm 17: 17'0"/24英寸宽/59磅(26.8kg)/载重348磅/2679加元。
**Stellar**(官网corporate-info/design+PaddlingMag 2019-01-18 Intrepid LV评测): 2008年发布(USA 2009起, Northfield MA); 设计师Ed Hofmeister/David Thomas=赛艇骨架出身(Quantum/WinTech, 与Klaus Filter合作); 代工=Flying Eagle Boat Co.(杭州附近, Sino-Eagle集团, 年产3000艇); 座垫总成可拆卸, 前后三档×1英寸调trim; 评测称座椅舒适("keeps their comfortable kayak seats")但**座垫不可倾斜/大腿支撑不可调, 建议自填泡沫**。
**格陵兰量体裁衣**(本站格陵兰qajaq页已核): 身体量尺经验法(髋宽定艇宽等, 因地区传统而异), 合身影响控艇与滚转。
**站长一手输入**: Stellar某tourer约10公里划后腰酸(富春江/桐洲岛); BoréalDesign Flex 4长距离滑行体感尤其好; P&H白水座椅系统相当舒适(收购后率先用于海划——站长口径, 需与Pyranha可调座椅史并核); 现代划手多在1米82/100kg级(站长观察, 非人口学统计); 形线二分: 现代海划艇基本分格陵兰风格与阿留申风格, Epic属后者(站长分类框架)。

## 已核来源引文补编(2026-12-05检索, 逐字摘录, 供草稿内引用与口径标注核对)
1. SKUK官网about页: "We steer away from one-size-fits-all solutions, instead incorporating unique design features to empower paddlers"; "Each kayak meticulously crafted for specific paddler profile"——草稿一SKUK段两句引语的直接出处。
2. SKUK官方选购指南(Excel Expedition条目): "For a long time, larger and smaller paddlers were forced to use kayaks ill fitted to their stature"——两页共用的"不合身"引语。
3. SKUK选购指南Delphin为P&H…更正: P&H条目(seakayakpaddler.co.uk选购指南Delphin条): "combines the steep high volume bow and vertical stern of a racing sea kayak with the wide flat hull of a white water kayak"; "The seating position nods towards the higher knee position of a racing kayak but with the positively grippy outfitting of a white water boat"——草稿一P&H段Delphin描述出处; 该指南P&H条目同时列出Aries、Scorpio II、Virgo、Volan等在售型号——"代表作还有Aries、Scorpio II、Virgo、Volan"出处。
4. Telegraph 2013-12-03: 报道SKUK复合艇售予格陵兰因纽特猎人, 含猎人购买用于猎海豹的记述; "reintroducing kayaks back into Greenland"——草稿一SKUK段末句出处(猎海豹细节在报道内)。
5. CNPP皮划艇十大品牌榜(2026-11-08更新): 第2名epic/杭州爱派克船艇有限公司(杭州), 第3名飞鹰/Stellar(杭州), 第8名酷尔/Kuer(宁波), 第9名温妮/Winner(杭州); 同页"包括V12、V11、V10第四代、V9、V8 Tourer等型号"——草稿一Epic段型号清单与第四节三杭州企业上榜出处。
6. Stellar官网corporate-info: "Stellar's relationship with Flying Eagle dates back to spring 2004"; "annual capacity of 3,000 kayaks"——草稿一Stellar段"始于2004年(官方口径)"与"年产约3000艘"出处。
7. in4adventure 2025-08-31 Storm 17评测: Flex 4座椅"solid and supportive", 划行三小时后"wishing for a bit more padding"——草稿二对照表BoréalDesign行括注出处。
8. PaddlingMag 2026-03-26 Storm 17评测: Flex 4= "multi-way adjustable, crowd-pleasing padded throne that enhances efficiency and comfort by flexing slightly from side to side in synchronicity with the paddle stroke"; "instantly comfortable and intuitive"——草稿二第五节评测描述出处。
9. PaddlingMag 2019-01-18 Stellar Intrepid LV评测: "Stellar Kayaks keeps their comfortable kayak seats"; 座垫不可倾斜(thilt cannot be tilted)、大腿支撑不可调, 建议用户自填泡沫; 座垫总成可拆卸, 前后三档×1英寸——草稿二第四/五节Stellar行出处。
10. ChinaCSR 2008-12-11: Epic Kayaks Inc总部Charleston, South Carolina; 与Flying Eagle模具纠纷(含"赎金"提法, Epic单方口径)——草稿一Epic段出处(草稿未写Charleston总部, 无此负担)。"""

P1 = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/modern-kayaks.md', encoding='utf-8').read()
P2 = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/modern-seat.md', encoding='utf-8').read()
CONSULT = open('/root/workspace/ops/gpt_code_review_202612/modern_kayaks_consult_1205.md', encoding='utf-8').read()

PROMPT = f"""你是事实审稿人。下面是两篇新页草稿、研究底稿、与你此前给出的工程咨询校核意见。请五查(无锚新事实[仅报底稿与咨询意见中都无依据的断言]/限定语删减/范围扩大/内部矛盾/文风[标题即结论·节首路线句·破折号密度·营销腔·内部口吻]), 每条问题给: 位置/原文短语/问题/建议修法。最后一行裁决: PASS 或 FAIL(列编号)。中文输出。注意: 品牌口径类事实若草稿已随文标注来源(如"官网口径""评测口径""站长行业口径"), 且与底稿一致, 不算无锚。

## 研究底稿
{FACT}

## 你此前的工程咨询校核意见(约束草稿的表述口径)
{CONSULT}

## 草稿一: evolution/modern-kayaks.md
{P1}

## 草稿二: evolution/modern-seat.md
{P2}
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
final = '/root/workspace/ops/gpt_code_review_202612/modern_kayaks_review_1205.md'
open(final, 'w').write(f"# GPT事实审稿: 现代皮划艇双页草稿(1205 {time.strftime('%H:%M')})\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
import re
m = re.search(r'(PASS|FAIL)', content[-400:])
print('VERDICT:', m.group(0) if m else 'CHECK-MANUAL')
