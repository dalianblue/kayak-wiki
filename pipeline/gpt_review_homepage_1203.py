#!/usr/bin/env python3
"""gpt_review_homepage_1203.py — 首页改版+about增段事实审稿(GPT)
输出: pipeline/reviews/homepage-gpt-1203.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

def rd(p):
    return open('/root/workspace/kayak-wiki/site-demo/docs/' + p, encoding='utf-8').read()

draft_index = rd('index.md')
draft_about = rd('about.md')
anchor_evolution = rd('evolution/index.md')[:2200]
anchor_qajaq = rd('evolution/greenland-qajaq.md')[:1200]
anchor_1987 = rd('evolution/kayak-1987-transcript.md')[:2200]
anchor_design = rd('build/design-factors.md')[:1500]

PROMPT = f"""你是皮划艇史与中文内容站点的事实审稿人。本站刚改版首页（index.md）并在关于页（about.md）新增"档案理念"节。首页概况段的每个事实断言都声称锚到站内已有页——你的任务是把草稿逐句对照锚点原文，抓事实伤。

## 审稿查点（逐条过）
1. **锚核验**：草稿中带链接锚的每个事实断言，所锚页原文是否真的支持（年代/数字/归属逐一对位）——1907年折叠艇商业化、1970年代英式海划、1984年格陵兰复兴、1987年影片、漂流木骨架+海豹皮蒙皮、"穿艇如穿衣"、影片引文逐字性。
2. **无锚新事实**：草稿是否有锚页原文不支持的事实性断言（特别检查："艇身长而窄，破浪省力，装得下长途划行需要的补给"——设计要素页原文支持到什么程度；"今天市面上五花八门的艇型都是这条谱系上后来分化出的分支"——范围是否过大，白水艇/池艇是否也属"这条谱系"；"欧洲人在1907年把折叠艇做成商品"的归属表述）。
3. **引文逐字性**：影片引文"他造它，是为了让它成为自己身体的延伸"与锚页引文是否逐字一致；"艇随猎人定制，穿艇如穿衣"是否锚页原文。
4. **因果引申/范围扩大**：概况段叙事是否把单一传统写成全球起源、是否写成"古老落后→现代先进"的升级故事（反面清单明令禁止）。
5. **文风闸**：是否存在文档式件套复发（合同式开头/清单尾/规格表替代叙述/高密度破折号）。

## 改版后首页全文（index.md）
```
{draft_index}
```

## about.md 新增段（档案理念节，全文在```)之间）
```
{draft_about}
```

## 锚点原文摘录
### evolution/index.md（时间轴总览，前2200字符）
```
{anchor_evolution}
```
### evolution/greenland-qajaq.md（前1200字符）
```
{anchor_qajaq}
```
### evolution/kayak-1987-transcript.md（前2200字符）
```
{anchor_1987}
```
### build/design-factors.md（前1500字符）
```
{anchor_design}
```

## 输出格式
## 裁决总表（PASS/须修 + 一句话）
## 逐条问题（编号/原文摘句/问题定性/严重度 高中低/修法建议）
每条问题给可执行的修法；无伤的查点也明确写"X查无伤"。"""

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
open('/tmp/gpt_homepage_review_raw.txt', 'w', encoding='utf-8').write(
    f'finish={resp["choices"][0].get("finish_reason")} usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}')
if len(content) <= 200:
    print('content过短, 详见/tmp/gpt_homepage_review_raw.txt'); sys.exit(1)
out = f'# GPT审稿: 首页改版+about档案理念节(2026-12-03)\n\n- {cfg["model"]} | 用时{time.time()-t0:.0f}s | usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}\n'
open('/root/workspace/kayak-wiki/pipeline/reviews/homepage-gpt-1203.md', 'w', encoding='utf-8').write(out)
print(f'OK -> pipeline/reviews/homepage-gpt-1203.md  用时{time.time()-t0:.0f}s  tokens={usage.get("total_tokens")}')
