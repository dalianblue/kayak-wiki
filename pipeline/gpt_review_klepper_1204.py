#!/usr/bin/env python3
"""gpt_review_arctic_origin_1204.py — 北极起源页事实审稿(GPT新页必过闸)
输出: ops/gpt_code_review_202612/klepper_review_1204.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

MD = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/klepper-folding-kayaks.md', encoding='utf-8').read()

PROMPT = """你是熟悉折叠艇史(Faltboot/Klepper/Heurich/Aerius)与内容站事实审稿的编辑。下面是一篇中文综述《Klepper:折叠艇的百年船厂》(自写综述, 史源=Klepper官网编年史(公司口径)+德国国家传记NDB条目+Klepper Museum+faltboot.org类型库+de.wikipedia, 多源交叉)。请逐条裁决:

1. **无锚新事实/数字冲突**: 以下几处本站已并存标注, 检查处理是否得当: 员工数1500(NDB)vs3000(博物馆); 首单日期5月17(faltboot.org)vs5月19(博物馆); 若有其他未经交叉的单一来源硬断言请点名。
2. **历史时点口径**: 文中价格/产量/赛制/职务是否已限定"影片记录时点/当时口径"(本文=2008前后的公司史实, 数字如250000条/68%市占/302条是否标注来源属性)。
3. **争议与并存**: 马岛战争英军使用Aerius 545(仅德维基单源)/1984合恩角冬季环航改进细节/Aerius 1950问世年份(官网编年史把Aerius放在1929-1956之间未给确切年, de.wikipedia明确1950)——单源事实的标注是否充分。
4. **范围扩大/目的论**: 单线因果、全称断言(如"今天几乎所有折叠艇都遵循Aerius原则"=de.wikipedia口径, 是否需挂来源)。
5. **文风闸**: 规格表替代叙事/加粗标签清单尾; 型谱速览表是否破坏叙事连贯。
6. **图注一致性**: 2张图(vision已核验: 图1=组装中的Klepper Aerius II, 船身KLEPPER AERIUS II字样清晰, 木骨架蒙皮分离; 图2=KLEPPER ALU-LITE字样红黑艇)与正文是否一致。

## 【史实锚摘要】(多源交叉结论)
- Johann Klepper 1868-1949 Rosenheim裁缝/登山水上爱好者/登山裤折叠雪橇; 1907购Heurich"Delphin"独家授权; 阁楼开工(老市政厅); 首艇120.75马克卖Neu-Ulm的Oechsle(5月17日faltboot.org/5月19日博物馆两说); "纺线的裁缝"讥讽/Hadernkahn破布船绰号
- 1919-06-17与Karl Stich创Klepper-Werke GmbH; 员工4→1500(NDB)/博物馆称3000=罗森海姆最大雇主; 日产90艇+1000雨衣; Kleppermantel雨衣/帐篷/滑雪服; 1936前销量9万+(de.wiki)
- 1936柏林奥运皮划艇首秀: 官网称两项六奖牌全Klepper, Ernst Krebs金; Slalom 59统治激流回旋到1961(官网)
- 1928 Römer 6.4m跨大西洋58天(里斯本-加那利-圣托马斯); 1956 Lindemann量产Aerius II 520跨大西洋72天=最小艇纪录, 艇藏德意志博物馆
- 1950 Aerius问世(de.wiki): Snap-On-Lock插接+侧气囊=今日折叠艇"Aerius原则"; 1970蒙皮天然橡胶→Hypalon+Trevira合成
- 1939民用停产/1945炸毁/1948复产/50s中恢复/奥意分厂; 1967 Hans死/1973家族谢幕/1972卖Michalke/1978停产折叠艇+K3欧洲首条PE艇/1997原公司关闭
- 1981 Walther在原厂址复产(Aerius450/520/T9授权); 产量1982=300/1983=700/1984=1000; 1982马岛英军Aerius 545(de.wiki单源); 1984 Fuchs&Neuber两条Aerius450冬季环合恩角→艏艉提手+脚舵张紧改进; 1995-10-14大火毁厂+博物馆+历史艇图纸/1996-03复产首艇=员工签名存博物馆
- 1998 Isbruch收购/2000改AG; 1999 Alu-Lite 400铝骨架背包艇; 2002 Aerius XXL 585两大两小; 2004 Aerius 490取代450/2007年545取代520; 2016 Aerius 490 Star; 碳纤维超轻骨架版
- 2013生产转波兰Wayland(罗森海姆留总装质检配件); 2014自称全球市占68%/年产302条; 2020-07-29 Isbruch卒/08-01 Klepper Lifestyle GmbH(汉堡, Compass Logistics旗下)接管; 2025-09 Rasmus Töpsch接手总部迁Kiel; 2026起直销; 1907至今累计250000+条(de.wiki)
- 图片: 图1=组装中的Klepper Aerius II(CC BY 2.0 de, Klaus D. Peter); 图2=Klepper Alu-Lite红黑艇(CC BY-SA 4.0, ChrvA)

## 【初稿全文】
```
""" + open('/root/workspace/kayak-wiki/site-demo/docs/evolution/klepper-folding-kayaks.md', encoding='utf-8').read() + """
```

## 输出格式
逐查点编号裁决(通过/须修/存疑+理由+修改建议), 最后"总体判定"(可直接上线/修订后上线/须大改)+须修清单汇总。中文输出。
""" + open('/root/workspace/kayak-wiki/site-demo/docs/evolution/klepper-folding-kayaks.md', encoding='utf-8').read() + """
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

open('/tmp/klepper_review_raw.md', 'w').write(content)
import os
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = '/root/workspace/kayak-wiki/ops/gpt_code_review_202612/klepper_review_1204.md'
hdr = f"# 北极起源页事实审稿 (1204, GPT, {usage.get('total_tokens','?')} tokens, {time.time()-t0:.0f}s)\n\n"
open(out, 'w').write(hdr + content)
print('DONE', out, len(content), 'chars,', f"{time.time()-t0:.0f}s")
