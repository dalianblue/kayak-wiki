#!/usr/bin/env python3
"""gpt_review_arctic_origin_1204.py — 北极起源页事实审稿(GPT新页必过闸)
输出: ops/gpt_code_review_202612/mgk_kexu_review_1204.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

MD = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/modern-greenland-kayaking.md', encoding='utf-8').read()

PROMPT = """你是熟悉格陵兰皮划艇复兴史(Qaannat Kattuffiat/Qajaq USA/Maligiaq Padilla/John Heath/Delmarva/SSTIKS)与内容站事实审稿的编辑。下面是一篇中文科普《现代格陵兰皮划艇运动——复兴二十年后的世界》(自写综述, 事实锚=2008纪录片《Modern Greenland Kayaking》的whisper转写+站内既定考证)。请逐条裁决:

1. **无锚新事实**: 超出【转写事实范围】的断言点名。
2. **转写噪声风险**: 转写为whisper自动转写(含误转如"Queenslanders"="Greenlanders"), 文中引用的片段是否与已知史实冲突(如Qaannat Kattuffiat成立年份1984 vs 片中美侧说法"championships starting in 1985"; 片中格陵兰口述"第一届锦标赛在我家乡Asiat 97年"与官方1985口径的张力是否处理得当)。
3. **人名地名**: Maligiaq Padilla/John Heath/Kaleraq Beck/Chris Cunningham/Cheri Perry & Turner Wilson(推断标注)/马内萨·马特乌辛(音译存疑标注)的处理是否如实。
4. **范围扩大/目的论**: 全称断言、单线因果。
5. **文风闸**: 文档式件套/规格表替代叙事。
6. **rights口径**: uncleared影片嵌入引用/转写与译注=站长劳动产物的表述是否如实。

## 【转写事实范围】(唯一范围)
- 格陵兰侧: 外公1920s渔猎/舅舅死于狩猎/50年代中期摩托艇取代/80年代中期协会+全国比赛+训练营成立(美侧另说1985); 西西缪特全国赛8项目9年龄组男女分开外国人单独计分; 绳操(冬季保持柔韧体能肌肉); 马利基亚克·帕迪利亚七届年度皮划艇人, 2008开赛前一天摩托艇撞伤退赛; "厉害的猎人从不谈论自己"; 格陵兰语原声段转写不可靠已标注。
- 美国侧: 九十年代兴趣渐起但与格陵兰几乎无交集; 1998年德尔马瓦静修营经John Heath推介邀马利基亚克访美(关键连接); Delmarva首届<30人, Cindy创办8年+Robin Snow 8年, Ed Zikowski接手; 欧式桨玩家退场抗议→"明年全格陵兰"拍板(差价自贴); SSTIKS(南湾传统因纽特皮划艇研讨会, 讲师2004起, 片中第四届); Qajaq USA 2001成立(Kaleraq Beck=Qaannat Kattuffiat主席邀约); Qaannat Japan/NZ; 总裁判坎佩(音译)欢迎外国俱乐部加入。
- 建艇: Chris Cunningham(Sea Kayaker主编1989/《格陵兰皮划艇:建造与使用手册》), 木料$60-70+蒙皮涂层$120, 零木工一周完成, 蒸汽弯木, 肋骨弯法曾是行业秘密, Hussie Petersen(音译存疑)书。
- 人物: John Heath两片出场(1987《Kayak》解说人+本片传授格陵兰滚法教学法并强调文化语境); Cheri Perry & Turner Wilson来格陵兰(人名据上下文推断, 转写失真); 巴斯克Ander/德国Hakola/丹麦Gitte/法国Christophe。
- 结尾: 六年级美国女孩想去格陵兰运动会, "我想趁它还没融化赶去那里"。
- 影片: 《Modern Greenland Kayaking》2008出品68分钟, 版权方待考(uncleared); B站BV1a44y1w7Mm嵌入=引用; 转写=施主whisper自行转写; 中译=AI辅助初译待站长终审(页头已注明)。

## 【初稿全文】
```
""" + open('/root/workspace/kayak-wiki/site-demo/docs/evolution/modern-greenland-kayaking.md', encoding='utf-8').read() + """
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

open('/tmp/mgk_review_raw.md', 'w').write(content)
import os
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = '/root/workspace/kayak-wiki/ops/gpt_code_review_202612/mgk_kexu_review_1204.md'
hdr = f"# 北极起源页事实审稿 (1204, GPT, {usage.get('total_tokens','?')} tokens, {time.time()-t0:.0f}s)\n\n"
open(out, 'w').write(hdr + content)
print('DONE', out, len(content), 'chars,', f"{time.time()-t0:.0f}s")
