#!/usr/bin/env python3
"""gpt_enrich_winter_drysuit_1212.py — 冬季干湿衣指南·GPT演绎扩写(初学者文风)"""
import json, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

PROMPT = open('/tmp/enrich_prompt.txt', encoding='utf-8').read()

MAXTOK = 20000
url = cfg['base'].rstrip('/') + '/v1/chat/completions'
body = json.dumps({'model': cfg['model'], 'max_completion_tokens': MAXTOK,
                   'messages': [{'role': 'user', 'content': PROMPT}]}).encode()
req = urllib.request.Request(url, data=body, headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + cfg['key']})
t0 = time.time()
with urllib.request.urlopen(req, timeout=280) as r:
    d = json.loads(r.read())
ch = d['choices'][0]
content = ch['message'].get('content') or ''
out = '/tmp/enrich_winter_output.md'
open(out, 'w', encoding='utf-8').write(content)
print('finish=%s completion=%s latency=%.0fs' % (ch.get('finish_reason'), len(content), time.time()-t0))
print('SAVED', out)
