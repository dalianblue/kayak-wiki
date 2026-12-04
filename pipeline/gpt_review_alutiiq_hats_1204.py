#!/usr/bin/env python3
"""gpt_review_alutiiq_hats_1204.py — Alutiiq猎帽综述页事实审稿(GPT新页必过闸)
输出: ops/gpt_code_review_202612/alutiiq_hats_review_1204.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

MD = open('/root/workspace/kayak-wiki/pipeline/staging/alutiiq-hats.md', encoding='utf-8').read()

PROMPT = """你是熟悉阿拉斯加原住民文化(Alutiiq/Sugpiaq/Unangan)、民族志史料与内容站事实审稿的编辑。下面是一篇中文图文综述初稿《Alutiiq 猎帽》(自写综述, 非翻译), 请按本站事实审稿口径逐条裁决。

## 审稿查点(逐条给出: 通过/须修/存疑, 并说明依据)
1. **无锚新事实**: 正文断言是否超出【事实底稿】给定的范围(底稿=Chugachmiut《Alutiiq Hunting Hats》Heritage Kit 2013 教学材料+Lydia Black《Glory Remembered》1992 转引+Alutiiq Museum 公开页)。底稿没有的硬事实(年代/数字/归属/人名)一律点名。
2. **引文逐字**: Lydia Black 引文为英文原文的中译, 给出你对译文忠实度的判断; 引注方式(脚注+转引说明)是否成立。
3. **范围扩大/目的论**: 有无"所有Alutiiq人都…"式全称断言、单线进步史、把功能解释当发明因果。
4. **文化敏感性**: 对原住民纹样/精神信仰的表述是否越界(本站立场=介绍与致敬, 不冒称、不鼓励未授权复制图案); 图注署名与许可标注是否得当。
5. **文风闸**: 是否存在"文档式件套"(合同式开头/规格表替代叙事/加粗标签清单尾); 叙事是否连贯, 哪些段落干涩。
6. **图注与事实一致性**: 6 张图的图注描述是否与正文事实冲突(图片内容描述已由视觉核验: 图1=Choris戴帽人物场景; 图2=Etholén藏彩绘弯木帽螺旋纹; 图3=云杉根编织帽俯视同心圆羽束; 图4=Choris彩绘猎帽版画含法文注; 图5=Etholén另一顶帽背羽簇侧面骨雕; 图6=Princeton藏横纹眼形圆圈猎帽)。

## 【事实底稿摘要】(正文事实判断的唯一范围)
- Chugachmiut Heritage Kit (2013, Hanna Eklund 编, US DOE ANA 资助, ©Chugachmiut): Chugach 地区最流行敞顶长檐弯木帽; 帽=整块云杉板雕薄后蒸汽弯折, 不拼不接; helmet=整木掏空常饰海豹脸; 第三类=云杉根编织; 制作六步=选木/裁形/雕磨/蒸汽弯折/绑扎定形/彩绘装饰; 材料=无节生云杉板约3/8英寸厚; 功能=遮阳防风雨+帽檐放大水面声音+遮眼防猎物看见; 装饰=海狮须/珠/象牙雕/编织流苏/羽毛, 彩绘=几何纹+海兽+狩猎场景; 帽随猎人一生持续添加修改元素(高度个人化); Lydia Black 引文(英文原句如上); 当代=Chugachmiut Heritage Kit 学校课程+匠人 Andrew Abyo 复原工艺; Sugt'stun 语 visor=Caquyaq(PWS方言)。
- Louis Choris: 1816-17 Kotzebue 考察随行画家, 绘阿留申岛民与猎帽(版画法文注="阿留申群岛居民的帽子, 上面绘着各种海洋动物")。AL+CA 8209/8211 藏于 Atwood Resource Center。
- Alutiiq Museum: Alutiiq/Sugpiaq 皮艇传统(Kodiak), Paitaalek 三舱艇, 鲸须绑扎/蒸汽弯木帽等口述与藏品。
- Etholén collection: 芬兰国家博物馆藏俄美公司时代(19世纪上叶)阿拉斯加藏品。
- 图片许可: 4张CC0(Daderot摄Etholén 3张+Princeton 1张)+2张PD(Choris 1816-17)。

## 【初稿全文】
```
""" + MD + """
```

## 输出格式
逐查点编号裁决(通过/须修/存疑+理由+具体修改建议), 最后给"总体判定"(可直接上线/修订后上线/须大改)与须修清单汇总。中文输出。
"""

body = json.dumps({
    'model': cfg['model'],
    'messages': [{'role': 'user', 'content': PROMPT}],
    # 1109实测注记: gpt-6.1-sol=reasoning模型, 仅默认temperature(不支持0.2), 参数名=max_completion_tokens
    # 审稿输出比评分长, 3000→4000(含reasoning)
    'max_completion_tokens': 8000,
}).encode()

req = urllib.request.Request(cfg['base'].rstrip('/') + '/v1/chat/completions', data=body,
    headers={'Authorization': 'Bearer ' + cfg['key'], 'Content-Type': 'application/json'})
t0 = time.time()
with urllib.request.urlopen(req, timeout=600) as r:
    d = json.loads(r.read())
content = d['choices'][0]['message']['content']
usage = d.get('usage', {})

raw = '/tmp/alutiiq_review_raw.md'
open(raw, 'w').write(content)
import os
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = '/root/workspace/kayak-wiki/ops/gpt_code_review_202612/alutiiq_hats_review_1204.md'
hdr = f"# Alutiiq猎帽综述事实审稿 (1204, GPT, {usage.get('total_tokens','?')} tokens, {time.time()-t0:.0f}s)\n\n"
open(out, 'w').write(hdr + content)
print('DONE', out, len(content), 'chars,', f"{time.time()-t0:.0f}s")
