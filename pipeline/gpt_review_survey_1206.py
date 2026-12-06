#!/usr/bin/env python3
"""gpt_review_survey_1206.py — 折叠艇综述卡事实审稿(GPT新页必过闸)
用法: python3 gpt_review_survey_1206.py <ch01|ch02|ch03|ch04|ch05> [r2]
输出: ops/gpt_code_review_202612/survey_<tag>_review_1206.md ; exit 1 = API失败
"""
import json, sys, urllib.request, os

tag = sys.argv[1]
r2 = len(sys.argv) > 2 and sys.argv[2] == 'r2'
CH = "/root/workspace/kayak-wiki/source_docs/folding-kayaks-survey-zh/chapters"
ST = "/root/workspace/kayak-wiki/pipeline/staging"
CFG = {
  'ch01': dict(md=f'{ST}/survey-ch01-why.md', ev=f'{CH}/ch1.txt',
               scope='第一章"为什么是折叠皮划艇?"全文(PDF pp.19-33)', out='survey_ch01_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch02': dict(md=f'{ST}/survey-ch02-history.md', ev=f'{CH}/ch2.txt',
               scope='第二章"折叠皮划艇简史"全文(PDF pp.34-43)', out='survey_ch02_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch03': dict(md=f'{ST}/survey-ch03-choose.md', ev=f'{CH}/ch3.txt',
               scope='第三章"选择适合你的折叠皮划艇"全文(PDF pp.44-58)', out='survey_ch03_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch04': dict(md=f'{ST}/survey-ch04-models.md', ev=f'{CH}/ch4.txt',
               scope='第四章"先进的双人艇和单人艇介绍"全文(PDF pp.59-86)', out='survey_ch04_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch05': dict(md=f'{ST}/survey-ch05-gear.md', ev=f'{CH}/ch5.txt',
               scope='第五章"折叠艇的装备和配件"全文(PDF pp.87-104)', out='survey_ch05_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch06': dict(md=f'{ST}/survey-ch06-paddling.md', ev=f'{CH}/ch6.txt',
               scope='第六章"划桨技术:向前划艇和其他要点"全文(PDF pp.105-121)', out='survey_ch06_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch07': dict(md=f'{ST}/survey-ch07-Handling.md', ev=f'{CH}/ch7.txt',
               scope='第七章"操作技能:从码头到开放水域"全文(PDF pp.122-131)', out='survey_ch07_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch08': dict(md=f'{ST}/survey-ch08-double.md', ev=f'{CH}/ch8.txt',
               scope='第八章"划桨和操控双人折叠艇"全文(PDF pp.132-140)', out='survey_ch08_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch09': dict(md=f'{ST}/survey-ch09-ocean.md', ev=f'{CH}/ch9.txt',
               scope='第九章"通晓海洋:海上皮划艇常识指南"全文(PDF pp.141-149)', out='survey_ch09_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch10': dict(md=f'{ST}/survey-ch10-rescue.md', ev=f'{CH}/ch10.txt',
               scope='第十章"培养信心,学习救援技能"全文(PDF pp.150-164)', out='survey_ch10_review_1206' + ('_r2' if r2 else '') + '.md'),
  'ch11': dict(md=f'{ST}/survey-ch11-travel.md', ev=f'{CH}/ch11.txt',
               scope='第十一章"折叠皮划艇的旅行"全文(PDF pp.165-172)', out='survey_ch11_review_1207' + ('_r2' if r2 else '') + '.md'),
  'ch12': dict(md=f'{ST}/survey-ch12-sail.md', ev=f'{CH}/ch12.txt',
               scope='第十二章"皮艇帆"全文(PDF pp.173-183)', out='survey_ch12_review_1207' + ('_r2' if r2 else '') + '.md'),
  'ch13': dict(md=f'{ST}/survey-ch13-camping.md', ev=f'{CH}/ch13.txt',
               scope='第十三章"皮划艇露营"全文(PDF pp.184-200)', out='survey_ch13_review_1207' + ('_r2' if r2 else '') + '.md'),
  'ch14': dict(md=f'{ST}/survey-ch14-fun-mods.md', ev=f'{CH}/ch14_15.txt',
               scope='第十四、十五章合并卡证据(钓鱼观鸟摄影潜水赛艇马达亲子 pp.201-208; 改装方案 pp.209-226)', out='survey_ch14_review_1207' + ('_r2' if r2 else '') + '.md'),
  'ch15': dict(md=f'{ST}/survey-ch14-fun-mods.md', ev=f'{CH}/ch14_15.txt',
               scope='第十四、十五章合并卡证据(钓鱼观鸟摄影潜水赛艇马达亲子 pp.201-208; 改装方案 pp.209-226)', out='survey_ch15_review_1207' + ('_r2' if r2 else '') + '.md'),
  'ch16': dict(md=f'{ST}/survey-ch16-assembly.md', ev=f'{CH}/ch16.txt',
               scope='第十六章"折叠皮划艇装配指南"全文(PDF pp.227-239)', out='survey_ch16_review_1207' + ('_r2' if r2 else '') + '.md'),
  'ch17': dict(md=f'{ST}/survey-ch17-repair.md', ev=f'{CH}/ch17.txt',
               scope='第十七章"维修和维护"全文(PDF pp.240-259, 含附录边界待裁)', out='survey_ch17_review_1207' + ('_r2' if r2 else '') + '.md'),
}[tag]

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

MD = open(CFG['md'], encoding='utf-8').read()
EV = open(CFG['ev'], encoding='utf-8').read()

PROMPT = f"""你是熟悉皮划艇内容审稿的编辑。下面是一篇中文综述稿({'round2核验: 请核验round1修订是否落实、有无新引入问题, 输出从简' if r2 else '初稿'})(自写综述, 事实锚=Ralph Díaz《Complete Folding Kayaker》第二版的{CFG['scope']}; 中文译本由吴树升翻译整理, 经译者授权作本站事实来源, 章节底稿全文附后未截断)。请按本站事实审稿口径逐条裁决。

## 审稿查点(逐条给出: 通过/须修/存疑+依据+具体修改建议)
1. **无锚新事实**: 正文断言是否超出【章节底稿全文】范围。底稿没有的硬事实(年代/数字/尺寸/人名/品牌/型号/地名)一律点名。
2. **数字与换算**: 全文英制→公制换算逐个核对(英尺/英寸/磅/英里/美元), 括注原值是否与底稿一致; 译本自带换算与换算值矛盾处是否如实标注(如34英寸=86.4cm而译本作83cm——综述稿是否已标注)。
3. **时点标注**: 2003年第二版口径的市场数据/价格/型号存续状态是否已标"原书2003年口径", 有无把当年事实写成现在时。
4. **条件化措辞**: 性能因果是否保留原书条件("一般来说/原著口径/在混乱水域"等); 有无单参数定因果、绝对排除句。
5. **归属正确性**: Díaz原著观点/John Heath引语/George Dyson/原作者远征人物各归其主; 译者(吴树升)整理内容与原著内容的层次是否未被混淆; 本站综述判断与原书事实是否分清。
6. **跨页双源风险**: 与站内既有页(Klepper百年船厂/羽船FeatherCraft/折叠艇技术对照/选艇指南)的口径差异是否声明; 综述卡与专页有无重复展开同一细节(综述卡应指向专页而非重复)。
7. **权利红线**: 是否存在原文段落转录(超过短句级引文); 直接引语是否仅限短句且署名。
8. **文风**: 叙事页纪律——叙述流连贯性; 有无清单化压缩叙事源(简史类章节尤查)、合同腔、加粗标签清单腔。
9. **死链与互链**: 延伸阅读链接是否全部指向已上线页面; 待上线姊妹页是否已降为纯文本+(待上线)标注。

## 【章节底稿全文】(唯一事实范围, 未截断)
```
{EV}
```

## 【{'修订稿' if r2 else '初稿'}全文】
```
{MD}
```"""

body = json.dumps({"model": cfg['model'],
                   "messages": [{"role": "user", "content": PROMPT}],
                   "max_completion_tokens": 8000}).encode()
req = urllib.request.Request(cfg['base'].rstrip('/') + '/v1/chat/completions', data=body,
                             headers={"Authorization": "Bearer " + cfg['key'], "Content-Type": "application/json"})
try:
    resp = json.load(urllib.request.urlopen(req, timeout=600))
    text = resp['choices'][0]['message']['content']
except Exception as e:
    print("API失败:", str(e)[:200])
    sys.exit(1)
tmp = f"/tmp/survey_{tag}_review{'_r2' if r2 else ''}.md"
open(tmp, 'w').write(text)
out = f"/root/workspace/kayak-wiki/ops/gpt_code_review_202612/{CFG['out']}"
import shutil
shutil.move(tmp, out)
print(f"DONE {out} {len(text)} chars")
