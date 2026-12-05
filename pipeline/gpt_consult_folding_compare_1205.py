#!/usr/bin/env python3
"""gpt_consult_folding_compare_1205.py — Klepper/FC/澎逸技术分野页·GPT工程咨询(施主1205令)
输出: ops/gpt_code_review_202612/folding_compare_consult_1205.md ; exit 2 = 空产出
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

PROMPT = """你是折叠皮划艇(folding kayak)领域的技术顾问, 熟悉Klepper、Feathercraft的历史产品线与蒙皮框艇(skin-on-frame)工程。我(一休)正在为一个中文皮划艇知识库写一篇技术比较页: "Klepper与Feathercraft的技术分野, 以及中国品牌澎逸(PengYi, FC血统后裔)的演进方向"。读者=DIY建造者与折叠艇用户。**请你先校核我的事实底稿有无硬伤, 再回答改进方向问题。每条结论自标确定性(高/中/低); 涉及尺寸/参数给"工程起点(非文献值)"口径; 明确安全红线。**

## 我的事实底稿(已核来源, 请挑错)
**Klepper**(德维基+官方编年史口径):
- 1907起; 1950 Aerius问世=插接锁止(Snap-On-Lock)+首次侧气囊; "Aerius原则"组装约15分钟(德维基); 熟手组装视频3分45秒
- 骨架: 传统=胶合桦木+白蜡木实木(1936 T6系列: 550cm双人木骨架18kg含座椅=史上最轻木骨之一; 1937巴黎世博会Grand Prix); 现行Aerius 545木骨架23kg含座椅; 1999 Alu-Lite 400首次铝骨架(整艇入一只背包, "鸡尾酒裙原理"=先整架好铝架再经艉甲板拉链塞入蒙皮, 艉部杠杆张紧; 拉链缺点=易故障非全防水); 2016 490 Star用Gabun木19kg(更便宜但骨架蒙皮耐用性有取舍); 现有碳骨架选装(-25%重量, 545碳+TPU约24kg=同级最轻双人)
- 蒙皮: 1920橡胶浸渍棉(硫化, 红→银皮=五层橡胶); 1970 Aerius系换Hypalon+涤纶(Trevira)基布(更轻更抗晒); 无气囊艇保留五层橡胶银皮(高弹性张紧所需); 2020起全TPU(比Hypalon/CSM至少同等耐磨且轻30%); 甲板上层=防水浸渍棉布(宣称唯一透气的艇用面料); 三档=Classic/Expedition(加强艏)/Quattro(四气室增载重)
- 1933稳定舷壁(Bordwände)减少龙骨垫条、淘汰对角撑杆; 1976起减重措施消失(成本合理化)
- 全系可挂帆至5m²(Freewind漂帆/S2/S3全帆); 配件/备件体系持续至今; 累计销量25万条(1907起)
**Feathercraft**(官网口径+创始人Simpson自述):
- 1980/81/82首售年份两说; 2016停产(零件店保留); 温哥华Granville Island
- 骨架=6061-T6铝管(航空血缘; 当时折叠艇无人用铝管; 单一轧厂千磅订购+拉伸公差控制="合适但不紧"); K1全圆管; ST(日本市场)方管→铰链龙骨压下/舷缘收紧上(机动性高直线稳定性差需尾鳍/舵)
- 蒙皮: 早期橡胶尼龙→原型期6密耳透明PE→2000起可焊接聚氨酯(多层涂布+龙骨舭部点焊实心加强条; 官方寿命15-20年; 有艇维护下用超30年)
- K1 15'10"/48磅(1998改款16'6"骨架更轻艏上翘; 1990玻璃钢座圈+艉艉舱口+海袜); K2 19'3"87磅载重700磅(最受欢迎设计); K-Light 1993 12'10"/29磅=零件最少最轻=最畅销; Khats(西格陵兰线条)初版无侧气囊官方承认稳定性对熟手也是挑战
- Simpson遗憾原话: 无法用更低价格造好艇
**澎逸PengYi**(官方说明书, CC BY-SA 4.0, 吴树升; 老吴=苹果配件自动化产线出身):
- 羽船39: 3.9m/座舱宽60cm/13.2kg净重/包装80×45×30cm; 羽船45: 4.5m/15.5kg/90×45×30
- 框架: 16mm圆管 6063-T6挤压型材透明膜阳极氧化(注: 站内另一官方页写6061-T6, 站内两说并存待厂家确认); 型板=HDPE全CNC; 甲板=TPU四层复合(聚氨酯焊接工艺接缝永久密封); 船底=海帕龙; 底部三层加强+侧舷单层加强
- 弹力绳内联骨架(船头框架"内部弹力绳让框架自动成形"); 20步组装无需工具; 龙骨延伸杆双孔/三孔调节蒙皮张力("感到很大阻力, 勿用极端力")
- 沿蒙皮可拆卸独立气室(布筒安装可更换; "蒙皮与骨架紧密配合, 气室处于相当大压力下, 可能渗漏, 建议定期重新充气; 热天划桨后释放气室空气")
- 内置座舱圈+支撑杆; 悬挂座椅(12mm闭孔泡沫+PP板+420D尼龙); 可选: 尼龙防水裙/方向舵+脚踏轨道/储物仓/小腿护板/海袜
- 修补: 聚氨酯胶水+补丁套件+管道胶带现场修复; 保养=2-3月拆洗框架+润滑剂喷涂插入件
- 血统: 2016 FC停产触动老吴; 2023年Kurt携1999年K-Light无偿借参考→研发; 尺寸改16版/蒙皮34道工序; 老吴微博口径"价格降三分之二, 性能达国际水准百分之九十"; 海帕龙加厚龙骨防护条工艺(粘接极难, 瘦二十斤)
- 已有官方改装文档: 座椅改装/脚蹬改装(站内)

## 请回答(编号, 每条标确定性)
1. 校核: 上述底稿有无技术性硬伤或可疑表述? (尤其: Klepper侧气囊的作用定性=张紧+浮力+抚平皱褶? "鸡尾酒裙原理"与FC艉拉链甲板的同构性判断? 6063-T6与6061-T6的工程差异对16mm艇骨的实际影响?)
2. 六维技术分野校核与补充: ①骨架材料哲学(木/铝/碳)②蒙皮张力与浮力方案(侧气囊 vs 管材几何 vs 双气室)③蒙皮材料演进(橡胶棉布→Hypalon→TPU焊接; 海帕龙的特殊性)④舱口与海袜整合⑤组装流程与件数⑥重量-价格-可修性三角。有没有我漏掉的重要工程维度?
3. **澎逸改进方向**(核心问题, 从DIY建造者与用户视角): 基于上述底稿, 澎逸当前设计相对Klepper/FC两系还缺什么/弱在哪? 给6-10条具体方向, 每条: 方向/依据(对照哪一系的哪个实践)/确定性(高中低)/工程难点预判/是否值得做的权衡。注意: 老吴是站内的合作伙伴(CC授权+电话访谈已发布), 建议的措辞应是"谱系对照给出的可能演进方向"而非贬低。
4. 安全红线: 哪些"改进"绝对不应该建议(会引入安全风险或违背蒙皮艇设计原理)?
5. DIY者视角: 三条线各能"偷"什么师(Klepper木骨架可自修/FC公差思想/Pengyi CNC型板图纸化)? 给DIY复刻难度排序(高中低)与理由。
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
open('/root/.hermes/cache/scratch/folding_consult_raw.md', 'w').write(content)
final = '/root/workspace/ops/gpt_code_review_202612/folding_compare_consult_1205.md'
open(final, 'w').write(f"# GPT工程咨询: Klepper/FC/澎逸技术分野页(1205)\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
