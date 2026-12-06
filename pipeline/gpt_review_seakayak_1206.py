#!/usr/bin/env python3
"""gpt_review_seakayak_1206.py — 海洋舟旅行板块 ch1 两卡事实审稿(GPT新页必过闸)
用法: python3 gpt_review_seakayak_1206.py <hull|gear>
输出: ops/gpt_code_review_202612/seakayak_<tag>_review_1206.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request, os

tag = sys.argv[1]
round2 = len(sys.argv) > 2 and sys.argv[2] == 'r2'
_TAGS = {
  'hull': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-hull-deck.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch1_equipment_p21-94.txt',
               scope='艇体/甲板/材料/选艇部分(pp.21-63)', out='seakayak_hull_review_1206' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'gear': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-paddle-gear-safety.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch1_equipment_p21-94.txt',
               scope='桨/服装/标准安全装备/额外推荐装备部分(pp.63-94)', out='seakayak_gear_review_1206' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'capsize': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-capsize-recovery.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch2_capsize_recovery_p95-139.txt',
               scope='第2章"翻船自救"全文(pp.95-139)', out='seakayak_capsize_review_1206' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'support': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-support-braces.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch4_support_braces_p178-191.txt',
               scope='第4章"支撑与支持"全文(pp.178-191)', out='seakayak_support_review_1206' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'paddling': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-paddling-control.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch3_paddling_control_p140-177.txt',
               scope='第3章"桨法与机动"全文(pp.140-177)', out='seakayak_paddling_review_1206' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
}
_CFGNEW = {

  'speed': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-speed-racing.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch6_speed_p207-219.txt',
               scope='第6章"竞速"全文(pp.207-219)', out='seakayak_speed_review_1207' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'waves': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-waves-surfzone.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch7_8_waves_surfzone_p220-248.txt',
               scope='第7章"波浪"+第8章"浪区应对博弈技巧"全文(pp.220-248)', out='seakayak_waves_review_1207' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'tides': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-tides.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch9_tides_p249-256.txt',
               scope='第9章"潮汐与潮汐流"全文(pp.249-256)', out='seakayak_tides_review_1207' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'weather': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-weather.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch10_weather_p257-268.txt',
               scope='第10章"风与天气"全文(pp.257-268)', out='seakayak_weather_review_1207' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'nav': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-navigation.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch11_nav_p269-288.txt',
               scope='第11章"导航"全文(pp.269-288)', out='seakayak_nav_review_1207' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'rescue': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-rescue-procedure.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch12_rescue_p289-309.txt',
               scope='第12章"救援程序"全文(pp.289-309)', out='seakayak_rescue_review_1207' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
  'journey': dict(md='/root/workspace/kayak-wiki/pipeline/staging/seakayak-journey.md',
               ev='/root/workspace/kayak-wiki/source_docs/hutchinson-sea-kayaking/chapters/ch13_journey_p310-356.txt',
               scope='第13章"旅程与远航"全文(pp.310-356, 不含p357起结语)', out='seakayak_journey_review_1207' + ('_r2' if len(sys.argv) > 2 and sys.argv[2] == 'r2' else '') + '.md'),
}
_TAGS.update(_CFGNEW)
CFG = _TAGS[tag]

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

MD = open(CFG['md'], encoding='utf-8').read()
EV = open(CFG['ev'], encoding='utf-8').read()

PROMPT = f"""你是熟悉海洋舟装备与教材内容审稿的编辑。下面是一篇中文技术综述修订稿(round2核验: 请核验round1修订是否落实、有无新引入问题, 输出从简)(自写综述, 事实锚=Derek C. Hutchinson《The Complete Book of Sea Kayaking》40周年版第1章"装备"的{CFG['scope']}; 中译本经译者授权, 全文附后未截断)。请按本站事实审稿口径逐条裁决。

## 审稿查点(逐条给出: 通过/须修/存疑+依据+具体修改建议)
1. **无锚新事实**: 正文断言是否超出【章节底稿全文】范围。底稿没有的硬事实(年代/数字/尺寸/人名/品牌/型号)一律点名。
2. **数字与换算**: 全文英制→公制换算逐个核对(英尺/英寸/磅/英里/英里每小时), 括注原值是否与底稿一致。
3. **条件化措辞**: 性能因果是否保留原书条件("一般而言/取决于/前提/通常"); 有无单参数定因果、绝对排除句。
4. **归属正确性**: 德里克·哈钦森/韦恩·霍罗多维奇/其他桨手(卡芬/莫利等)的观点是否各归其主, 有无张冠李戴。
5. **跨页双源风险**: 与站内既有页(形线六维度/PFD认证分级/四类桨选购)的口径差异是否如实声明为"教材口径vs选购口径", 有无冲突断言。
6. **安全完整性**: 安全纪律条目(舵的注意事项/无舵无鳍控艇/浪区解桨绳/失温数据链/PFD合身三测/信号弹纪律等)有无删减弱化; 新增安全断言是否有锚。
7. **文风**: 叙述段连贯性; 表格逐格是否有来源口径; 有无"本页讲三件事"式合同腔残留。
8. **术语**: flutter=颤振/loom=桨颈/catch=抓水 与站内术语一致。

## 【章节底稿全文】(唯一事实范围, 未截断)
```
{EV}
```

## 【初稿全文】
```
{MD}
```

## 输出格式
逐查点编号裁决, 最后"总体判定"(可直接上线/修订后上线/须大改)+须修清单汇总。中文输出。
"""

body = json.dumps({'model': cfg['model'], 'messages': [{'role': 'user', 'content': PROMPT}],
                   'max_completion_tokens': 12000}).encode()
req = urllib.request.Request(cfg['base'].rstrip('/') + '/v1/chat/completions', data=body,
    headers={'Authorization': 'Bearer ' + cfg['key'], 'Content-Type': 'application/json'})
t0 = time.time()
with urllib.request.urlopen(req, timeout=900) as r:
    d = json.loads(r.read())
content = d['choices'][0]['message']['content']
usage = d.get('usage', {})
open(f'/tmp/seakayak_{tag}_review_raw.md', 'w').write(content)
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = f"/root/workspace/kayak-wiki/ops/gpt_code_review_202612/{CFG['out']}"
hdr = f"# 海洋舟旅行·{tag} 卡事实审稿 round1 (1206, GPT, {usage.get('total_tokens','?')} tokens, {time.time()-t0:.0f}s)\n\n"
open(out, 'w').write(hdr + content)
print('DONE', out, len(content), 'chars', f"{time.time()-t0:.0f}s")
