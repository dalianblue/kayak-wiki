#!/usr/bin/env python3
"""gpt_review_arctic_origin_1204.py — 北极起源页事实审稿(GPT新页必过闸)
输出: ops/gpt_code_review_202612/arctic_origin_review_1204.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

MD = open('/root/workspace/kayak-wiki/pipeline/staging/arctic-origin.md', encoding='utf-8').read()

PROMPT = """你是熟悉北极原住民文化(因纽特/尤皮克/阿留申/Alutiiq)、皮划艇史与内容站事实审稿的编辑。下面是一篇中文图文综述《海洋舟的北极起源》初稿(自写综述, 事实锚=Derek C. Hutchinson《The Complete Book of Sea Kayaking》第14章"海洋舟的北极起源"; 中译本经译者授权)。请按本站事实审稿口径逐条裁决。

## 审稿查点(逐条给出: 通过/须修/存疑, 并说明依据)
1. **无锚新事实**: 正文断言是否超出【事实底稿】范围。底稿没有的硬事实(年代/尺寸/数字/人名/地名/族名)一律点名。
2. **转引与称谓**: "爱斯基摩人"称谓的处理(初稿开场有范围说明, 转述原书时保留其称谓, 其余用族群名)是否执行一致; 有无把不同族群(因纽特/尤皮克/阿留申/Alutiiq)混同。
3. **范围扩大/目的论**: 全称断言、功能解释写成发明因果、传承链未证闭环。
4. **文化敏感性**: 殖民史段落(胁迫划船/人质/射杀)的表述是否克制有据; 对狩猎文化(捕鲸/海獭围猎)的描写是否猎奇化。
5. **文风闸**: 文档式件套/规格表替代叙事/加粗标签清单尾; 叙事连贯性。
6. **图注一致性**: 5 张图注与正文事实是否冲突(视觉核验: 图1=KRABBE摄东格陵兰Ammassalik水面乌伊亚克与皮划艇同框; 图2=KRABBE摄Ammassalik桨手与皮划艇; 图3=Inglefield绘画骨架裸露皮划艇; 图4=Etholén藏尤皮克艇模型蒙皮缝合绑扎微距; 图5=Lindbergh藏格陵兰皮艇模型带三小人)。

## 【事实底稿摘要】(正文事实判断的唯一范围, 来自Hutchinson第14章中译)
- 北极生存: 海洋=主要食物来源(鱼/海豹/海象/海獭/鲸; 油脂照明/皮革鲸须缝制/牙骨制工具); 浮木经育空河与麦肯齐河漂流而来, 极罕见→捕猎须回收鱼叉杆→皮划艇=世代相传最珍贵装备。
- 乌伊亚克(Umiak): 约30英尺平底敞篷捕鲸船, 妇女划桨, 意为"女子之船"(俄语称巴伊达拉)。皮划艇: 速度/静音/抗浪, 称"猎人之艇"。
- 建造: 两块长木板船舷+横梁甲板梁+蒸汽软化木肋骨榫卯嵌入; 翻转后中央龙骨板+两侧偶数板材; 细缝厚皮革填塞; 脱毛海豹皮蒙皮; 甲板中央座舱+木质座舱箍, 骨/象牙针固定, 皮质收缩越绷越紧。
- 区域艇型(Hutchinson考察博物馆藏品并按收藏地命名): 西格陵兰三艇=南希尔兹号/惠特比号/纽卡斯尔号——南希尔兹与惠特比船尾极高(逆风接近猎物时如舵稳向, 猎人可放下桨开枪或掷鱼叉); 纽卡斯尔艏艉低矮保守; 三艇船宽最大16英寸, 座舱内宽可至15英寸, 南希尔兹座舱前腿部空间仅6英寸。东格陵兰艇=通常18英尺最长20英尺, 低矮修长剪刀式艏艉, 速度快, 几乎不受侧风影响。国王岛早期型=船头切入短陡浪, 倾斜甲板排涌浪, 通常单桨狩猎时双桨。麦肯齐三角洲艇与国王岛相似。科策布海峡艇=甲板低平。阿留申拜达尔卡(baidarka, 俄语"皮划艇")=21英尺双人/宽23英寸, 极浅圆底难直立; 三座版=俄罗斯理念(中间舱口载客货)。科里亚克式=9英尺, 仅限平静水域。
- 狩猎: 海獭围猎=从几对到上百人的船队, 静默列队, 发现者举桨示警并划向海獭潜水前位置, 其余围成大包围圈, 反复直至潜水时间耗尽后长矛刺杀(来源: Harold McCracken《Hunter of the Stormy Sea》1957)。捕鲸=距鲸10-15英尺, 瞄准背鳍下方以掷棒投掷涂乌头毒的鱼叉; 格陵兰猎人有时因鲸尾("上帝之手")丧命。1783年夏=数十艘大船从乌纳拉斯卡出发横跨逾千英里往威廉王子湾, 阿留申桨手受鞭笞与人质胁迫, 时速约十英里日夜划, 掉队患病者被射杀——十八世纪俄罗斯殖民的耻辱; 此后阿留申捕鲸在百年殖民后彻底终止。
- 桨: 纽卡斯尔式桨叶镶骨片防磨损, 桨尖狗肩胛骨; 桨杆多数椭圆; 防滴水凹槽或环; 北拉布拉多桨末端排水凸起; 拉布拉多26英尺艇配10英尺桨; 努纳米特桨近20英尺云杉雕成(来源: Nicholas J. Gubson《Nunamiut Eskimo: Reindeer Hunters》1965?); 南希尔兹号座舱内发现左撇子桨(桨叶45度交错); 爱斯基摩人从未用带桨角的桨。
- 消亡与复兴: 国王岛居民迁居大陆, 划艇成表演; 格陵兰皮划艇今多以帆布铁钉制成; 当代匠人(如R. Bruce Lemon拜达尔卡复刻: 聚酯绳框架+尼龙蒙皮缝合)。Hutchinson期待玻璃纤维时代延续传统。
- 原书: Derek C. Hutchinson《The Complete Book of Sea Kayaking》1976初版, 40周年版由Wayne Horodowich修订(Globe Pequot, 康涅狄格州吉尔福德); 中译《海洋舟大全》棚头傀儡译(经译者授权)。
- 图片许可: 图1/2(KRABBE摄)=无限制; 图3(Inglefield绘, National Maritime Museum)=公有领域; 图4(Daderot摄Etholén藏品)=CC0; 图5(DPLA林德伯格藏品)=无限制。

## 【初稿全文】
```
""" + MD + """
```

## 输出格式
逐查点编号裁决(通过/须修/存疑+理由+具体修改建议), 最后"总体判定"(可直接上线/修订后上线/须大改)+须修清单汇总。中文输出。
"""

body = json.dumps({
    'model': cfg['model'],
    'messages': [{'role': 'user', 'content': PROMPT}],
    # gpt-6.1-sol: 仅默认temperature; 参数名=max_completion_tokens; 复杂审稿任务reasoning耗token多→8000(1204实测4000→0字)
    'max_completion_tokens': 8000,
}).encode()

req = urllib.request.Request(cfg['base'].rstrip('/') + '/v1/chat/completions', data=body,
    headers={'Authorization': 'Bearer ' + cfg['key'], 'Content-Type': 'application/json'})
t0 = time.time()
with urllib.request.urlopen(req, timeout=600) as r:
    d = json.loads(r.read())
content = d['choices'][0]['message']['content']
usage = d.get('usage', {})

open('/tmp/arctic_review_raw.md', 'w').write(content)
import os
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = '/root/workspace/kayak-wiki/ops/gpt_code_review_202612/arctic_origin_review_1204.md'
hdr = f"# 北极起源页事实审稿 (1204, GPT, {usage.get('total_tokens','?')} tokens, {time.time()-t0:.0f}s)\n\n"
open(out, 'w').write(hdr + content)
print('DONE', out, len(content), 'chars,', f"{time.time()-t0:.0f}s")
