#!/usr/bin/env python3
"""gpt_consult_modern_kayaks_1205.py — 现代皮划艇综述+座舱座椅专题·GPT工程咨询
输出: ops/gpt_code_review_202612/modern_kayaks_consult_1205.md ; exit 2 = 空产出
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

PROMPT = """你是皮划艇行业与人体工学顾问。我在写中文皮划艇知识库的两页新内容: ①现代皮划艇综述(品牌谱系+两种形线传统) ②现代座舱与座椅系统专题(核心=座椅人体工学)。读者=DIY建造者与 paddler。**先校核我的事实底稿有无硬伤, 再回答问题。每条结论自标确定性(高/中/低)。**

## 事实底稿(均已核来源)
**SKUK/Sea Kayaking UK**(创始人Nigel Dennis, 威尔士Anglesey; 前身Nigel Dennis Kayaks): 21型产品线; 第一条艇=Romany Classic(485cm/宽54cm/基准划手约170cm/70kg); 官网原话"长期以来, 较大与较小身材的划手只能使用不合身的艇"; 尺码谱系从Echo(超小)到Romany Excel Expedition(533cm/57cm/约198cm/100kg); Explorer HV甲板加高35mm加knee bumps; Nigel Dennis=80年代首次环苏格兰划行+救生艇30年义务舵手; 卖复合艇给格陵兰因纽特猎人("把皮划艇重新带回格陵兰")。形线=fish-form+垂直侧壁+中等硬折线+上翘艏艉(英式)。
**P&H Sea Kayaks**: 1968年Patrick与Harrison创立; 1975年从Pyranha获Orinoco授权代工(两家关系的起点); 1979年首款海划艇Umnak/Icefloe(Derek C. Hutchinson设计); 90年代中期Capella聚乙烯海划艇; 2003年创始人Dave Patrick退休将公司售予Pyranha(PaddlingMag记2004年完成收购); **Pyranha(1971年Graham Mackereth创立, 白水艇厂)是业界第一家做可调座椅/大腿支撑/backband调节的厂商**; Cetus="用白水设计思维开发的新一代海划艇"; Delphin="座姿偏向赛艇式高膝, 配白水艇的强抓覆outfitting"; P&H Connect系列座椅(Virgo"excellently adjustable Connect seat"; Valkerie用Connect 30+棘轮背带)。
**WaterField**(日本, 熊本): 1990年诞生的九州厂商; 官网/经销商口径"适合日本人体型的座舱规格"; 全部定制下单生产(颜色/艤装); 日本海划市场份额领先(经销商口径); 代表型知床485×58.5cm FRP 20kg。
**Epic Kayaks**: 创始人Greg Barton(两枚奥运金牌)+Oscar Chalupsky(11次Molokai世界冠军); 2005年委托杭州附近富阳的Flying Eagle代工; 2008年关系破裂(模具赎回纠纷, 对方索要800万人民币"赎金", 诉讼); 2008-10-16成立全资子公司杭州爱派克船艇有限公司(注册资本100万美元, 富阳区, 10000平米厂, 恒温层合室/真空泵/后固化炉, 2009年1月投产); 产品主要出口美澳欧; **2026年中杭州工厂关闭(站长行业口径, 公开工商信息2025-04快照仍显示"在营", 未检索到公开报道)**; 产品线V12/V11/V10四代/V9/V8 Tourer等。
**BoréalDesign(百途)**: 加拿大, 1991年创立; 2012年被Kayak Distribution(魁北克, 旗下有Riot)收购; KD 2017年起把Seaward热塑成型部门并入BoréalDesign(Storm系列), 2023年又收购Current Designs滚塑部门; **Flex 4座椅(Drytech面料): "multi-way adjustable, crowd-pleasing padded throne, 随划桨动作左右同步弹性弯曲, 提升效率与舒适"**(PaddlingMag 2026-03 Storm 17评测: "instantly comfortable and intuitive"); Storm 17(17'/24'/59磅/载重348磅/2679加元)。
**Stellar**: 2008年发布(Stellar USA 2009起, 马萨诸塞); 设计师Ed Hofmeister/David Thomas=赛艇骨架出身(Quantum Racing/WinTech Racing, 与赛艇 Naval Architect Klaus Filter 合作); **代工=Flying Eagle Boat Co.(杭州附近, Sino-Eagle集团旗下, 年产3000艇)**; 座椅: 座垫总成可拆卸, 前后三档×1英寸移动调trim; PaddlingMag 2019评测称座椅舒适但**座垫不可倾斜、大腿支撑不可调, 建议用户自填泡沫**。
**格陵兰量体裁衣**(本站已核): 艇与主人身体高度相关, 部分传统采用身体量尺经验法(髋宽加一拳定艇宽等, 因地区传统而异), 合身直接影响控艇与滚转。

## 施主的用户视角输入(站长本人= paddler, 这些将作为一手实测/体感口径使用)
- Stellar座椅: 自己划10公里就腰痛(桐洲岛/富春江水域)。
- BoréalDesign(百途)座椅: 尤其好, 适合长距离滑行。
- P&H被白水艇公司食人鱼(Pyranha)收购后, 在海划产品中率先使用白水座椅系统, 相当舒适。
- 现代划手体格: 很多人在1米82/200斤(100kg)级, 远大于格陵兰猎人 → 座舱系统是现代皮划艇的大变化。
- 形线传统: 现代海划艇基本分格陵兰风格与阿留申风格两种, Epic属后者。

## 请回答(编号, 每条标确定性高/中/低)
1. 底稿校核: 有无技术性硬伤或需要限定的重要表述? (尤其: Pyranha"第一家可调座椅"的行业首创口径; Epic两位创始人的成就表述; P&H/Pyranha收购年份两说怎么写; "格陵兰风格vs阿留申风格"作为现代海划艇二分法的合理性与边界)
2. 座椅人体工学的机理层: 长距离划行腰痛/腰酸的常见工程成因有哪些(座垫角度/大腿支撑/座桶旋转/靠背联动等)? BoréalDesign Flex 4"随划桨同步侧向弹性弯曲"的座椅, 其舒适性的机理解释是否成立? 固定座垫角(不可倾斜)为什么会导致长距离大腿/下背疲劳?
3. 座舱尺寸的人类工学: 格陵兰量体裁衣(髋宽+拳)与现代"尺码谱系"(SKUK从小到大21型)的对照, 说明了什么设计哲学差异? 现代大体格划手(190cm+/100kg)对座舱的核心诉求清单(进出/滚转贴合/大腿支撑/座圈口径与裙匹配)?
4. 品牌座椅系统对照表建议: 六家(SKUK/P&H/WaterField/Epic/Boréal/Stellar)的座椅系统各自特点一行, 哪些我有底稿支撑, 哪些需要补充资料?
5. 两页结构建议: ①现代皮划艇综述(品牌谱系+两形线)②座舱与座椅专题——这个拆分合理吗? 有没有更适合的单页/双页结构? 每页的章节骨架建议。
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
final = '/root/workspace/ops/gpt_code_review_202612/modern_kayaks_consult_1205.md'
open(final, 'w').write(f"# GPT工程咨询: 现代皮划艇综述+座舱座椅专题(1205 {time.strftime('%H:%M')})\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
