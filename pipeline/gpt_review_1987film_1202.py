#!/usr/bin/env python3
"""gpt_review_1987film_1202.py — 《皮划艇五千年》科普重写稿送GPT事实审阅
底本=影片逐句中译全文(本页唯一史料锚)+演变总页(站内口径一致性)
输出: ops/gpt_code_review_202612/kayak_1987_scirewrite_review.md ; exit 1 = API失败(不静默)"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

ROOT = '/root/workspace/kayak-wiki'
page = open(f'{ROOT}/site-demo/docs/evolution/kayak-1987-transcript.md', encoding='utf-8').read()
transcript = open(f'{ROOT}/site-demo/docs/evolution/kayak-1987-transcript-full.md', encoding='utf-8').read()
evolution = open(f'{ROOT}/site-demo/docs/evolution/index.md', encoding='utf-8').read()

PROMPT = """你是北极民族志与皮划艇技术史领域的资深审稿人（熟悉 Zimmerly《Qayaq: The Kayaks of Alaska》、Heath & Arima《Eastern Arctic Kayaks》、阿留申 baidarka 研究、格陵兰 Qaannat Kattuffiat 复兴史）。下面是中文皮划艇知识库的一篇科普新稿《皮划艇五千年——从一部1987年的影片说起》，其唯一史料锚是同站《Kayak》影片逐句中译全文页（附后）。请做严格的事实审阅：

1. 【影片忠实性·最重要】逐条核对新稿中归给"影片/片中"的每一句史实与引文：是否在译注全文中确有其事？时间戳是否对得上？有无影片没有的内容被写成影片内容（虚构）？有无引文改写失真（对照施主逐句译文）？
2. 【现代补充段核验】§2"五千年口径限定"（直接考古遗存更晚/谱系估计）与§7"1984年Qaannat Kattuffiat成立/Heath是复兴关键推动者"两段，是否准确、有无过度声称？如你的知识与之冲突请给更正与置信度(高/中/低)。
3. 【限定语保留检查】四处敏感转述是否保留了必要限定：①"五千年"口径 ②春猎女性禁忌(1987年人类学记录口径) ③木帽价值换算(片中引用的早期贸易记录) ④三孔阿留申艇=俄国人引进。
4. 【站内口径一致性】对照演变路线总览页(附后)：⑤站"1984格陵兰复兴"表述、"量体裁衣"、Heath & Arima 2004 引用是否一致，有无跨页冲突。
5. 指出任何中文表述造成的史实歧义或因果夸大。
6. 不审文风, 只审事实。输出格式：
## 总评
## 勘误清单
- [错误/存疑/确认] 原文片段 → 更正内容（置信度：高/中/低）
## 现代补充段判定
## 跨页口径一致性
## 需要补充的关键事实（如有）

=====【科普新稿】=====
""" + page + """

=====【影片逐句中译全文(唯一史料锚)】=====
""" + transcript + """

=====【站内演变路线总览页(口径一致性参照)】=====
""" + evolution

req = urllib.request.Request(
    cfg['base'].rstrip('/') + '/v1/chat/completions',
    data=json.dumps({
        'model': cfg['model'],
        'messages': [{'role': 'user', 'content': PROMPT}],
        'max_completion_tokens': 16000,
    }).encode(),
    headers={'Authorization': f'Bearer {cfg["key"]}', 'Content-Type': 'application/json'})
t0 = time.time()
try:
    r = urllib.request.urlopen(req, timeout=600)
    d = json.loads(r.read())
    text = d['choices'][0]['message']['content']
except Exception as e:
    print('[FAIL] API:', e)
    sys.exit(1)
out = f'/tmp/kayak1987_review_raw.md'
open(out, 'w', encoding='utf-8').write(text)   # 先落/tmp再写终路径(防摔丢)
final = f'{ROOT}/ops/gpt_code_review_202612/kayak_1987_scirewrite_review.md'
header = f'# kayak-1987 科普重写稿 GPT事实审阅\n- 送审: {time.strftime("%F %T")}\n- 模型: {cfg["model"]}\n- 耗时: {time.time()-t0:.0f}s\n\n---\n\n'
open(final, 'w', encoding='utf-8').write(header + text)
print('[OK] 审阅完成 ->', final, f'({len(text)}字)')
