#!/usr/bin/env python3
"""gpt_consult_homepage_1203.py — 首页改版GPT咨询(海洋舟概况+新手引导设计)
输出: ops/gpt_code_review_202612/homepage_consult.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

PROMPT = """你是熟悉海洋皮划艇(sea kayak)文化、格陵兰传统皮划艇复兴运动和内容站信息架构的顾问。我运营一个中文皮划艇知识库网站（静态站，历史与经验档案定位），需要改版首页。请你给设计与文案方向建议。

## 站点定位（已定，不可改）
- 主标语理念：历史与经验档案——"存在是偶然，失去是必然。为失去而建，因开源而不灭。"
- 垂直两主线：**皮划艇技术演变路线** + **格陵兰历史与技巧推广**
- 三层读者定位：①新手入门（核心集起步+按反馈扩展）②手工建造（Bob授权照+公版建造书+自绘型线图）③进阶格陵兰文化（狩猎用品/生存智慧/民族志）
- 首页现有元素：主标语引用块、2026浪脊嘉年华合影（hero图带摄影署名）、"新手从这里开始"三条链接、本站定位note

## 现状首页全文（施主反馈"太简单了"）
```
# 皮划艇知识库

> 历史与经验档案——存在是偶然，失去是必然。为失去而建，因开源而不灭——即便网站不在了，任何人都能从 GitHub 轻易复原它。重建意味着时间、精力与资源的重复消耗，且未必成功；太多好知识已在历史中消失，再难复原。愿知识以此流传。

![2026浪脊嘉年华合影](assets/hero.jpg)

*封面故事：2026浪脊嘉年华合影，浙江台州大陈岛。（摄影：沈海松）*

**新手从这里开始：**

- [演变路线](evolution/index.md)——格陵兰qajaq→折叠艇→英国革命→现代艇→格陵兰复兴，一条时间轴
- [格陵兰专栏](greenland/index.md)——历史、构造、[滚法入门](greenland/roll-list.md)
- [划行日志](blog/index.md)——每一次下水的环境数据与教训

!!! note "本站定位"
    垂直两主线：**皮划艇技术演变路线** + **格陵兰历史与技巧推广**。不求面面俱到——泛冒险传记与露营为参考层。技术条目标注出处，多书分歧并列呈现，实测下水验证后回填。
```

## 站内内容地图（首页概况与引导可锚的现成页）
- evolution/index.md 时间轴总览：格陵兰qajaq→折叠艇→英国革命→现代艇→格陵兰复兴，七站逐站成段
- evolution/greenland-qajaq.md：格陵兰qajaq专页（狩猎工具/形制）
- evolution/british-sea-kayak.md：英式海划革命（现代海洋舟的直接祖先）
- evolution/kayak-1987-transcript.md：皮划艇五千年（科普页，叙事体，2026讲稿中译改写）
- greenland/index.md：格陵兰历史与构造
- greenland/roll-list.md：格陵兰滚法入门清单
- diy/norsaq.md + diy/bird-dart.md：投掷板/投掷镖复建指南（含安全节）
- build/design-factors.md, lines-plan.md, lofting.md：建造三基础
- build/handbuild/ch01-12：艺术级皮划艇建造全书（吴树升著，12章全文）
- build/pengyi/*：澎逸羽船（折叠皮划艇产品）总览/说明书/改装
- blog/index.md：划行日志（每次下水的环境数据与教训）
- about.md：关于页

## 施主改版需求
1. 首页要**大致介绍海洋舟皮划艇的概况**——让第一次到访的人快速明白"海洋舟是什么、和泳池艇/白水艇有什么不同、它为什么值得一个专门的知识库"
2. **对新手有引导的设计**——不同来意的新手能找到各自的路

## 写作与设计约束（硬性）
- 中文站；面向人的页面叙事优先——**禁用文档式件套**（合同式开头"本页讲清三件事①②③"、规格表替代叙述、加粗标签清单、"本页N条原则"清单尾、高密度破折号）；散文式表达限定语
- 首页概况段的**每个事实断言必须能锚到站内已有页**（上面内容地图）或明确标注"需新写审稿"——不许凭空引入未审事实
- 页面结构尊重mkdocs-material能力（admonition/卡片式grid可选，但勿过度组件化）
- 施主品味参照：好读、有呼吸感、克制（参照Claude文档的可读性，但内容气质偏叙事）

## 请你给建议（每条末尾自标确定性：高/中/低）
1. **概况段**：海洋舟概况应覆盖哪些要点（4-6个）？每点一句话内容方向+应锚到站内哪页（用内容地图的页面名）或标注"需新写审稿"。
2. **新手引导的分流设计**：按什么维度分流最自然（来意？经验水平？目标？）？给2-3个分流方案并推荐一个，说明各自的入口文案方向与落点页。
3. **首页信息架构**：从上到下的区块排布建议（hero合影/标语/概况/引导区/定位note的顺序与取舍），哪些现有元素该保留、哪些该移除或降级。
4. **反面清单**：这类知识库首页最不该犯的3-5个错误（针对本站具体说，勿泛泛）。
5. **一句话slogan候选**：除现有"为失去而建"理念句外，给2-3个更亲和的副标题候选，用于概况段开头或hero区。

输出格式：
## 概况段要点
## 新手分流设计
## 信息架构
## 反面清单
## slogan候选
每条含确定性自标(高/中/低)。"""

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
open('/tmp/gpt_homepage_raw.txt', 'w', encoding='utf-8').write(
    f'finish={resp["choices"][0].get("finish_reason")} usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}')
if len(content) <= 200:
    print('content过短, 详见/tmp/gpt_homepage_raw.txt'); sys.exit(1)
import os
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = f'# GPT咨询: 首页改版——海洋舟概况+新手引导(2026-12-03)\n\n- {cfg["model"]} | 用时{time.time()-t0:.0f}s | usage={json.dumps(usage, ensure_ascii=False)}\n\n{content}\n'
open('/root/workspace/kayak-wiki/ops/gpt_code_review_202612/homepage_consult.md', 'w', encoding='utf-8').write(out)
print(f'OK -> ops/gpt_code_review_202612/homepage_consult.md  用时{time.time()-t0:.0f}s  tokens={usage.get("total_tokens")}')
