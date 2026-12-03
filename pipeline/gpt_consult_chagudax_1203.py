#!/usr/bin/env python3
"""gpt_consult_chagudax_1203.py — chagudax̂弯木猎帽复刻工程缺口GPT咨询
输出: ops/gpt_code_review_202612/chagudax_consult.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

PROMPT = """你是熟悉阿留申弯木猎帽(chagudax̂/bentwood visor)复刻与木工蒸弯工艺的现代制作者顾问。背景事实(已核实)：chagudax̂是阿留申Unangan猎手戴的开顶长檐弯木帽——遮阳光反射(眼睛藏进阴影隐蔽自己)、杯状帽底聚音定位海中猎物、挡浪沫；传统做法=漂流木/云杉削成薄板(中央约1/4英寸≈6mm渐薄到尾端1/8英寸≈3mm)、两片在中线半搭接(half-lap)、蒸弯/热弯成型、背部搭接端调整重叠量微调头围；装饰=矿物颜料彩绘、海象牙雕件、海狮须(现代复兴者Andrew Gronholdt用尼龙割草线替代)、玻璃珠；复兴权威=Andrew Gronholdt(1915-1998), 蒸弯模具用镀锌铁皮自制, 在厨房灶台蒸弯。历史原品全球已知仅51顶(Lydia Black考证), 现代复刻艺术品市价$4600-5400。制作者是中国杭州的海洋皮划艇划手(木工基础一般, 有电钻/夹具/砂光机, 无车床无带锯), 计划做一顶**展示+轻度佩戴验证**用的复刻帽。

以下工程缺口请给建议。**硬性要求：每条答案末尾自标确定性（高/中/低）；一切尺寸数字明确标注"工程起点（非文献值）"；涉及安全处给出红线。**

1. **尺寸工程起点**：成人头围57-60cm的chagudax̂完整尺寸建议——檐长(前伸嘴长)/总宽/顶弧跨度/两片各厚渐变/搭接长度/帽口深度。尽量给毫米级工程起点区间而非单值。
2. **材料替代（中国可得性优先）**：Port Orford cedar国内难买。候选按"蒸弯性/刚度/密度/纹理通直"排序给2-3个国内易得替代(云杉/红雪松进口料/杉木/泡桐/椴木层板?)并说明理由; 明确列2-3种不建议的材料及原因(如MDF/橡木?)。板材厚度规格买多厚的料。
3. **蒸弯模具与工序**：镀锌铁皮弯模的自制要点(形状怎么定/几片模具/夹具布置)；无铁皮加工条件时的替代(层板叠模/PVC管定型?)；蒸软时间与温度工程起点；冷却定型时长。
4. **半搭接与组装**：中线半搭接的手工开法(rabbet plane替代工具)；搭接重叠量与头围调整的关系；绑扎固化用线材建议。
5. **涂装与装饰**：传统矿物颜料底+血浆/分泌物粘合剂的现代安全替代(丙烯?虫胶?)；帽底防眩光深色面用什么现代材料；装饰的海狮须/象牙雕件现代替代清单(尼龙割草线直径建议/珠子/羽毛)；**文化敏感性红线**：非原住民制作者复制原住民神圣图案是否有忌讳, 如何得体处理。
6. **功能边界与安全**：戴帽下水前需要什么验证; 木质版下水(浸水/湿度循环)对蒸弯件的风险; 建议"展示件"与"可佩戴版"的分阶段路线; 蒸锅/开水烫伤、刀具、胶黏剂的安全红线。
7. **PVC快速版**：4寸排水管开边170°F/8分钟烤箱成型的完整流程与国内材料对应(PVC给水管/线槽?), 作为第一件练手的可行性。

输出格式：
## 尺寸(工程起点)
## 材料替代
## 模具与工序
## 半搭接与组装
## 涂装与装饰(含文化敏感性)
## 功能边界与安全
## PVC快速版
每条含确定性自标(高/中/低)。"""

req = urllib.request.Request(
    cfg['base'].rstrip('/') + '/v1/chat/completions',
    data=json.dumps({'model': cfg['model'], 'messages': [{'role': 'user', 'content': PROMPT}],
                     'max_completion_tokens': 16000}).encode(),
    headers={'Authorization': f'Bearer {cfg["key"]}', 'Content-Type': 'application/json'})
t0 = time.time()
try:
    with urllib.request.urlopen(req, timeout=900) as r:
        resp = json.load(r)
except Exception as e:
    print(f'API失败: {e}'); sys.exit(1)

content = resp['choices'][0]['message'].get('content') or ''
usage = resp.get('usage', {})
open('/tmp/gpt_chagudax_raw.txt', 'w', encoding='utf-8').write(
    f'finish={resp["choices"][0].get("finish_reason")} usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}')
if len(content) <= 200:
    print('content过短, 详见/tmp/gpt_chagudax_raw.txt'); sys.exit(1)
import os
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = f'# GPT咨询: chagudax̂弯木猎帽复刻工程缺口(2026-12-03)\n\n- {cfg["model"]} | 用时{time.time()-t0:.0f}s | usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}\n'
open('/root/workspace/kayak-wiki/ops/gpt_code_review_202612/chagudax_consult.md', 'w', encoding='utf-8').write(out)
print(f'OK -> ops/gpt_code_review_202612/chagudax_consult.md  用时{time.time()-t0:.0f}s  tokens={usage.get("total_tokens")}')
