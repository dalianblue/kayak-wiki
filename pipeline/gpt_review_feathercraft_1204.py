#!/usr/bin/env python3
"""gpt_review_arctic_origin_1204.py — 北极起源页事实审稿(GPT新页必过闸)
输出: ops/gpt_code_review_202612/feathercraft_review_1204.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

MD = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/feathercraft-kayaks.md', encoding='utf-8').read()

PROMPT = """你是熟悉折叠艇史(Klepper/Feathercraft/skin-on-frame)与内容站事实审稿的编辑。下面是一篇中文综述《Feathercraft:把船背在背上的四十年》(自写综述, 史源=官方页+创始人Doug Simpson自述(2007访谈+《The Seas & Us》中译稿)+Paddling Magazine 2020)。逐条裁决:

1. **数字与型号冲突**: 型号史全表来自官方assembly页(1980 K1初代/1990玻璃钢座圈/1998上翘16'6"/2000 Sealskin/2006内置座圈; K2 87磅载700磅/2003上翘20英尺; ST 1985-1996; Khats 1995初版无气囊; K-Light 1993 29磅/2000停/2008-2011复活/2011被Kurrent取代; Kahuna 2000; Wisper 2005; Alu?)——正文数字与该表是否一致(如K1 1998"16英尺6英寸却更轻"与初代48磅的关系是否表述清楚; Klondike/Airo/Aironauts是否有锚)。
2. **叙事与史实张力**: "1981年Zecchel成合伙人,1981年首条K1售出"vs访谈口径"1980年量产完成,1982年才售出"(官网口径: first K1's sold in 1981)——两源冲突是否处理得当。
3. **引文与rights**: 《The Seas & Us》中译稿译权待确认(RIGHTS已标uncleared+短引口径)——正文中译引文(如"我以为自己骑着某个巨大的海洋哺乳动物"/"轻盈感")是否短引且署名; 是否有转录大段之嫌。
4. **范围扩大/目的论**: 全称断言(如"今天几乎所有折叠艇都遵循Aerius原则"式的表述)/单线因果(如"2020年油价预测"等非本文内容是否误入)。
5. **文风闸**: 规格表替代叙事/加粗清单尾/叙事连贯。
6. **图注一致性**: 图1=K1 Expedition实艇(船侧Feathercraft字样清晰, 背景冰川, CC BY-SA 4.0 Lrdriver)——vision已核验, 图注是否一致。

## 【史实锚摘要】(多源)
- Doug Simpson: 1970大学想法/西北地区育空探矿者(Frank Moyle搭档)/铜管原型+女朋友裙布粉色蒙皮(骨架今在钢琴上)/1972商学士/石油行政(恨)/商用飞行员(嫌吵)/6061-T6铝(飞行经历)/1977专利/租车库→Granville Island占屋→19'3"破屋(双人艇长度由来)/MEC销售经理(卖Klepper!)/1981 Zecchel合伙人(官网: first K1 sold 1981; 访谈: 首条量产1981完成1982售出)/1985迁Cartwright St/1990约20员工(北美欧日)/2016-12店关2017停产/地下室零件店仍营业
- 命名: feather=羽轴中空+羽毛由小管连大管/craft=船+手作
- 设计: 6061-T6航铝/格陵兰图纸+英美玻钢影响/可调座舱笼横肋+6mil透明聚乙烯蒙皮看水流/Will Maloff示George Dyson拜达尔卡横剖面"震惊相似"/ST方管铰链龙骨舷缘收紧=rocker为日本/单轧厂千磅订管拉伸公差/价格之憾(2007访谈结句)
- 产品(官方assembly): K1(1980 15'10"48磅Hypalon/1990玻钢座圈+舱口+sea sock首创/1998上翘16'6"更轻骨架/2000 Sealskin焊接聚氨酯/2006内置座圈); K2(1980拉长19'3"/87磅载700磅/1990圆方管混/2003上翘20英尺); ST(1985日本13'6"48磅方管/1996停); Khats(1995西格陵兰线17'10"45磅高性能/初版无气囊太倾/Khats-S宽版); K-Light(1993 12'10"29磅最轻最少件最畅销/2000停→Kahuna/2008-11复活/2011→Kurrent); Kahuna(2000上翘艏两座舱); Wisper(2005 15'7"37.5磅skeg无舵); Kurrent(2011 17'7"54磅大容积快巡); Sealskin(2000焊接聚氨酯水密/hull页: 礁石藤壶珊瑚测试/寿命15-20年); 末期: Klondike/Airo/Aironauts/Heron
- 用户: 北极cached(空运贵)/30年寿命(PaddlingMag)/Simpson本人1994白令海峡远征(波士顿-诺姆-普罗维杰尼亚/迪奥米德双岛/许可撤→绕楚科奇/《The Seas & Us》第4章)/西格陵兰(第18章午夜反思)/26年每周三四次通勤(第39章2019反油管划行)
- 停产: 2016-12店关/40年/"地下室零件店仍活跃"(官网)/停产转海洋保护(《The Seas & Us》44章: 酸化/森林/鲑鱼/原住民/合恩角鱼类稀少/冰川/珊瑚/台风)
- 中国支脉: 2016停产同年澎逸老吴想做蒙皮艇/Kurt带1999年K-Light无偿借参考(站内origin-story锚)

## 【初稿全文】
```
""" + open('/root/workspace/kayak-wiki/site-demo/docs/evolution/feathercraft-kayaks.md', encoding='utf-8').read() + """
```

## 输出格式
逐查点编号裁决(通过/须修/存疑+理由+修改建议), 最后"总体判定"(可直接上线/修订后上线/须大改)+须修清单汇总。中文输出。
""" + open('/root/workspace/kayak-wiki/site-demo/docs/evolution/feathercraft-kayaks.md', encoding='utf-8').read() + """
```

## 输出格式
逐查点编号裁决(通过/须修/存疑+理由+修改建议), 最后"总体判定"(可直接上线/修订后上线/须大改)+须修清单汇总。中文输出。
""" + open('/root/workspace/kayak-wiki/site-demo/docs/evolution/feathercraft-kayaks.md', encoding='utf-8').read() + """
```

## 输出格式
逐查点编号裁决(通过/须修/存疑+理由+修改建议), 最后"总体判定"(可直接上线/修订后上线/须大改)+须修清单汇总。中文输出。
""" + MD + """
```

## 输出格式
逐查点编号裁决(通过/须修/存疑+理由+具体修改建议), 最后"总体判定"(可直接上线/修订后上线/须大改)+须修清单汇总。中文输出。
"""

body = json.dumps({
    'model': cfg['model'],
    'messages': [{'role': 'user', 'content': PROMPT}],
    # gpt-6.1-sol: 仅默认temperature; 参数名=max_completion_tokens; 复杂审稿任务reasoning耗token多→8000(1204实测4000→0字)
    'max_completion_tokens': 8000,
}).encode()

req = urllib.request.Request(cfg['base'].rstrip('/') + '/v1/chat/completions', data=body,
    headers={'Authorization': 'Bearer ' + cfg['key'], 'Content-Type': 'application/json'})
t0 = time.time()
with urllib.request.urlopen(req, timeout=600) as r:
    d = json.loads(r.read())
content = d['choices'][0]['message']['content']
usage = d.get('usage', {})

open('/tmp/fc_review_raw.md', 'w').write(content)
import os
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = '/root/workspace/kayak-wiki/ops/gpt_code_review_202612/feathercraft_review_1204.md'
hdr = f"# 北极起源页事实审稿 (1204, GPT, {usage.get('total_tokens','?')} tokens, {time.time()-t0:.0f}s)\n\n"
open(out, 'w').write(hdr + content)
print('DONE', out, len(content), 'chars,', f"{time.time()-t0:.0f}s")
