#!/usr/bin/env python3
"""gpt_review_chagudax_1203.py — chagudax̂复刻页事实审稿(GPT三视角)
输出: pipeline/reviews/chagudax-gpt-1203.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

draft = open('/root/workspace/kayak-wiki/pipeline/staging/chagudax.md', encoding='utf-8').read()
consult = open('/root/workspace/kayak-wiki/ops/gpt_code_review_202612/chagudax_consult.md', encoding='utf-8').read()

PROMPT = f"""你是木工工艺、阿留申/Unangan 文化物与安全规范的三合一事实审稿人。本站新写了一页 DIY 指南《做一顶 chagudax̂——阿留申弯木猎帽的现代复刻》，草稿与它所依据的 GPT 制作咨询全文如下。请以三个视角逐条审：

**视角一（参数一致性）**：草稿中的每个尺寸/时间/温度/材料参数是否与咨询原文一致？有无抄录失真（数字/单位/渐变方向）？有无咨询原文的限定语被删除（如"试条验证""首件取短端"）？
**视角二（可执行性与安全完整性）**：按草稿独立做一遍，会不会在哪个步骤缺关键信息卡死？安全红线（蒸汽/刀具/胶黏剂/粉尘/下水边界/保持系统）是否有缺项或弱化？
**视角三（文化口径）**：文化敏感性表述是否忠实于咨询原文的三条底线？有无过度断言（如把"某些图案有归属"写成"所有图案神圣"）或弱化？
另查：历史事实断言（51顶/价值抵艇/Gronholdt生平/影片出处）是否有超出所给来源的编造；文风是否有文档式件套复发（本页为流程指南，功能性表格与红线列表允许，但禁"给工程师的说明书"气质渗入叙事段）。

## 草稿全文
```
{draft}
```

## GPT制作咨询原文（草稿工程参数的唯一来源）
```
{consult[:8000]}
```

## 输出格式
## 裁决总表（PASS/须修 + 一句话）
## 逐条问题（编号/原文摘句/视角/严重度 高中低/修法建议）
无伤的查点明确写"查无伤"。"""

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
open('/tmp/gpt_chagudax_review_raw.txt', 'w', encoding='utf-8').write(
    f'finish={resp["choices"][0].get("finish_reason")} usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}')
if len(content) <= 200:
    print('content过短, 详见/tmp/gpt_chagudax_review_raw.txt'); sys.exit(1)
out = f'# GPT审稿: chagudax̂复刻页(2026-12-03) 三视角\n\n- {cfg["model"]} | 用时{time.time()-t0:.0f}s | usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}\n'
open('/root/workspace/kayak-wiki/pipeline/reviews/chagudax-gpt-1203.md', 'w', encoding='utf-8').write(out)
print(f'OK -> pipeline/reviews/chagudax-gpt-1203.md  用时{time.time()-t0:.0f}s  tokens={usage.get("total_tokens")}')
