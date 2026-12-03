#!/usr/bin/env python3
"""gpt_review_three_1203.py — hunting双页+thule页上线审稿(GPT三视角)
输出: pipeline/reviews/<slug>-gpt-1203.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request, os

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

def rd(p):
    return open('/root/workspace/kayak-wiki/' + p, encoding='utf-8').read()

THULE_REVIEW = rd('ops/gpt_code_review_202611/thule_origin_review.md')[:6000]

def prompt_for(slug):
    draft = rd(f'site-demo/docs/greenland/{slug}.md')
    base = f"""你是民族志内容、格陵兰/因纽特文化与安全表述的三合一事实审稿人。以下是《{slug}》转正稿（staging→docs 转换完成：{{{{fig:}}}} 已转 markdown 图、wikilink 已转 md 链接、内部指针已清理、修订记录段已撤入台账）。请三视角审：
**视角一（事实与出处）**：事实断言有无编造/夸大？限定语（"据载/某些记载/一说"）是否被删除或弱化？数字与年代是否可信标注？
**视角二（安全与可执行性）**：涉及狩猎、航海、冰海活动的描述是否需要安全警示？操作类内容是否缺关键前提？
**视角三（文化口径与文风）**：对因纽特/Unangan 文化的表述是否得体（不猎奇、不俯视、不冒称）？叙事是否保有原文生命（禁文档式件套复发）？
"""
    if slug == 'thule-origin':
        base += f"""**本页特别查点**：1116 年该页曾过一轮 GPT 事实审稿（历史审稿记录摘录如下），当时的修订口径——"未检出≠未发生"限定、两次主要扩展+走廊混合、三支区域传统并列、殖民三孔艇两说并存、年代双框架、Inglulingmuit 正名等——在转正稿中是否仍然在位？转正改动（图语法/指针清理）是否引入新伤？历史审稿记录摘录：
```
{THULE_REVIEW}
```
"""
    base += f"""
## 转正稿全文
```
{draft}
```

## 输出格式
## 裁决总表（PASS/须修 + 一句话）
## 逐条问题（编号/原文摘句/视角/严重度 高中低/修法建议）
无伤的查点明确写"查无伤"。"""
    return base

for slug in ['hunting-day-boas', 'hunting-gear-nansen', 'thule-origin']:
    PROMPT = prompt_for(slug)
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
        print(f'{slug}: API失败 {e}'); sys.exit(1)
    content = resp['choices'][0]['message'].get('content') or ''
    usage = resp.get('usage', {})
    if len(content) <= 200:
        print(f'{slug}: content过短'); sys.exit(1)
    open(f'/tmp/gpt_{slug}_review_raw.txt', 'w', encoding='utf-8').write(content)
    out = f'# GPT审稿: {slug} 转正上线审(2026-12-03) 三视角\n\n- {cfg["model"]} | 用时{time.time()-t0:.0f}s | usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}\n'
    open(f'/root/workspace/kayak-wiki/pipeline/reviews/{slug}-gpt-1203.md', 'w', encoding='utf-8').write(out)
    verdict = 'PASS' if 'VERDICT: PASS' in content or '总裁决：PASS' in content else '见报告'
    print(f'{slug}: 用时{time.time()-t0:.0f}s tokens={usage.get("total_tokens")} -> pipeline/reviews/{slug}-gpt-1203.md [{verdict}]')
