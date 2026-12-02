#!/usr/bin/env python3
"""gpt_review_evolution_1202.py — 演变路线总览页扩写稿送GPT审阅
底本=站内两详页+澎逸总览(一致性锚) ; 输出 ops/gpt_code_review_202612/evolution_index_review.md"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段'

ROOT = '/root/workspace/kayak-wiki'
page = open(f'{ROOT}/site-demo/docs/evolution/index.md', encoding='utf-8').read()
british = open(f'{ROOT}/site-demo/docs/evolution/british-sea-kayak.md', encoding='utf-8').read()
greenland = open(f'{ROOT}/site-demo/docs/evolution/greenland-qajaq.md', encoding='utf-8').read()
pengyi = open(f'{ROOT}/site-demo/docs/build/pengyi/index.md', encoding='utf-8').read()

PROMPT = """你是皮划艇技术史与北极民族志审稿人。下面是中文皮划艇知识库"演变路线"总览页的扩写稿。该页角色=全景枢纽: 给时间轴+速览表+逐站概览, 细节归属各详页。扩写稿把原来每站一行导读扩成了段落。请严格审阅:

1. 【站内一致性·最重要】扩写稿中每一条史实转述(Rob Roy三本书/Heurich 1905/Klepper 1907/Römer 1928横渡与失踪/Speck 1932-39五万公里/Anas Acuta五环节/Nordkapp 1975/Caffyn&Dennis 1980/Qaannat Kattuffiat 1984/慕尼黑1577入藏记录等)是否与所附两详页一致? 有无详页没有的新增事实被写成定论? 有无与详页口径冲突?
2. 【过度声称】扩写新写的衔接句与概括句(如"折叠艇证明了蒙皮框架原理可以被工业化""设计语言又回到了①站的原始约束""演变史在中文语境里长出了自己的支脉")是否越界成历史断言?
3. 【限定语保留】四处限定是否保住: "约四千年"概数非定论+1577是入藏记录非测年+Römer"通常认为/推测"+Speck里程两口径并存+Klepper产量数字=行业估计?
4. 【角色守住】作为总览页, 细节丰富度与详页的分工是否合理? 有无把详页内容重复到总览页造成维护双源?
5. 指出中文表述造成的歧义或因果夸大。不审文风。输出:
## 总评
## 勘误清单
- [错误/存疑/确认] 片段 → 更正(置信度高/中/低)
## 角色分工判定
## 需补事实(如有)

=====【扩写稿】=====
""" + page + """

=====【英式海划革命详页(锚)】=====
""" + british + """

=====【格陵兰qajaq详页(锚)】=====
""" + greenland + """

=====【澎逸产品总览(锚)】=====
""" + pengyi

req = urllib.request.Request(
    cfg['base'].rstrip('/') + '/v1/chat/completions',
    data=json.dumps({'model': cfg['model'], 'messages': [{'role': 'user', 'content': PROMPT}],
                     'max_completion_tokens': 12000}).encode(),
    headers={'Authorization': f'Bearer {cfg["key"]}', 'Content-Type': 'application/json'})
t0 = time.time()
try:
    r = urllib.request.urlopen(req, timeout=600)
    d = json.loads(r.read())
    text = d['choices'][0]['message']['content']
except Exception as e:
    print('[FAIL] API:', e)
    sys.exit(1)
open('/tmp/evolution_review_raw.md', 'w', encoding='utf-8').write(text)
import os
os.makedirs(f'{ROOT}/ops/gpt_code_review_202612', exist_ok=True)
final = f'{ROOT}/ops/gpt_code_review_202612/evolution_index_review.md'
open(final, 'w', encoding='utf-8').write(
    f'# 演变路线总览扩写稿 GPT审阅\n- 送审: {time.strftime("%F %T")}\n- 模型: {cfg["model"]}\n- 耗时: {time.time()-t0:.0f}s\n\n---\n\n' + text)
print('[OK]', final, f'({len(text)}字)')
