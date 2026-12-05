#!/usr/bin/env python3
"""gpt_review_folding_compare_1205.py — 三条技术路线双页·GPT事实审稿(施主1205令)
输入: 两页新稿 + 事实底稿; 输出: ops/gpt_code_review_202612/folding_compare_review_1205.md
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

CONSULT = open('/root/workspace/ops/gpt_code_review_202612/folding_compare_consult_1205.md', encoding='utf-8').read()
WIKI = open('/root/.hermes/cache/scratch/klepper_wiki.json', encoding='utf-8').read()[:16000]
KLEP = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/klepper-folding-kayaks.md', encoding='utf-8').read()
FCP = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/feathercraft-kayaks.md', encoding='utf-8').read()
MAN = open('/root/workspace/kayak-wiki/site-demo/docs/build/pengyi/manual.md', encoding='utf-8').read()
IDX = open('/root/workspace/kayak-wiki/site-demo/docs/build/pengyi/index.md', encoding='utf-8').read()
ORI = open('/root/workspace/kayak-wiki/site-demo/docs/build/pengyi/origin-story.md', encoding='utf-8').read()
P1 = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/folding-tech-split.md', encoding='utf-8').read()
P2 = open('/root/workspace/kayak-wiki/site-demo/docs/build/pengyi/improvements.md', encoding='utf-8').read()

PROMPT = f"""你是中文皮划艇知识库的事实审稿人。下面是两篇新页草稿与**完整证据包**(事实底稿+你此前校核+全部一手锚文件)。请做五查, 只报告问题不给表扬。

重要裁定口径(沿用你上一轮的立场但补齐证据): 上一轮你以"底稿未提供事实锚"为由标记大量无锚项;本轮已把全部一手锚文件附后——**凡草稿中的事实能在下方锚文件(德维基 extract/Klepper 页/FC 页/羽船说明书/羽船诞生记)中定位到原文者,视为有锚,不算问题**。仍需报告的无锚项=在全部锚文件中都找不到原文依据的新事实。另注意: 站长已于2026-12-05提供厂家口径,羽船骨架实际材料为6061-T6(说明书原文6063系笔误,转载页已加勘注),此项按已定案处理,不再作为"两说待确认"报告。

【一查·无锚新事实】仅报全部锚文件中无原文依据的断言。
【二查·限定语删减】锚文件带限定的事实,草稿转述是否丢限定或升格。
【三查·范围扩大】单型号/单年份结论是否扩成品牌级或行业级。
【四查·内部矛盾】两页之间或页内前后口径冲突(数字/表述/互链)。
【五查·文风】标题即结论/节首路线句/表格叙事配合/破折号密度/营销腔/内部口吻。

输出格式: 按【N查】分节, 每条问题给: 位置/原文短语/问题/建议修法。最后一行给裁决: PASS(零硬伤) 或 FAIL(有须修项, 列编号)。中文输出。

## 锚1: GPT工程咨询全文(含事实底稿与你的上一轮校核)
{CONSULT}

## 锚2: 德语维基 Klepper Faltbootwerft extract(2026-12-05取档)
{WIKI}

## 锚3: 本站 Klepper 页(2026-12-04审稿通过版)
{KLEP}

## 锚4: 本站 Feathercraft 页(2026-12-04审稿通过版)
{FCP}

## 锚5: 羽船说明书(官方转载, CC)
{MAN}

## 锚6: 澎逸产品总览
{IDX}

## 锚7: 羽船诞生记
{ORI}

## 草稿一: evolution/folding-tech-split.md
{P1}

## 草稿二: build/pengyi/improvements.md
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
    print('FAIL: 空content(加大预算)'); sys.exit(2)
final = '/root/workspace/ops/gpt_code_review_202612/folding_compare_review_1205.md'
open(final, 'w').write(f"# GPT事实审稿: 三条技术路线双页草稿(1205)\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
verdict = 'PASS' if 'PASS' in content.split('\n')[-1] or 'VERDICT' in content and 'PASS' in content[-200:] else 'CHECK'
import re
m = re.search(r'(PASS|FAIL)', content[-300:])
print('VERDICT_LINE:', m.group(0) if m else verdict)
