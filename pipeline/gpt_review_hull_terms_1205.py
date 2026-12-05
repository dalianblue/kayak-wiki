#!/usr/bin/env python3
"""gpt_review_hull_terms_1205.py — modern-kayaks页形线技术节+Epic句·快速审"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

PAGE = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/modern-kayaks.md', encoding='utf-8').read()

PROMPT = f"""你是事实审稿人。背景:站长(资深皮划艇划手)点名要求把形线章节扩成 rocker / hard chine vs round chine / bottom(艇底)的技术点实章。**新形线节定位=通用船舶工程概念综述,不绑定具体品牌口径**(品牌形线描述仍随文带来源标注),审稿范围=①术语使用是否准确 ②性能因果是否有越界(是否漏"一般趋势/通常"限定) ③与全文其余部分是否矛盾。Epic 句按站长指令浓缩为一句话(信源保留最小标注),不在审稿范围。每条问题给位置/原文/问题/修法,末行 PASS 或 FAIL。

## 页面全文
{PAGE}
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
final = '/root/workspace/ops/gpt_code_review_202612/hull_terms_review_1205.md'
open(final, 'w').write(f"# 快审: 形线技术节(rocker/chine/bottom)+Epic浓缩句(1205 {time.strftime('%H:%M')})\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
import re
m = re.search(r'(PASS|FAIL)', content[-300:])
print('VERDICT:', m.group(0) if m else 'CHECK-MANUAL')
