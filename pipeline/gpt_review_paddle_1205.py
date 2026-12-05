#!/usr/bin/env python3
"""gpt_review_paddle_1205.py — 四类桨选购指南·GPT事实审稿"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()

FACT = """## 检索底稿(2026-12-05取档, 逐字要点)
**GP量尺**(northpointpaddles/tuktupaddles桨匠口径): 总长=站立举臂中指末节到地面, 推荐82-92英寸区间(约208-234cm), 矮个(<82")加2-4英寸, 高个从总长里减, 宽艇/巡回可加长; loom长≈肩宽, 推荐不短于16英寸(41cm), 宽艇加桨长不加loom(loom过宽增肩负担); loom椭圆截面常见1.5"w×1.125-1.25"h(38×29-32mm); 刃宽3-4英寸可握为度(tuktupaddles: 3-3.5"最佳, <3"效率骤降, >3.5"笨重失GP特质)。
**GP划法**(adanac): 低角度—手低位近座舱, 刃端行程18-24英寸短行程, 躯干旋转带动, 快桨频(起步约60spm), 全桨利用; sliding stroke=滑握; qajaqrolls(OP42): 巡回用90"×2.875"窄刃, 窄刃soft catch软化入水减肩冲击; 浮力大→滚转/支撑反馈清晰(canoesportoutfitters); 肩部工艺=舒适关键"差肩毁桨", 无肩设计便于滑握换边(surf), 初学者常觉得有肩好定位(qajaqrolls); 传统loom=髋宽+手(GP艇只比髋宽几寸)。
**Aleut**(tuktupaddles): 当代形态=叶面一侧微凸一侧近平+通长脊线(rib): 凸面=sculling face(似GP摇橹), 平急面=power face(似欧桨抓水); 脊线增刚+匀排水; 有肩(柔和终止于刃), 手全程只握loom不握刃(与GP不同); 3/5层层压。canoesportoutfitters: power face有明显脊/dihedral减flutter。kayakforum归档帖(个人经验口径): Aleut非对称叶, 肩=挡水沿+握位参考; ~96" vs GP~86"更长更快; 脊线到尖强韧; 桨有弹性对关节好, 滚转末端弹力kick。willowleaf论坛口径(含更正): 传统用法=宽深货运baidarka/umiak(GP配窄低单人猎艇); 现行accepted设计=GP式长渐窄无肩+更长loom+背脊(两说并存)。
**Euro**(paddling.com/touringkayaks/kayakacademy/rei): 长度第一变量=艇宽非身高; 21-24英寸宽→220cm级(210-225区间), 更宽+5-10cm; 低角度+约5cm, 极高角度-约5cm; 早年230cm档→近年220cm档; 身高次要(坐姿手就能触水)。叶形: 低角度叶~20×6英寸, 高角度~18-19×7英寸; 宽叶(≥7")更forgiving(支撑/滚转, 叶角误差不易扎水); 窄叶低角度护肩全天不累。叶面积差小(Werner Shuna 610cm² vs Corryvrecken 710cm²)但强划手可感(小叶强划手有"滑脱"感); 弱划手大叶不更快反增重; 小叶快频=变速低挡省力。截面谱系=flat/dihedral/spooned/wing(touringkayaks); flat全能(前冲+高低支撑), dihedral抗flutter但泄力; **spoon**: 前冲有力但braces/rolls等多样动作逊色, 建议初学者从flat或dihedral起步; kayakacademy: 几乎全部现代欧桨叶面带曲度(power face凹), 曲度越大越不容错; 非对称叶尖=欧桨标配(平衡入水压力)。桨过短+长距离→肩峰撞击风险(kayakacademy); 备用桨=两节可拆(kayakacademy); 容错测试=浅水sculling high brace松握看桨自找角度(kayakacademy)。"""

PAGE = open('/root/workspace/kayak-wiki/site-demo/docs/evolution/paddle-selection.md', encoding='utf-8').read()

PROMPT = f"""你是事实审稿人。四类桨选购指南新页草稿+检索底稿如下。审稿五查(范围: ①性能因果是否条件化——漏"通常/其他条件相近/口径"限定即抓 ②数字与来源归属是否一致(数字必须能对回底稿) ③四类定义与对照表是否与底稿一致, 有无底稿外的新事实 ④选购建议是否越界(绝对化/唯一/必选) ⑤文风: 内部口吻/营销腔/路线句密度)。每条给位置/原文/问题/修法。末行 PASS 或 FAIL。中文。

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
final = '/root/workspace/ops/gpt_code_review_202612/paddle_selection_review_1205.md'
open(final, 'w').write(f"# GPT事实审稿: 四类桨选购指南(1205 {time.strftime('%H:%M')})\n\n模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n" + content)
print('SAVED', final)
import re
m = re.search(r'(PASS|FAIL)', content[-300:])
print('VERDICT:', m.group(0) if m else 'CHECK-MANUAL')
