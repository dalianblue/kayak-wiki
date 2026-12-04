#!/usr/bin/env python3
"""gpt_consult_ia_1204.py — 网站信息架构咨询(初学者友好度改进方案)"""
import json, time, urllib.request, os

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys()

PROMPT = """你是熟悉内容站点信息架构(IA)与新手引导设计的顾问。一个中文皮划艇知识库网站(皮划艇历史与经验档案)的站长反映:**初学者一进网站,看见庞大的内容,不知道从哪里看起**。请从初学者视角诊断并给出具体可执行的改进方案。

## 网站现状

**定位**:皮划艇历史与经验档案(格陵兰/阿留申原住民艇史→现代折叠艇/海划→DIY复建→建造技术→国产案例)。非商业,站长个人维护,内容持续增长(现有47页)。

**读者画像**(站长判断):①完全新手(刚感兴趣,可能还没摸过艇)②历史/文化爱好者③DIY建造者(想自己造艇)④国产折叠艇用户(澎逸)。

**当前导航(nav)全树**:
- 首页
- 演变路线(11页: 时间轴总览/北极起源/格陵兰qajaq/阿留申iqyax/Alutiiq猎帽/现代格陵兰科普+译注/Klepper折叠艇/英式海划革命/1987影片科普+逐句中译)
- 格陵兰专栏(5页: 历史与构造/图勒起源/狩猎一日/装备系统/滚法入门)
- DIY复建(3页: Norsaq投掷板/鸟镖/弯木猎帽)
- 建造技术(2页技术文+《艺术级皮划艇建造》全书12章逐章平铺)
- 澎逸羽船(8页: 产品总览/组装/技巧/FAQ/改装×2/诞生故事/作者)
- 划行日志(blog, 3篇)
- 关于

**首页现状**:极简——"什么是海洋舟"+"从你感兴趣的地方开始"(三张卡片)。没有新手路径、没有阅读顺序指引。

**已知痛点**(站长观察):①导航树太长(尤其建造技术12章全平铺)②初学者分不清"演变路线/格陵兰专栏/DIY/建造"该先看哪个③没有"新手从这里开始"的引导④首页三卡片对不知道自己想看什么的人帮助有限。

## 请输出(中文,按优先级排序)

1. **诊断**:当前IA对初学者的3-5个核心问题(点名具体结构,不空谈)。
2. **新手路径设计**:给"完全新手"设计一条阅读路径(具体到页面名与顺序,说明为什么这么排)。
3. **导航重组方案**:具体的nav树改法(给出改后的nav结构,标注哪些改动成本低收益高)。
4. **首页改造**:首页应增加什么模块(给具体模块清单与每个模块的一句话说明)。
5. **低成本优先**:如果站长只有半天时间,先做哪三件事?
6. **不建议做的**:常见但对这个站不合适的做法(避免过度工程)。

约束:①站长个人维护,方案要可持续(不要设计需要每周维护的动态系统)②内容还会增长(导航要能扩展)③这是历史档案+实用指南的混合体,不要为了初学者牺牲档案性。
"""
body = json.dumps({
    'model': cfg['model'],
    'messages': [{'role': 'user', 'content': PROMPT}],
    'max_completion_tokens': 8000,
}).encode()
req = urllib.request.Request(cfg['base'].rstrip('/') + '/v1/chat/completions', data=body,
    headers={'Authorization': 'Bearer ' + cfg['key'], 'Content-Type': 'application/json'})
t0 = time.time()
with urllib.request.urlopen(req, timeout=600) as r:
    d = json.loads(r.read())
content = d['choices'][0]['message']['content']
usage = d.get('usage', {})
os.makedirs('/root/workspace/kayak-wiki/ops/gpt_code_review_202612', exist_ok=True)
out = '/root/workspace/kayak-wiki/ops/gpt_code_review_202612/ia_consult_1204.md'
open(out, 'w').write(f"# 网站IA咨询 (1204, GPT, {usage.get('total_tokens','?')} tokens, {time.time()-t0:.0f}s)\n\n" + content)
print('DONE', out, len(content), 'chars,', f"{time.time()-t0:.0f}s")
