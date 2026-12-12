#!/usr/bin/env python3
"""gpt_review_pfd_1205.py — 救生衣选购指南·GPT事实审稿"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

FACT = """## 检索底稿(2026-12-12取档, 逐字要点)
**REI expert advice(2026-12-12)**:
- "Avoid cotton in all layers, because it absorbs water and stays wet; seek quick-drying fabrics"
- "Wool dries less quickly, but insulates when wet, so is also a fine choice."
- 干衣: "You adjust warmth by wearing long underwear or another insulating layer under it."
- "Dress for the water temperature, not the air temperature"; USCG口径 cold-water immersion effects can occur as warm as 70F。
**Paddle Boston(2026-12-12)**:
- 温区表: "60F and up low, clothing for the weather; 55-59F moderate, wetsuit or drysuit; 45-54F high, drysuit recommended; below 45F extreme, drysuit strongly recommended"。
- 湿衣原理: "traps a thin layer of water between itself and its skin, must fit snugly, the paddler should not wear any clothes underneath the suit (other than, perhaps, polypro underwear)"。
- "Water conducts your body heat away 25 times faster than air"。
- 干衣: "waterproof garment with latex gaskets at all openings (ankles, wrists, and neck) to keep out all water; insulating layers worn under the suit decrease heat loss"。
**National Center for Cold Water Safety(coldwatersafety.org, 2026-12-12)**:
- "most people will experience maximum-intensity cold shock at water temperatures between 50-60F (10-15C)"。
- "By itself, a drysuit offers as much insulation as a shower curtain, but it does keep cold water off your skin; How long it delays incapacitation depends on the layers of clothing you wear underneath; Thickness = Warmth"。
- 湿衣: "The water in the wetsuit then warms up to the temperature of your skin - about 91F"。
- Semi-Drysuits与drysuits同节并列叙述(半干衣=湿衣家族)。
**Paddling Magazine(2026-12-12)**:
- "water conducts your body heat away 25 times faster than air"; "dress for immersion any time water temperatures are 70F or below"; USCG "any water below 59F (15C) dangerous"。
- "Drysuits are more expensive, particularly those with breathable fabrics"; "When temperatures really dip, a drysuit is the way to go"; "Fleece layered under a drysuit will keep you much warmer than a wetsuit"。
**CDC Cold Water Safety and Survival Vol.2(2026-12-12)**:
- "Cotton: Rapidly absorbs and holds water; Provides no insulation, feels clammy and cold when wet; Wet cotton increases heat loss; Poor fabric choice for wet climate outdoor activities"。
- "Polypropylene, pile, polyesters, Polartec, fleece: Retain most of their insulating ability when wet"; "Wool: When wet it loses some insulating ability; Traps water and is heavy when wet"。
**NRS(2026-12-12)**: "Do not wear cotton, it is comfortable when dry but absorbs water, dries slowly and loses its insulating value when wet"; "Merino wool wicks moisture and is comfortable against the skin"。
**Rafting Magazine分层指南(2026-12-12)**:
- "Fleece is naturally hydrophobic, will absorb less than .01% of its weight in water"。
- "Wool: For dry suit layering, wool is a great choice and excellent insulator; not a good choice for semi-dry gear because it can quickly become waterlogged"。
- "Neoprene is not a good option for wearing under your dry-suit"; "Cotton: Nope, just Nope!"
**站长口径(2026-12-12施主微信口述, 不做外部核验)**:
- 水上运动干衣普遍比潜水干衣便宜很多, 基本千元级别, 建议首选干衣。
- 半干衣不推荐: 价格比较贵, 效果不如全干衣, 只适用南方比较温暖的地方。
- 全干衣里面不是什么都不穿: 聚酯纤维保暖内衣; 还冷加薄抓绒内胆; 0~10℃聚酯保暖内衣+薄羊毛背心足够。
- 单衣袖口领口会湿一点: 袖口撸上去+圆领保暖内衣。
- 野外推荐硬底高帮潜水鞋, 尺码大一点。
- 湿衣只在10~20℃勉强适合, 更适用潜水; 湿衣需水浸布料形成保温层。
- 水上运动一定不能穿棉; 保温内里推荐聚酯纤维/抓绒/羊毛。"""

PAGE = open('/root/workspace/kayak-wiki/pipeline/staging/winter-drysuit-wetsuit.md', encoding='utf-8').read()

PROMPT = f"""你是事实审稿人。冬季干衣湿衣选择指南新页草稿+检索底稿如下。页面以站长一线经验为主干(按站内惯例标注"站长口径", 温区搭配/鞋/袖口细节/价格量级不做外部核验), 原理与安全事实锚国际来源。审稿五查(范围: 1安全与性能因果是否条件化(温区数字尤其) 2数字与来源归属一致(25倍/70F/10-15.6C/45-59F分级等) 3原理描述与底稿一致(湿衣水膜/干衣空气/棉质/羊毛湿态) 4选购建议是否越界(品牌软广/绝对化措辞) 5文风: 内部口吻/营销腔/路线句密度)。每条给位置/原文/问题/修法。末行 PASS 或 FAIL。中文。

## 检索底稿
{FACT}

## 页面草稿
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
final = '/root/workspace/ops/gpt_code_review_202612/pfd_selection_review_1205.md'
open(final, 'w').write(f"# GPT事实审稿: 救生衣选购指南(1205 {time.strftime('%H:%M')})\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
import re
m = re.search(r'(PASS|FAIL)', content[-300:])
print('VERDICT:', m.group(0) if m else 'CHECK-MANUAL')
