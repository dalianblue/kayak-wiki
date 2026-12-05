#!/usr/bin/env python3
"""gpt_review_roll_history_1206.py — 格陵兰滚转简史新页·事实审"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

PAGE = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/roll-history.md', encoding='utf-8').read()
NOTES = open('/root/workspace/kayak-wiki/source_docs/qajaq_journal/NOTES_Vol4.md', encoding='utf-8').read()
PROMPT = f"""你是事实审稿人。审稿对象=新页《格陵兰滚转简史》(全文见末尾)。该页信源=Qajaq Journal Vol.4(2009)的Pawlata英译+编者导言+Schulhof文(本站已有经机器核验的通读笔记NOTES_Vol4.md, 节选见后)。

审稿范围(仅此四项):
①时间线一致性: 页面内年份/事件是否自洽, 与NOTES_Vol4时间线是否一致(1927-07-30首演/1928出书/1930 Schulhof文/1937入英/1938 BCU Rolling Circus/1975 Arima否证);
②引文忠实度: 页面引号内的英文引文是否与NOTES_Vol4所载一致(逐字);
③因果与归因边界: "欧洲第一人=通说口径"、"Cook疑案不下结论"、"起源未决"、"Pawlata roll冠名=本站推断"这些限定是否到位; 有无把推定写成定论;
④站内事实一致: 与本站滚法名录(35式/计分阶梯)/影片译注页(1984协会/1985锦标赛/1998访美/2001 Qajaq USA)的表述是否矛盾。
每条问题给位置/原文/问题/修法; 末行 PASS 或 FAIL。

## 页面全文
{PAGE}

## NOTES_Vol4 全文(引文逐字核验区)
{NOTES}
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
final = '/root/workspace/ops/gpt_code_review_202612/roll_history_review_1206.md'
open(final, 'w').write(f"# 快审: 格陵兰滚转简史新页(1206 {time.strftime('%H:%M')})\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
import re
m = re.search(r'(PASS|FAIL)', content[-300:])
print('VERDICT:', m.group(0) if m else 'CHECK-MANUAL')
