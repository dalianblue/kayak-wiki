#!/usr/bin/env python3
"""gpt_review_pfd_1205.py — 救生衣选购指南·GPT事实审稿"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

FACT = """## 检索底稿(2026-12-05取档, 逐字要点)
**浮力分级**(NWSF/RYA/MaritimeNZ/USCG):
- buoyancy aid vs lifejacket: 前者保漂浮允许运动, 无意识者头部可能朝下; 后者浮力分布足以翻转无意识者口鼻朝上(NWSF)。
- Level 50N(ISO 12402-5/EN393): 会游泳近岸有救援; 最小体积; 恶劣水环境作用有限; 不能保护无自救能力者; 需使用者主动参与。
- Level 100N(ISO 12402-4/EN395): 可能需等待救援但多在遮蔽水域; 不适用恶劣条件; 常带头领。
- Level 150N(ISO 12402-3/EN396): 近海恶劣海况通用; 能翻转无意识者到安全位; 多充气式。
- Level 275N(ISO 12402-2/EN399): 远洋重载兜气衣物场景。
- 测试口径: 泳装状态测试(NWSF); 御寒衣物/兜气衣物降低表现; 尺寸不合降低表现(NWSF)。
- USCG新体系: Performance Level 50/70/100(ANSI/CAN/UL 12402-5/4), Level 50/70审批系列160.264/160.276(USCG官网)。
- MaritimeNZ Type405(~50N): 皮划艇/桨板列入适用活动(明确); Type402≥71N; Type401≥100N; 充气≥150N。
**NRS官网产品页(2026-12-05)**:
- 统一Performance Level 70, USCG+TC认可; "Most recreational jackets fall in Level 70"; Level70 profile: Low=上下紧凑浮力板厚手臂活动好/Medium=覆盖多面板薄/High=覆盖多板厚。
- Graded Sizing=分码浮力不同, 买前查分码表(Ninja/Odyssey明确标注; Vector也是)。
- Ninja PFD $159.95: 侧扣side-buckle; Low Design Flotation XS/M 65N/14.5lbs, M/L 70N/15.75lbs, XL/XXL 75N/16.75lbs; PFAS-free回收; 2口袋; 刀位; **Swig Compatible: Yes**; Orbit Fit System。
- Odyssey PFD $179.95: 前拉链; **offshore paddlers**长航; Medium Design Flotation XS/M 65N/14.6lbs, M/L 70N/15.75lbs, XL/XXL 75N/16.75lbs; 5口袋(对讲机+GPS尺寸)+可扩展前袋; SOLAS反光16平方英寸; **Swig Compatible: Yes**; 前后浮力均衡分布=slim-fit。
- cVest PFD $169.95: 前拉链; Medium 16.5lbs(不分码); 5口袋7挂点; 开放水域touring; Swig: No。
- Chinook PFD $179.95: 钓鱼十年畅销; Medium XS/M 14.6lbs, M/L与XL/XXL 15.75lbs; 3口袋; 鱼竿环; 频闪挂点; Swig: No。**[1205补充取档: nrs.com/nrs-chinook-pfd/p7zz 原始HTML原文"YKK® zipper entry plus adjustments on shoulders, side and waist secure the life jacket"+ "A mesh lower back offers added ventilation on warm days"——Chinook穿入方式=前拉链(YKK zipper entry)有官网实锚]**
**Astral**(paddlingspace 2023全系表+paddlingmag 2026评测+baycreek+astral官网):
- YTV: 16.5lbs, Type V, **Pullover套头**, freestyle血统Torso Lock低profile自由度; YTV 2.0(baycreek): 架构不变口袋加大+bluesign回收壳, 1.3lbs, S/M 31-37" M/L 38-44" L/XL 45-51"。
- V-Eight 4.0: 16lbs, Type III, 前拉链, 高网背配高椅背艇, Airescape透气, 1.4lbs, $140, 6调节点, bluesign回收。
- GreenJacket: 16lbs(paddlingspace)/16.5lbs(paddlingmag)两表并存, Type V, Pullover, 白水救援经典, Foam Tectonics分体前板, $395, 2.9lbs。
- Indus: 2024新, 基于GreenJacket, 21lbs浮力(+33%), 大水量白水(paddlingmag)。
- BlueJacket: 16.4lbs(paddlingspace)/16.5lbs(astral官网), Type III, 侧扣, 海划血统, 收纳多; astral官网口径: 大峡谷21天纵深行程场景, 均衡浮力适合kayak/SUP/fishing。
- Airbelt: 22lbs, Type V, 腰挂充气(waist mounted, 0.78lbs不含气瓶)。
- Otter 2.0: 11.5lbs, Type III, 前扣(全系最低档)。
- 其他: Ronny/Linda/Sturgeon(16lbs TypeIII), Layla(16.3, 女款), Ringo(16.3), V-Eight Fisher(16lbs钓鱼)。
**汇山**(淘宝/天猫店铺页, 2026-11快照): 品牌汇山HUIMOUNT, 安徽安庆; 型号"追风者"=桨板成人救生衣轻薄便携透气游泳浮力背心(助浮衣), 128-146元档; 龙舟/车载休闲也标; **认证浮力值与执行标准未在检索结果中出现**。"""

PAGE = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/pfd-selection.md', encoding='utf-8').read()

PROMPT = f"""你是事实审稿人。救生衣(PFD)选购指南新页草稿+检索底稿如下。页面含站长推荐口径段(施主=站长直接提供的场景推荐, 按站内惯例标注"站长口径"入档, 不做外部核验; 但其中涉及产品属性的客观表述[如型号浮力/穿入方式/水袋兼容]仍须与底稿核对)。审稿五查(范围: ①性能/安全因果是否条件化 ②数字与来源归属一致 ③定义/对照表/型号规格与底稿一致 ④选购建议是否越界 ⑤文风: 内部口吻/营销腔/路线句密度)。每条给位置/原文/问题/修法。末行 PASS 或 FAIL。中文。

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
