#!/usr/bin/env python3
"""gpt_enrich_1987_transcript_1212.py — 1987影片译注页·框架演绎扩写(引块/时间戳硬锚)"""
import json, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

PROMPT = open('/tmp/enrich_1987_prompt.txt', encoding='utf-8').read()

url = cfg['base'].rstrip('/') + '/v1/chat/completions'
body = json.dumps({'model': cfg['model'], 'max_completion_tokens': 24000,
                   'messages': [{'role': 'user', 'content': PROMPT}]}).encode()
req = urllib.request.Request(url, data=body, headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + cfg['key']})
t0 = time.time()
with urllib.request.urlopen(req, timeout=280) as r:
    d = json.loads(r.read())
ch = d['choices'][0]
content = ch['message'].get('content') or ''
open('/tmp/enrich_1987_output.md', 'w', encoding='utf-8').write(content)
print('finish=%s completion=%s latency=%.0fs' % (ch.get('finish_reason'), len(content), time.time()-t0))
print('SAVED /tmp/enrich_1987_output.md')
