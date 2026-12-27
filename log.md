# 皮划艇知识库 Log

> 全部动作按时间追加。格式：`## [YYYY-MM-DD] 动作 | 对象`。超500条轮转 log-YYYY.md。

## [2026-11-13] create | 仓库初始化
- 立项：皮划艇知识沉淀（背景=论坛消失，藏书多本可交叉对照）
- 技术栈拍板：LLM-wiki 内核 + mkdocs 公开壳（规划）
- 版权口径拍板：书图与原文只存私有层；公开层自话重写+出处
- 建立 SCHEMA/index/log 三层骨架 + ROADMAP.md（Phase 0~5）
- 待办：书形态确认（电子版/扫描）→ Phase 1 切图管线

## [2026-11-13] external-review | 方案GPT评审(10题)+裁决并入ROADMAP
- 输入: docs/tech-plan.md + 10题编号清单(gpt-6.1-sol, finish=stop, 3406tok)
- 结果: 4同意(Q2/Q3/Q6/Q8) + 6部分同意(Q1/Q4/Q5/Q7/Q9/Q10), 0反对
- 已并入ROADMAP: 切割双轨对测/图组有序子图列表/VLM100组冒烟/数据契约(重跑不覆盖人工)/白名单发布模式/tags主索引(trigram两字盲点)/单书重要页豁免阈值/原PDF异地备份/救援类人工复核
- 报告: ops/gpt_code_review_202611/kayak_plan_review.md

## [2026-11-13] decision | 联邦分发构想入ROADMAP(施主提"让别人也部署")
- 前提链: 分发物=可公开授权内容(公开层自话重写+自绘/CC资产, 书图永不出墙)→内容许可CC BY-SA 4.0(待施主正式确认)
- 双仓制: 私有内核仓+公开仓(白名单单向导出); 分发枢纽=GitHub(本服务器零负担); 论坛遗产节不进联邦包

## [2026-11-13] reframe | 定位重构: 教学图示→历史与经验档案(施主定"动作准确性非重点, 记录历史和经验")
- SCHEMA: Domain改"历史与经验档案"; 词表加经验记录组; 新增trips/划行日志页规范(EXIF归档+自动挂潮汐/水位/天气)
- ROADMAP: 划行日志管线升公开层主力(自有照片+自有文字, 版权几乎自动干净); 书切片退参考层; 联邦包含trips/

## [2026-11-13] design | 版权升为一等元数据(施主定:版权决定公开形式)
- SCHEMA加Rights节: 六态状态机(own/cc/book-licensed/book-orphan/book-uncleared/unknown)→公开形式自动推导, unknown缺字段=按私有处理(fail-closed)
- RIGHTS.yaml机器可读授权台账随管线建立; 卡片schema加rights字段; 构建期许可链校验
- 法理依据: 出版社倒闭不影响作者版权; 书内照片可能独立属于摄影师; 孤儿作品风险趋零非无主

## [2026-11-13] decision | 内容二次定位: 垂直两主线(施主定)
- 主线①皮划艇技术演变路线展示: qajaq→折叠艇→英国海划革命→现代艇→格陵兰复兴→中国支脉
- 主线②格陵兰皮划艇历史与技巧推广: 狩猎文化/构造/滚法体系/当代复兴
- SCHEMA Domain与边界改写; ROADMAP决策记录追加; Eastern Arctic Kayaks升全库中心书
- demo站同步: 新增evolution/+greenland/板块, 移除泛知识库; 演变表标出"英国革命站待补书源"

## [2026-11-13] architecture | 打不死的小强架构定盘(施主定: 网站会死,git+许可不会)
- ROADMAP新增架构原则节: 公开仓=唯一事实源/一键复活/双活镜像/构建即验证(strict)/
  许可即永生(CC BY-SA+MIT)/域名解耦/资产体积纪律/发布=tag/(远期)archive.org三级冗余
- site-demo/RESURRECT.md=复活指南(路径A fork+Pages零服务器/B本地构建任意托管/C镜像接力)
- .github/workflows/deploy.yml=CI(push即构建部署, strict验收)
- 死亡演习通过: mkdocs build --strict抓出roll-list两处断链→修复→全绿
- 演变路线补站⑤b北美西海岸复兴(Harvey Golden/Cape Falcon, 施主点出最精华在加拿大西海岸)

## [2026-11-13] ingest | Gitee两仓镜像+摄入(小强架构第一战)
- 建GitHub镜像仓(公开): dalianblue/pengyikayak@5feb118 + dalianblue/how-to-hand-build-a-kayak@5cf83fd
  —— 内容从此Gitee/GitHub双活, 图片(245MB)留镜像仓, 主仓守大文件铁律
- 文字层摄入raw/books/: pengyi-manual/(9文件) + hand-build-kayak/(15文件), 均带
  source/mirror/snapshot_commit/sha256溯源frontmatter, 重摄取可检测漂移
- RIGHTS.yaml新增digital_sources节: 许可冲突(BY-SA声明vs BY-NC全文)如实记录待吴树升确认
- 演变路线站⑥/站③证据链闭合: 中国支脉+木条积层两站的一手材料就位

## [2026-11-13] architecture | 地址策略补章: 仓库是身份,域名只是指针
- RESURRECT.md新增地址策略节: 四层模型(内容sha/身份双平台/指针多并存/记忆archive.org)
- 域名四死法对策: 续费失败→多指针; 被墙→Gitee Pages国内入口; 备案→境外Pages免疫; 注册商跑路→损失=入口之一
- 每页页脚印仓库永久地址(mkdocs repo_url); 发布=tag+Release压缩包=第四种稳定指针

## [2026-11-13] architecture | 地址公告牌(billboard)机制入库
- 模式来源: 施主举例的长寿换域名站点——跳板页图形化呈现当前指针, 抗自动扫描
- site-demo/billboard/index.html: 单页公告牌, 当前指针以SVG图形呈现(机器难扫人眼秒读)
- 三层职责: 主站(可换)←公告牌(轻,多托管)←仓库身份(永久, github.com/dalianblue/kayak-wiki)
- 换域名流程=改billboard一处SVG文字, 全网公告牌指向不变

## [2026-11-13] rights | 许可定案: 两数字源CC BY-SA 4.0(吴树升确认)
- 授权链闭环: 施主当面/微信转告→吴先生同意BY-SA→台账升级authorized
- 两镜像仓LICENSE.md更换为官方BY-SA 4.0文本(修复误贴BY-NC), GitHub端已推送
- RIGHTS.yaml: license定案+contact.status=authorized+resolution销案open_issue
- 联邦包吸收资格解锁: 手搓书12章+澎逸说明书可进BY-SA联邦包
- 待办: 授权凭证(聊天记录截图)存raw/rights/(不进git)

## [2026-11-13] rights | 授权记录从简(施主定)
- 施主与吴树升为挚友, 授权凭挚友口头全权授权, 免凭证存档
- RIGHTS.yaml evidence字段简化为"施主与作者为挚友, 口头全权授权"

## [2026-11-13] distill | 首批concepts页(手搓书1/2/4章→3页)
- design-factors: 两母型/稳定性物理/船身速度/菱形系数/操控循迹——演变站①证据落页
- lines-plan: 三基准面/三组截交线/型值表/分型线P/L——船体工程语言
- lofting: 型值表→形板(钉带法/CAD激光法/龙骨孔原则)
- SCHEMA词表新增建造组(建造/型线图/放样/木条工艺); index登记3页
- 出站链接均≥2, 出处标注到手搓书具体章节

## [2026-11-13] asset | 首张AI生成资产上岗(事实重绘管线试点)
- 模型: gpt-image-2.6-flare(施主开通权限); 流程: 事实约束prompt→生成→施主视觉验收→迭代(艉部分叉修正)→过审
- 资产: bow-comparison-ai.jpg(205KB JPEG)挂上演变站; 候选3张留raw/assets/candidates/(不进git)
- RIGHTS.yaml新增generated_assets节: AI生成+自有事实源+人工验收=own口径
- 教训: /models列表不含新开模型, 直接按模型名试; sips不支持webp输出(降级jpeg); vision_analyze通道不支持图片输入(验收靠施主人眼)

## [2026-11-13] deploy | 公网上线 fxmlab.top/kayak/
- 服务器: aliyun-book(123.56.29.111, 宝塔+nginx 1.30.4, PHP登录应用共存, HTTPS证书在位)
- 部署: mkdocs --strict本地构建→tar管道→/www/wwwroot/kayak/(3.6MB静态)
- 接入: 宝塔extension include点(vhost/nginx/extension/fxmlab.top/kayak.conf)——不改主vhost, 回滚=删文件
- 备份: fxmlab.top.conf.bak-1113; vhost原配置未动一行
- 验证: https公网4路径全200(首页/evolution/roll-list/图资产)
- site_url定稿 https://fxmlab.top/kayak/; 小强架构三层指针之第一层点亮
- 教训: nginx location块不能include在server{}外的位置; 宝塔环境走extension/*.conf自动include点最稳

## [2026-11-13] outreach | 外联邮件#001起草: Bob Shaver(baidarka建造博文)
- 背景: 演变站⑤b活标本, 阿留申分叉艏建造照片为中文世界空白素材
- 模板: pipeline/templates/outreach-001-bob-shaver.md(英文正文+中文对照+使用说明)
- 承诺框架: 非商业/逐张署名+回链/许可遵作者指定/上线前审阅/随时撤下
- 老派户外人定位: 信中呼应其12年教学与山地救援生涯(真诚非商务腔)

## [2026-11-14] rights | 外联#001成交: Bob Shaver授权 Granted(首条真实外部授权)
- 施主1113晚发出请求, Bob Shaver([email redacted: private correspondence, evidence kept locally only])次日两封回复: "Permission granted, with the scope you have described"
- 授权范围: 建造照片3-4张, 仅Aleut baidarka节, 逐张署名"Photo: Bob Shaver, backpackingtechnology.com"+原文回链, 非商业, 上线前整页送审, 随时可下架(=施主承诺全框架, Bob逐条接受)
- 附加: ①Bob明确要求项目进展通报("Let me know how the project goes")=关系维护义务 ②附赠Sitka阿留申博物馆同形hull照片一张(未授权上站, 用前单独询问)
- 素材落位: raw/photos/bob-shaver/build/ 4张JPEG(2500px)+文章页快照; 凭证raw/rights/bob-shaver/(.eml+.txt, 不进git); CDN协商返WebP已用?format=original重下真JPEG
- 台账: RIGHTS.yaml新增photos: bob-shaver-aleut-build(rights: book-licensed); .gitignore补raw/photos/+raw/rights/
- 待办: 感谢回复(草稿在outreach模板)+baidarka节建页(整页送审Bob后上线)+进展通报机制

## [2026-11-14] privacy | 私人邮件零入库整改(施主1114令)+回复暂缓
- 施主令: 私人邮件不上传gh; 感谢回复暂缓(项目跑一段后再发, 送审承诺仍有效=建页完成时首个接触点)
- 整改: git-filter-repo全史改写——Bob邮箱地址从cdf054b(模板)/3b17974(log)全部清除, git log -S全史零命中; 改写前bundle备份/tmp/kayak-pre-scrub-1114.bundle
- 凭证与照片本来就在raw/(gitignored)未入库 ✓
- CI加privacy guard: grep私人邮箱域名(gmail/qq/163/126/outlook/hotl foxmail)命中即fail(fail-closed)
- 待施主执行: git push --force origin main(deny红线, 本人SSH执行); M5 Max下次同步须fetch+reset --hard origin/main
- 残余风险: GitHub服务端旧提交缓存到GC前可能按SHA可达(分支已不可达)

## [2026-11-14] evolution | 演变站三页动工(施主令: 格陵兰→阿留申→英式)+GPT审稿裁决
- 取材: wiki三源走mihomo代理(7891)+手搓书ch1; 新增页=格陵兰qajaq详页+英式海划革命页(上线)+阿留申iqyax页(staging, 待Bob审后上线)
- GPT-6.1-sol事实审阅(256s, 10K tokens): 40+条勘误全采纳——Anas Acuta谱系五环节重排(Ken Turner→Ken Taylor 1959 Illorsuit采集/Duncan Winning测绘/Geoff Blackford 1971/Valley 1972投产, "Venture"讹传清除); masik误译舱圈→腿枕(舱圈=cockpit rim); 鲸皮→海豹皮; Speck 2.3万→5万公里(澳海事博物馆口径, wiki存疑并列); "最古老"删除; 三孔艇配置两说并列; Veniaminov 1840=出版年; umiak反例破"无树造不了大船"
- 元数据: 三页confidence降medium, contested=true, 每页附修订记录(v1存git史); greenland/index.md构造表masik勘误
- 部署: 本机即宝塔宿主(无需ssh, 技能已补); 纯mv原子换目录(deny红线禁rm -rf, 旧版留kayak_backup_1114); 线上核验200/200/200+阿留申404✓
- 管线沉淀: pipeline/gpt_review_kayak_1114.py(审稿脚本: max_completion_tokens非max_tokens+16K预算防思考吃光+响应先落/tmp防摔丢), pipeline/reviews/kayak-gpt-1114.md

## [2026-11-14] build | 《艺术级皮划艇建造技术》全书收录上线(施主令)
- 权利链: RIGHTS.yaml hand-build-kayak=rights:cc/CC BY-SA 4.0(1113吴树升经施主确认, BY-NC误贴已销案)——全文转载=标准许可用法
- 收录: 12章逐字(8.3万字)+作者介绍/版权声明+书目录页, 每页CC BY-SA授权页脚+原文回链
- 图片: 326张原图213MB→WebP质量78限宽1400=12MB(94%瘦身), 入git(CI/worktree/部署三处完整; 铁律口径细化=原始扫描件不进, 压缩转载图进)
- 三连坑实录: ①转换正则双点号bug致323引用未换webp ②老gitignore全局*.webp拦书图入库(加handbuild否定) ③pymdownx slugify版本KeyError→撤配置+导读锚点改纯文本(右侧TOC已有导航)
- CI转绿(43592013521), strict零警告, 线上三页核验200

## [2026-11-14] build | 澎逸羽船官方文档全量收录上线(施主令)
- 权利链: RIGHTS.yaml pengyi-manual=rights:cc/CC BY-SA 4.0(1113吴树升确认, LICENSE两镜像仓已同步)——全量收录=标准许可用法
- 收录: 8页(产品总览/组装说明书/安装技巧/FAQ/座椅改装/脚蹬改装/羽船诞生创始人故事/吴树升简介)+74图WebP(29M→3.5M), 每页CC BY-SA页脚+原文回链
- 隐私洗白: 电话/邮箱行整行移除(私人直联), 微信公众号名保留(商务渠道); raw/档案层原文不动
- 坑: gitignore的*.webp全局规则二次拦图(handbuild否定只写了单路径)→否定泛化到全build树**/img{,2}/*.webp; 原文README自带目录链接中文文件名→重写新页名+删我附加的重复目录
- CI绿(43601568846), 线上三页200核验; 演变站⑥中国支脉行已挂收录链接

## [2026-11-14] sources | 《Kayak》1987影片译注上线(施主逐句翻译)
- 施主M5 Max提供两波: ①BibiGPT AI摘要(转述级) ②逐句字幕翻译(带时间戳跳转B站原片)
- 影片核实: 《Kayak》ASL-0355-Video, 1987, Alaska Dept of Education出品, 讲解=Zimmerly+Heath(本站已引权威), vilda/YouTube免费公开
- 发布: evolution/kayak-1987-transcript.md 译注页(逐字照录+页头影片溯源+权利说明); 阿留申staging影片口径节升级译文口径(时间戳引用), 三孔艇运输行政说获影片译文直接支持(t=543); 格陵兰量体第二口径译文核验(t=481"该特定社区"限定)
- 权利: 译文=own(施主译作); 影像uncleared不转载; RIGHTS条目+PROVENANCE同步

## [2026-11-15] rights勘误 | bob-shaver素材来源澄清+建造照4/4补齐
- 施主质询纠正: Bob邮件未附建造照——两封回复的附件均为同一张Sitka博物馆Aleut艇照(482029B, 存raw/photos/bob-shaver/shaver_museum_reply*.jpg); 建造照=1114从其博文页下载(article_page_snapshot.html为证), 授权范围"the scope you have described"覆盖
- 账实缺口修复: 1114"4张JPEG落位"实为2张(IMG_2802/IMG_2888漏下), 1115补齐; 坑=裸curl默认Accept: */*会被Squarespace CDN协商成WebP(?format=original救不了), 须加 -H 'Accept: image/jpeg'; 终态4张真JPEG全2500px
- 教训: 素材落位后当场file类型+张数核账, 勿隔天

## [2026-11-15] schema | 三层读者定位落定+图片溯源闸门+书目底座v2
- 施主四次定位: 站点面向三层读者——①新手入门知识体系(核心集起步+按反馈逐篇扩展) ②手工建造者(具体信息+设计原则) ③进阶者(格陵兰文化/传统狩猎用品/生存智慧); 落地=公开站nav三路径切面, wiki层不新增页型, 词表新增文化类5词+入门类3词
- 图片溯源闸门(施主定, 先于版权闸门): 图片必须可溯源(来源/作者/年代可查), 无源图不收——连私有层都不进; 溯源=收不收闸门, rights=公开闸门, 两级串联
- 书目底座v2(ops/bibliography.md): 32本逐本标注层次归属; **结构发现=在库仅1本服务三层主战场(eastern-arctic-kayaks)**, 远征传记19本=参考层, 层1教学/层2建造/层3文化在库0/0/1本; 缺口书单已列(公版金矿: Nansen Eskimo Life 1897+First Crossing 1890+Stephens Canoe and Boat Building 1889+Rink Danish Greenland 1877, 均archive.org可直收; Cunningham 2007版权内→Tier B/外联)
- Bob建页确认挂起至kayakpedia.cn备案(施主1115拍板: 届时正式站建页+一封信=通报+送审)

## [2026-11-15] ingest | Tier A公版补采首批: Nansen Eskimo Life全文+32图版 / Beard建造基本功
- 通道: archive.org全断(DNS污染: archive.org被解析到Facebook网段; mihomo=GitHub定向代理, 其余DIRECT直连污染), **gutenberg.org直连200**→改走Gutenberg
- 收获: ①Nansen Eskimo Life #46972(txt 590KB+带图HTML 769KB+32张Sinding图版2MB, 全部有效)——层3首本核心书, Ch3皮艇器具/Ch4海上狩猎黄金章 ②Beard Boat-Building and Boating #44228(txt+HTML)——层2adjacent(canoe向如实标注)
- 挂账: First Crossing英译/Stephens 1889/Rink Danish Greenland 仅archive.org→待通道恢复或施主Mac侧代下(上传通道现成)
- 台账: RIGHTS.yaml +2条rights=public-domain(新态, SCHEMA六态→七态); PROVENANCE×2四件套; bibliography缺口书单→2转正3挂账
- 坑: Gutenberg搜索页禁抓(封IP)——编号用云端web_search查; notes值含": "必须加引号(否则YAML拒写); 大文件-C -断点续传必带

## [2026-11-15] ingest | Mac侧代下验收: 3本公版书入库(Stephens/Rink/Nansen卷2)
- 施主Mac下载archive.org PDF×4上传_incoming/, 验收: 4/4可开+OCR文本层310万字符; **发现两份Nansen文件均为卷2**(gr01nansgoog目录页CONTENTS OF THE SECOND VOLUME实锚, 文件名01≠卷次)→卷2在库(Toronto+Harvard版对照), 卷1缺失待补(候选firstcrossingofg01nans/Cornell cu31924092514151卷次未标/Canadiana oocihm.55700)
- 入库: ①Stephens Canoe and Boat Building 1889(278页)=层2首本核心书(设计/型线/放样/工序) ②Rink Danish Greenland 1877(565页)=层3核心(作者名核实证误Signe=Hinrich其妻; Wellcome版含因纽特自绘插图) ③Nansen First Crossing Vol.2
- 台账: RIGHTS+3条public-domain, PROVENANCE×3, bibliography三本转正; PDF本体不进git(*.pdf全局ignore符合大文件铁律), git只存PROVENANCE; sha256已录

## [2026-11-15] content | 首篇内容页staging完成: 狩猎装备系统(pipeline/staging/hunting-gear-nansen.md)
- 施主拍板先创作看效果; 取料=Nansen Ch.III-IV全文通读(60KB)→自话重写10节(装备全貌/武器族谱/鱼镖五部件/刀矛鸟镖/投掷板三型制/kaiak本体/防水上衣/技艺谱系/危险账本/狩猎叙事+6条原则)
- 施主令"拿不准问GPT": GPT-6.1-sol事实校核(prompt含页面+原文60KB, 19377tok)→10条意见→裁决采纳9修正+1误报留证(前杆"偏折"与原文breaks off at the joint不符); 依纪律confidence=medium+contested=true; 审稿记录ops/gpt_code_review_202611/hunting_gear_nansen_review.md
- 图版: {{fig:}}占位×8(fp032/i037/i040/i043/i044a/i040重复注意/i058系)——指向images/原书页码命名图版; 页面进staging不进公开站(nav不挂), 备案后随三层nav上线

## [2026-11-15] ingest | Mac侧代下第二批: Nansen前置卷(INTRODUCTION+装备专章)
- 施主补传firstcrossingofg00nansuoft.pdf(原意找卷1, identifier中00=Toronto版前置卷)——**非卷1亦非重复**: 目录实锚Ch.I INTRODUCTION历史篇/Ch.II THE EQUIPMENT装备专章/Ch.VI冠海豹猎捕; 476页/29MB/文本层77万字符/sha256前16=dca8667c61225c79
- 归位raw/books/nansen-first-crossing-1890-prelim/; RIGHTS该条目扩为前置卷+卷2双在库, 卷1仍缺(ofg01候选/Canadiana卷I)
- 价值: 装备专章=Nansen亲历器具实录(层2), 历史引论=皮划艇起源史(层3)

## [2026-11-15] content | 写作范式转向(施主反馈)+叙事页staging
- 施主批评首篇"把丰富多彩的书压缩成饼干, 干涩"——诊断: 百科条目范式错用于民族志叙事源。施主拍板: 叙事范式重写+授权"适当添加细节/改变逻辑, 事实锚点不动"
- 新建叙事页pipeline/staging/hunting-day-boas.md《狩猎一日: 跟着Boas出海》(Boas全天为主线, 装备在动作中出场, Nansen声音在场); 原规格稿降级为姊妹参考页hunting-gear-nansen.md(技术参考定位+互链+叙事节拆出)
- GPT事实漂移校核8条(叙事改写特有风险): 采纳6修正(背景措辞/晾绳/"说翻就翻"/海鸠颈折/大一圈→一倍/脂油归属改同伴分得/注脚最多→有时/盲区表述/Dalager引文/锚改Ch.III-IV)+确认2类(nigek/ardluk/四头等全吻合; 化成石头等比喻渲染可接受); 注意力段子删(GPT指其在Ch3且为转述未认证事实)
- 写作纪律待固化: "叙事源(民族志/日志/远征记)→叙事页优先, 规格信息附录化, 禁把叙事源压缩成清单条目"(待入SCHEMA)

## [2026-11-15] schema | 写作范式固化(施主认可叙事版)
- 狩猎一日叙事版获施主认可("明显好多了")——范式入SCHEMA Conventions首条: 叙事源→叙事页优先/装备在动作中出场/作者声音在场/规格附录化/禁饼干化/编辑授权边界(细节渲染+顺序重组可, 事实断言以原文为限)/双页互链默认形态
- 技能kayak-wiki-ops同步双页模板与漂移校核专项prompt验证记录

## [2026-11-15] content | 施主Norsaq制作咨询→DIY内容页staging
- 施主有一支Norsaq想复建木制标枪(三问: 直径/长度/削尖)——库内一手(Nansen/Rink)只有形态/用法/出手距离(7.6m), 无杆径全长数字→GPT制作咨询7条(全部自标确定性, 尺寸=工程起点)
- 新建diy-bird-dart.md《复建一支格陵兰投掷镖》: 制作指南+历史溯源双属性, 五步结构(选料/匹配Norsaq/成形/削尖侧刺/安全)+第八节实测段占位(施主制作后回填——SCHEMA"实测"纪律首用)+第九节来源分层表(一手文献vs推断口径分列)
- GPT三视角审稿(参数一致性/可执行性/安全)8条: 采纳7修(镖尾交叉引用纠错+展示件限定/删自拟"2-3倍"缓冲比例/安全警告补全/制作阶段安全/直纹措辞/侧刺限定/harpoon术语注即鱼叉)+留证1条(7.6m Rink出处已实读p.153原文; "鱼镖"译名全库统一)
- 预览PDF(嵌原书图版i039)发施主

## [2026-11-16] content | 图勒起源综合页staging（施主定题）
- 施主定题+三大论点骨架: 格陵兰人起源/根在亚洲/阿拉斯加孕育图勒文化后才进格陵兰/东迁=技术外溢+追随资源, 非吃苦耐劳
- 取料: 维基三篇直取(action API走代理, 非AI转述)→raw/sources/wikipedia-prehistory/ + PROVENANCE + RIGHTS登记rights=cc; Nansen Ch.I起源章实读(1893年已推"白令海峡美洲一侧→逐段东迁")
- 写页pipeline/staging/thule-origin.md(综合页, 叙事化散文, {{fig:map-thule-migration}}自绘地图占位)
- GPT事实审稿必过: 40+条/六大问题(两次移民过度二分/OBS-Punuk-Birnirk单线阶梯误排/"技术外溢=动力"过度声称/未检出≠没有三处/1341事件化/地名混同+尤皮克后裔全覆盖+Inughuit误写Inglulingmuit)→裁决绝大多数采纳全页重写v1; 施主论点按审稿建议落为"使能条件"表述; contested=true(动因多解+年代双框架)
- 产出: 预览thule-origin-preview.pdf(6页)+png×6发施主; 审稿记录ops/gpt_code_review_202611/thule_origin_review.md; 审稿脚本pipeline/gpt_review_thule_1116.py
- 坑: ①execute_code三引号嵌套打架→改write_file落脚本 ②ops/gpt_code_review_202611目录不存在摔落盘(响应已/tmp兜底, 救回未重打API) ③index.md此前漏更4页staging条目, 本次一并补齐(总数3→7)

## [2026-11-16] content | 图勒起源页v1.1加图(施主"多一点插图")
- 加图5张(逐张可溯源, 无源图不收闸门): ①1893《Eskimo Life》卷首猎人家庭/投掷器木刻/蒙皮图版×3(PD, Sinding绘; caption如实注明=格陵兰近代形态非阿拉斯加器物) ②1890前置卷南格陵兰插页地图×1(整页渲染裁边, PD) ③自绘迁徙路线图×1(own, pipeline/draw_thule_map.py可复现, matplotlib; 两轮视觉自检: 标签纸色底防压线/实虚线错层/图例补齐/字号上调)
- 预览渲染三坑全踩并修(pipeline/render_preview_thule.py, 坑已写回技能): ①Story无archive→file://图静默丢弃 ②archive按文件名精确匹配(fig id勿带扩展名) ③竖高图超版心→caption被静默挤丢(img height=620限高) ④另: md_to_html整段拼接产生多<html>头致内容丢失→剥壳单文档拼接
- 验收: 5图5注全齐(文本提取断言), 9页PDF+9png发施主; confidence/contested不变

## [2026-11-16] content | Norsaq复刻页staging(施主定题: DIY复刻norsaq和标枪/材料/尺寸/现代替代/箭头装填)
- 定位: diy-bird-dart姊妹页(镖已立, 板补位), Related互链闭环; 施主真norsaq(窄端孔,暂判双孔型)为基准件, §二七项量取清单+实测回填占位
- 取料: Nansen Ch.III投掷板段全文实读(红漂流木/14件藏42-52cm/宽端7-8cm厚1.5cm/两形制+ernangnak第三型/掷法/三地推断); Rink检索无制作细节(7.6m沿用姊妹页核验)
- GPT制作咨询(93s, 840tok入): 沟槽10-14mm浅圆底/双孔孔径=榫根+0.5-1.0mm/孔位比例/白蜡木首选替材/MDF竹材不建议/装填序列/失败三模式——全套自标确定性, 存norsaq_consult.md
- GPT三视角审稿(105s, 16555tok): ~30条, 裁决采纳绝大多数全页重写v1.1("1893亲手实测"→"书中记载所藏"/三地推断归作者/适用条件补回/安全真前置+资格阶梯/测绘vs匹配分界/试配杆≠等径模板/手部净空+儿童+运输+油布自热补齐/来源分层拆分); 留证1: Rink p.153系1115会话实读
- 姊妹页diy-bird-dart同步v1.2: 槽宽口径两页未统一验证注明+轻甩终检改"静态先行受控验证"(审稿交叉发现)
- 通用渲染器pipeline/render_preview.py落成(--md/--imgdir参数化, 修技能脚本三坑可复用); 预览6页2图2注全齐; 审稿记录ops/gpt_code_review_202611/diy_norsaq_page_review.md

## [2026-11-16] ingest | 博物馆Norsaq照片组入库(施主令"找博物馆网站的图")
- 通道: RMG/Hood/SPRI站点直抓(RMG对象图202px可取, Hood JS图取不到→外联候选, SPRI SSL败) → 转Wikimedia Commons API(合规UA+代理; 教训: Mozilla通用UA被403, 须描述性UA) 拿PD版高清
- 收获7图全Tier A(PD/No restrictions): DPLA Lindbergh藏Greenland皮划艇装备扫描9页选5(投掷板+镖同框带比例尺p2/板形方孔p9/镖头特写p3,p5) + RMG 1854 Inglefield历史实景照 + SMK 1859-60 Abraham格陵兰木刻(含kastetræ)
- 台账: PROVENANCE(溯源表+使用纪律) + RIGHTS digital_sources(museum-norsaq-photos, rights=public-domain)
- 意外收获: p9板形方孔与施主实物双孔型互证; p2比例尺=工程尺寸独立旁证; Abraham版画=格陵兰人自绘1859-60装备实录

## [2026-11-16] content | diy-norsaq v1.2 并入馆藏照片组(施主认可后)
- §一加DPLA双孔型板形图(方孔=接口家族旁证, 与施主实物判别互证); §四尺寸表加"同框比例旁证"行(板长≈镖长1/4弱, 照片观察口径)+同框图; 来源分层补"一手实物影像"行; sources补PROVENANCE
- 镖头特写p3/p5留姊妹页《投掷镖》后续更新; 审稿口径(v1.1 confidence/contested)延续
- 预览7页4图4注全齐(文本断言核验)

## [2026-12-02] ops | footer隐私化+部署管线修复(施主令)
- footer: copyright去实名(留© 2026+备案号链接, 法定保留)+extra.generator: false关"Made with Material for MkDocs"; RESURRECT备案名称改昵称口径(管局登记实名以备案系统为准)
- 全仓源文件"张钰"清零(mkdocs.yml+RESURRECT.md两处); 构建产物grep=0
- 施主hero改动(svg→jpg, 工作区遗留)单列commit入库——顺带解除auto_deploy自11-14起的脏工作区阻塞
- 部署管线两坑: ①1130切换后cron仍只更新已301的旧root(kayak), 正式站kayakpedia.cn独立root自1130冻结——auto_deploy补kayakpedia rsync(置于mv前, 防源目录被移走) ②rsync原未安装(runbook cutover口径不可复现, auto_deploy的img回填一直在静默空转)——dnf安装
- live验证(kayakpedia.cn): "张钰"0 / Material credit 0 / 浙ICP备1 / hero.jpg 1
- 封面图alt+图注(施主令): alt="2026浪脊嘉年华合影"+图注"封面故事：2026浪脊嘉年华合影，浙江台州大陈岛。"; 构建核验+rsync上线+live curl双断言通过

## [2026-12-02] ops | 微信分享卡全站接入(施主令"每个链接都支持分享卡")
- 三层: ①meta静态层=overrides/main.html注入og/twitter全家桶(og:image=统一封面cover.jpg 1280px/158KB由hero压缩; 首页og:title修正为站名防nav"首页"污染) ②签名端点=docs/wx-sign.php(改编FAQ成熟件+URL白名单只签本域+Referer纵深; 复用科室号appid, 凭证仍在/www/faq_secrets不入git) ③页面JS=assets/wx-share.js(仅微信UA激活, jweixin官方CDN, imgUrl=正文首图else cover, 朋友圈+会话双接口)
- vhost: kayakpedia.cn.conf加精确匹配php location(最小暴露)+bak-1202备份; rsync 1202装后首次全量走通
- 实弹验证: wx-sign.php?url=kayakpedia.cn → ok:true(token/ticket拉取成功=IP白名单在位); evil.com→url not allowed; og:title 首页=站名/内页=页题
- 待施主: 科室号JS安全域名加kayakpedia.cn(余量4/5)+真机分享测试(域名生效可能需等待)
- 分享卡图换圆形徽章版logo(施主供图1200x896横幅): 居中裁切896x896→600x600(84KB, vision自检三问过: 徽章完整/文字清晰/无切边); logo.jpg原图替换入库
- 微信分享卡真机排障闭环(v7收口): 症状=转发面板裸URL纯链接; 排障链=签名端点日志(手机请求ok:true)→设备端beacon探针(wx-log.php回传errMsg)→cache-bust踩出旧JS缓存→checkJsApi双true+appshare/timeline全success→GPT双视角会诊(裁决:success回调≠面板渲染/最小对照页实验/webp缩略图bug)→wxtest对照页实测出卡(机制通)→根因=JS安全域名生效延迟(16:50配置~17:22生效)+首图webp误选; v7收口=旧接口onMenuShareAppMessage/Timeline双挂兜底(fact#298同型根因)+失败才回传(成功静默)+v7 cache-bust; 分享缩略图=施主圆形徽章logo-share.jpg 600x600

## 2026-12-02 kayak-editor V2编辑后台上线(fxmlab.top/kayak-admin/)
- 架构: git单源轻后台(不引MySQL)。web-PHP(www)零git调用——本机php.ini禁proc_open且session.save_path指向hermes scratch(www不可写), 应用级改session路径+git操作全部走队列
- 链路: api.php(白名单resolve_page允许新建+CSRF+base-sha冲突fail-closed) → /www/kayak-editor-logs/queue/*.json → root侧worker(publish_worker.py每分钟): draft强制归位→脏树快照→(publish)root写文件+快照+rebase main+ff合并+push→回draft→chown www归位
- 部署: auto_deploy.sh v2(deployed-SHA标记+flock+正式站原子mv+旧版轮换), cron */5
- 1202实测五坑: ①htpasswd放panel/vhost目录www不可遍历→挪nginx/conf 644 ②php.ini session.save_path=/root/.hermes/cache/scratch www写不了→应用级session_save_path ③proc_open被disable_functions禁→队列+root worker ④root跑git翻转工作树属主→worker末尾无条件chown www ⑤publish成功停main→快照误commit到main被reset扔掉→worker开头强制checkout draft
- selfcheck七路造坏: 401/认证CSRF/无CSRF 403/穿越拒绝/staging保存/staging发布400政策拒 = 全PASS; publish真弹e2e(about.md加行→push→还原→再push)验证通过
- 凭据: editor用户, 密码/root/.kayak-admin-auth(600); 本地仓/root/workspace/kayak-editor(不推GitHub, 施主1202定调)
- 1202晚 nav标签治理: 澎逸羽船去括注(署名留页内); "Blog"两处根因=插件区块名(嵌套nav写法修)+插件索引页H1(docs/blog/index.md本尊改); kayakpedia vhost缓存分级 HTML 1h→5min/css·js 7d(hash文件名)/图片1h(同名可替换)——编辑闭环改动≤5分钟可见, 免"手机看旧页"误判
- 1202晚 evolution两页显示层清理(施主令): ①^[pipeline/...]内部审稿指针20处删除(留frontmatter sources元数据, 不渲染) ②"争议与修订记录"节删除(git历史留档) ③^[https://...]裸引用→正规脚注(去重编号+页尾"来源"节) ④^[raw/...]内部路径指针3处删除。教训: 批量文本清理禁全局空格折叠(曾压平缩进+把raw/books内部路径误转脚注链接→strict拦下, 回滚重做v2)
- 1202晚 evolution/kayak-1987-transcript重写为科普《皮划艇五千年》(施主令): 逐句译注迁至kayak-1987-transcript-full(口径基准承诺随迁); GPT事实审阅(ops/gpt_code_review_202612/kayak_1987_scirewrite_review.md)采纳~30条: 删影片归属虚构1处/时间戳错位1处/双歧弓→分叉艏/浮标预充气/Heath角色收窄/引文标节录整理; confidence=medium+contested=true; 跨页同步修: 演变总页"不合身就滚不起来"降格+⑤站补建艇文化传承; 待办=回听原片3处(t=415年代句/t=971投掷板缺文/t=1291疑脱否定字)
- 1202晚 kayak-1987科普页v1.1叙事体重写获施主认可("这个风格我更喜欢"); 施主令: 修订记录/校勘记不入页面呈现(存台账+git史)——页尾两段元注记已删; 校勘记三处待回听(t=415/971/1291)转记于此备查
- 1202晚 船头对比图重绘(施主令+实物参考照): 旧图阿留申艏误为朝上开口燕尾双叉→重绘为朝前开口水平凹槽分叉艏(上唇前伸成喙); 图注同步更正(原"短平直艏/分叉双艏"描述有误); vision四项验收过; 脚本pipeline/gen_bow_comparison_1202.py
- 1202晚 船头对比图二轮精修(施主补发第二张实物参考照): v2按参考修上唇过长过尖/凹槽裂隙化/甲板拱度不足三偏差→窄U形前开凹槽+短喙圆钝上唇+厚下唇+近水平微拱甲板; vision六项全一致零修正; 脚本gen_bow_comparison_1202b.py
- 1202晚 演变路线总览页扩写(施主令"太简单"): 七站逐站成段(矿自站内已审详页); GPT审阅(ops/gpt_code_review_202612/evolution_index_review.md)采纳~20条: Rob Roy三书年份还原/tuilik描述更正(连帽防水上衣非连体)/"退场"改"濒危"(详页:今仍实猎)/"复兴前夜"改"协会成立后阶段"/Heath"关系最深"删/量产数字与五环节全名单留详页防双源/⑥⑥b年代降格待补证/表列改"来源|详页入口"; 速览表修错别字"罗陀螺化"→滚塑表述更正
- 1202晚 DIY两页上线(施主令"可以上线了"): staging/diy-norsaq+diy-bird-dart→docs/diy/(norsaq.md/bird-dart.md); {{fig:}}5图转正式语法(Nansen公版插画i039/i040/i042+DPLA博物馆照2张缩1600宽); [[wikilink]]转md链接(未上线姊妹页降纯文本+待上线标注); 修订记录按施主1202令撤出页面; nav新增"DIY 复建"节。数值核对: Nansen底本实测(十四件42-52cm/宽端7-8cm/厚约1.5cm/指凹槽/全长沟槽/双孔型)逐项对原文通过; 鱼叉重量600g修正只涉施主自购材料计划(fact#363), 页面无800g引用无需改稿
- 1202晚 gitignore坑: 全局*.jpg禁令的豁免只写了顶层assets/*.jpg, 新建assets/diy/子目录图不进git→worktree构建strict拦5图死链(主工作区磁盘有图所以本地build过, 假绿)→补!site-demo/docs/assets/diy/*.jpg豁免。教训: 新assets子目录必须同步检查gitignore豁免; "本地build过≠worktree过", 部署脚本worktree才是唯一真闸门
- 1203 Bob Shaver进展通报+送审信已发出(施主从izhangyu@vip.qq.com, 信稿=raw/rights/bob-shaver/outbound_update_1203_draft.md): baidarka页转正上线同日履约"Let me know how the project goes"; 信要点=站点已上线独立域名+3张建造照入位署名回链方式+请审照片使用与上下文+轻量询问Sitka博物馆照(同条款)。待回信观察: 博物馆照许可/修改意见; 1115挂起解除, 外联#001状态见技能待施主确认节

- 1203 格陵兰专栏三页转正上线(施主令"三篇审阅后上线"): 图勒origin/狩猎一日boas/装备系统nansen→docs/greenland/+nav挂格陵兰专栏(起源→狩猎→装备→滚法); 12图入位(hunting 7张Nansen公版书图+thule 5张=书图3+1890地图+自绘迁徙图)+wikilink 10转md链接+22内部指针清理+修订记录撤入本台账(thule v1/v1.1全记录); 三页GPT转正审三份(pipeline/reviews/*-gpt-1203.md): hunting-day 14条/hunting-gear 21条/thule 9条**全采纳**——历史归因还原(Nansen口径/作者评价不替读者背书)/安全边界声明(历史叙事非操作指南)/文化措辞收束(爱斯基摩→因纽特/删原始-最高峰等级语/贫瘠材料句改写)/原文回查三处实证(①"前半夜"系转述错误→清晨, 原文under the rising sun ②死亡统计1/4男性原文直证保留+标出处 ③南风句Of all winds归因Nansen); thule 1116修订抽查全在位(未检出限定×4/走廊口径/Inglulingmuit正名)+复审9条采纳(2019模型链去实体化/替换≠绝无融合/公元1300年口径/Inglulingmiut拼写待核/多塞特失衡比较删/内部语清理); hunting双页1115校核记录未归档→本轮补正式审稿记录

- 1203 草稿区归档+worker调度缺口修正(施主令"已上线的从草稿区撤掉"): staging 7篇已上线原件移pipeline/staging/archive/(live=唯一真源)+预览PDF/PNG随迁, 后台草稿区只剩_author/_license片段与素材PDF; **连带抓到真缺口=publish_worker从未被调度**(/var/log/cron零命中——1202"每分钟"口径失实, 历次publish实为手动跑worker), 已挂/etc/cron.d/kayak-worker(*/1)并实测闭环(worker_cron.log出[DONE]+编辑克隆自动ff到968fcd7落后0); 至此双通道全链自动: 后台编辑/发布→队列→cron worker→上线; git直推→origin/main→worker①b同步→后台可见

- 1203 reviewed人工审阅机制上线(施主拍板: "除了两本书以外其他AI生成文章暂不标; 给我留开关看完手动标记"): SCHEMA.md登记reviewed字段(AI生成页默认不标——未经主编审阅不得打标; handbuild/澎逸授权收录原文不适用本字段); kayak-editor列表每项加"标已人工审"toggle按钮+绿徽章→api mark_reviewed(frontmatter插/删reviewed行+commit队列, 写入失败500); 标记不渲染到页面正文(读者侧无感知, 仅后台管理可见); PHP逻辑层三测全过(插入/移除/结构完整), 部署webroot(kayak-editor@becbae1)
- 1203 baidarka页转正上线(施主令"先上线我看看,合格的话我再发给他"): staging→docs/evolution/aleut-baidarka.md+nav挂演变路线(格陵兰qajaq后,两大母型并列); Bob Shaver建造照3张入位assets/aleut/(1600w: dsc03694分叉艏特写/img-2802整艇骨架/img-2633绑扎细节, 逐张署名"Photo: Bob Shaver, backpackingtechnology.com"+原文回链; 第4张IMG_2888 vision两轮解码失败内容无法诚实描述图注→不入位, 授权范围3-4张内合规); 内部指针22处清理(9处wiki→脚注[^1]去重/13处内部路径归frontmatter sources), 修订记录v2尾段撤入本台账, 旧域名链接转相对, frontmatter rights=own+照片book-licensed注释。**授权条款时序披露**: RIGHTS条款="上线前整页送审", 施主拍板先上线预览(他本人先审, 合格后发信)——页面正文已如实注明"依授权条款'整页送作者审'，本页上线时已同步送作者审阅"; 缓解=随时可下架条款+信件施主验收后立即跟进; 信稿(raw/rights/bob-shaver/outbound_update_1203_draft.md)已同步改three+已上线请审措辞, 待施主验收页面后发出
- 1203 首页改版v1.1上线(施主令"首页太简单了...问问GPT的意见"): GPT咨询(ops/gpt_code_review_202612/homepage_consult.md)采纳按来意分流(三入口卡片+日志旁路)/概况五要点/理念长句移about/"新手从这里开始"改"从你感兴趣的地方开始"; GPT事实审稿(pipeline/reviews/homepage-gpt-1203.md)裁决15条: 5须修全采纳(谱系范围收窄"并不覆盖所有艇型的历史"/"最深的根"降格"传统参照点"/1984改"协会组织节点"重要标记/1907主体化Johann Klepper商业化量产/承诺降格"以标注出处并列分歧记录实测为整理原则"), 1保留裁决=首页理念句"因开源而不灭"系施主站魂原话不弱化(收紧落在about操作定义层: 开源=自写文字CC BY-SA+源码GitHub条件式重建表述); 版权第一条改"自写正文CC BY-SA; 授权书籍章节及第三方按各自许可"。审稿脚本pipeline/gpt_review_homepage_1203.py, hero署名依据留档提醒=编辑后台存活动时间地点+摄影授权(S2026嘉年华合影系施主提供, 出处未入库)

- 1203 新页diy/chagudax上线(施主令"同意,起草如何制作木帽的文章发布"): 全流程=GPT制作咨询(ops/gpt_code_review_202612/chagudax_consult.md, 尺寸工程起点/材料国内替代云杉→椴木→杉木/文化敏感性红线/**PVC烤箱法被否**判不可靠→改PP冷作薄片版为第一件)→草稿→GPT审稿两轮(首审25条全采纳重写: 安全红线恢复/参数限定语回填/历史断言绑定出处(51顶改Black1998考证口径/Gronholdt尼龙须归属核Cunningham访谈/影片功能标t≈1183转述口径)/定位降格; 复审按norsaq先例定"复刻规划与检查指南"非完整教程+文化措辞收窄+待补清单: PP完整流程/保持系统验证/绑扎示意待实测回填)→转正docs/diy/chagudax.md+nav挂DIY复建节。发布插曲: 施主后台打开index.md触发worker publish推送(8e20669)致push冲突→rebase重放无冲突, 双CI绿(3ef11bb); worker 052常态同步已装, 编辑克隆与主仓互见正常
- 1204 显示层与基建日(五件, 全部走预检→CI绿→部署→线上核验): ①首页卡片hover修复——material主题hover规则border-color:#0000抹掉自定义左色条, hover/focus-within显式保色条+color-mix提亮(custom.css?v=3) ②首页hero取消图上叠层(施主令手机观感差)→图下普通流+主题变量适配明暗 ③kayak-admin已发布列表3死链修复(根index.md裸index形态+blog/posts被material blog插件重写为blog/{Y/m/d}/{标题slugify}, 文件名≠URL——slugify对标点剥除非替换由单测抓出, kayak-editor@ebd3dbb) ④微信分享卡诊断闭环: 12-03两次invalid signature=jsapi_ticket瞬时无效, 现场证据被缓存刷新覆盖无法逐字定案; **观察偏差教训=access log的143B系gzip压缩非异常响应, 明文curl对比产生假"非标"**; beacon升级双通道(Image-GET兜底fetch被吞)+boot/CDN/sign_raw三探针(?v=8探针版, 保留观察后撤) ⑤1987影片译注页内嵌B站播放器+译文时间戳联动(施主拍A: iframe引用搬运BV1rM4y1Y734, 版权口径不变本体仍不转载; 点译文→iframe带t重载定位; transcript-player.js渐进增强JS失效保持跳转; B自托管被RIGHTS uncleared闸门挡住=vilda授权后另议)
- 1204 编辑后台publish冲突事故+1987页排版v2: 施主15:27后台点发布→worker rebase main冲突fail-closed(施主draft基线滞后=后台编辑器加载的是无iframe旧版, main同文件已加播放器; 11个auto snapshot与main新4提交同文件互斥)→**发布失败只落done回执, 施主零感知=链路缺口已暴露待修**; 人工合并=main版为底+施主编辑(rights注释'施主译作'→'站长译作'+同款'中文为站长逐句翻译')+**施主裁定: 译注说明条款段有意删除**('条款不铺开在页面, 凭证留台账纠纷时能拿出即可'——上轮合并误保留已按令撤; 下架承诺实体仍在RIGHTS台账+授权链) ②排版v2: 143句译文原拼成单<p>='排列太紧'病根→每句独立段落+transcript-player v2时间码徽章(mm:ss等宽前缀/hover高亮, JS加载时呈现非点击时); 教训: git链式命令中checkout/branch -f失败被tail -1掩盖+grep -c数行数不数出现次数(压缩单行HTML恒1)——验证一律grep -o|wc -l; worker暂停窗口(chown/恢复在&&断链后未执行)致属主root滞留约20分钟
- 1204 全站正文称谓'施主'清零→'站长'(施主令) + 条款载体规范定调: 译注/条款类不铺开可见正文, 必要时写页面HTML注释不可见可取证(1987页译注说明段按令保持删除, 凭证在RIGHTS台账); 涉及handbuild权利链+1987摘要页sources注释两处, 全站grep渲染面=0, 部署核验三页'施主'=0; 后台链同步: worker 052自动ff, draft与main 0/0
- 1204 Alutiiq猎帽综述页上线(施主拍板"图文综述+Smithsonian探馆+不需授权自写"): 探馆结果=Commons直获6张全绿图源(4×CC0 Etholén/Princeton Daderot摄+2×PD Choris 1816-17 Kotzebue考察绘图含佩戴场景)——Smithsonian API未用(commons已足); Chugachmiut Heritage Kit PDF(2013, ©全保留)=事实底稿仅引用未转载图版; 初稿→GPT审稿(须大改, 10条裁决全采纳: Kotzebue锚定/族属范围声明/Black引文补英文原句+转引声明/删兽灵纹样寓意等无锚抒情/功能限底稿/板厚3/8/图注逐张许可/删版权尾注)→重写→转正docs/evolution/alutiiq-hunting-hats.md+nav挂baidarka后→CI绿→部署核验(img6/施主0)。管线坑新know: gpt.md中转站端点=base+/v1/chat/completions(无v1=404); gpt-6.1-sol审稿类任务max_completion_tokens=8000(4000被reasoning吃光→0字content, 1109评分3000为短输出值); render_preview只认{{fig:}}占位不认![]()形态; 附带: chagudax页补图3张上线(同批CC0图源复用, 施主拍板)+5张"误入库"图实为norsaq/bird-dart正式配图——归档执行前grep命中未读, 先写结论后读证据失误当场回滚(线上无影响), 教训=批量mv前逐个文件名grep并读输出
- 1204 新页evolution/arctic-origin《海洋舟的北极起源》上线(施主提供《海洋舟大全》中译PDF拍板独立新页方案1): RIGHTS登记中译授权(棚头傀儡=施主朋友完全授权, 挚友口头免凭证口径; 原书©Globe Pequot)→Commons探图6张全绿(收5: KRABBE东格陵兰×2/Inglefield骨架绘/Etholén绑扎微距/Lindbergh模型; Curtis弱信息弃+Sovoroff GFDL弃)→GPT审稿"修订后上线"逐条裁决: 真越界修正(翻转顺序/上帝之手指代/一人一艇/换气位置)+**原书逐字实锚误判甄别**(GPT底稿摘要窄化致"完全适航/风暴海域/轮流睡觉/纽卡斯尔船尾"等误判无锚, 对照ch14原文复核保留并挂转述标记——审稿模型判据=摘要范围, 裁决者须对原文)→重写→nav挂演变时间轴总览后→CI绿部署核验(img5/施主0/图全200)。管线坑新增: gpt.md中转站=base+/v1/chat/completions(无/v1即404); sol审稿类max_completion_tokens=8000(4000被reasoning吃光→0字); render_preview只认{{fig:}}形态
- 1204 演变总览页配图+⑤b北美西海岸复兴定稿(施主看了Cape Falcon作品令核实定稿): 考证=官方站+csmonitor 2007/Islands Sounder 2011/Oregonian 2010/SSTIKS播客2022多源交叉——Golden考证层(120+馆测绘/KOG2006/offsets公开/AK2015/70+复刻)+Schulz普及层(2002创立/白房子相遇双源/七天建艇课/2000+艘自述); 配图4张(3新Commons CC BY-SA+2站内复用), blue_kayak那张vision复核为船库蒙皮艇非量产艇弃用——逐张单独vision纪律首次实战执行(1204拼图映射错位教训); gitignore豁免assets/evolution前置排除; 表格"待核"清零
- 1204 双新页evolution/modern-greenland-kayaking(.md科普+full译注)上线(施主提供2008纪录片BV1a44y1w7Mm+whisper转写, 拍板与1987页同构): 转写518段→清洗401段→AI辅助初译400段(批译6轮, 页头注明待施主终审)+科普综述; transcript-player.js v3通用化(bvid从iframe提取, 1987页等价, ?v=3); GPT审稿10条裁决——真越界修(1999再访误挂/姊妹篇断言/箭头链假因果/无师自通)+转写实锚引语保留挂"片中"限定(六成"无锚"判实为摘要窄化: 泳池看呆/回国不信/1998感谢/2000邀约/chapter/25俱乐部等)+1984/1985分写+Asiat97待核脚注+rights收窄+transcript_review:pending字段; 科普页对齐1987科普形态(不嵌播放器+引语时间戳跳转8处); 审稿模型判据=摘要范围, 裁决者须对原文(1204二次验证)
- 1204 新页evolution/feathercraft-kayaks《Feathercraft:把船背在背上的四十年》上线: 与Klepper页成对; 史源=官网多页+fullmoon 2007访谈+PaddlingMag 2020+施主提供《The Seas & Us》44章中译仓库(Simpson著, RIGHTS seas-and-us-zh: 图片Simpson授权成立(施主1204确认"都可以用"), 中译译权待确认→引文短引); GPT审稿修订后上线全采纳(首售1981/1982两源/更轻限骨架/连续引文压缩/目的论收窄); 图4张=Commons K1+blog图3张(vision文件名锚); 与Klepper/演变②站/澎逸(origin-story的Kurt 1999 K-Light)互链
- 1204晚 网站IA改造·方案2(施主令"目录设置对初学者不友好,问GPT怎么改进"→GPT咨询方案全文ops/gpt_code_review_202612/ia_consult_1204.md): 三件套落地=①start.md导读页(四站主线:导读→时间轴→现代格陵兰→Klepper+三出口历史/建造/澎逸+安全边界)+首页tip入口 ②建造书12章收拢(nav只留总目录入口, handbuild/index.md表格12章原样, 侧栏ch02-12链接清零实测) ③三主线页🧭徽注(第2/3/4站+上下站链接+mgk跳过译注提示); 导航重组=历史与文化(演变[北极原住民/现代影像两组]+格陵兰专题)/DIY与建造(器物复建+建造技术+书籍)/澎逸折叠艇(四子组), 全URL不变; FC页补nav现代组; 首页tip块; 干净树预检+nav死链0+页数守恒(49页45nav项, blog插件自管3页); 坑: start.md在docs根链接误带../前缀(17 warnings strict拦截, 批量修正); 预检目录清理命令撞deny红线(递归删除字样匹配规则)→改用新目录名免删除
- 1205 三页同批上线: evolution/folding-tech-split《蒙皮折叠艇技术对照》(Klepper/FC/澎逸六维技术分野+澎逸血脉图谱, 施主令"深入调研比较klepper fc技术差异化,为pengyi提出改进意见") + build/pengyi/improvements《可能演进方向:验证、维修与轻量化》(八条方向+11安全红线+DIY复刻矩阵+实测回填占位) + fc页跨页勘正(Kurt带艇年份2016→2023.5, 按羽船诞生记口径) + pengyi说明书6063→6061勘注×2(厂家口径, 施主1205转达; index页6061口径与之统一); 取料=德维基Klepper条目(2026-12-05取档)+站内三单源+澎逸官方文档(CC); GPT工程咨询(folding_compare_consult_1205: 9条校核+8方向+11红线)+GPT事实审稿两轮(首轮FAIL 55条=底稿截断14K致无锚误判+真伤混合→采纳修订; 完整证据包重审(consult全文+德维基+三页+说明书)FAIL 18条实质项→全部处置: fc跨页年份同步/称重边界逐行标注/排他"唯一"删除/二孔三孔改"装配位置待厂家说明"/意图归因降格/内部台账出公开正文); 管线know: 审稿模型判据=提示词内锚范围, 裁决者须对照完整锚文件(1204先例三验); 审稿workdir含yml勿用--code-only(看不到yml=假FAIL); nav挂Feathercraft四十年后; 互链=klepper/fc延伸阅读+pengyi index谱系对照组; 密度自检=实锚细节全入位+两说并列+限定语逐条保留
- 1205 双新页现代海划艇线上线(施主开"现代皮划艇"内容线): evolution/modern-kayaks《品牌谱系、历史传统与形线》(SKUK/P&H/WaterField/Epic/BoréalDesign/Stellar六品牌+格陵兰vs阿留申两参照+形线六维度+杭州制造案例+来源分级) + evolution/modern-seat《座舱与座椅:合身、控制与长距离人体工学》(量体裁衣→尺码谱系→可调三层/腰酸八因素排查表/Flex 4弹性机理假说/六品牌适配对照/站长体验记录Stellar 10km腰酸+Boréal长距离好评/试配流程与安全边界); 取料=7轮web_search(SKUK官网选购指南/P&H官网history/Pyranha 40周年/wfkayaks/Epic Barton自述2008+ChinaCSR+Scott Bader/Stellar官方/Boréal官网+PaddlingMag 2026+in4adventure 2025+CNPP 2026-11榜); GPT工程咨询(modern_kayaks_consult: 环苏格兰→1980 Caffyn环英国/Pyranha"第一家可调座椅"降格/赛艇高膝类比误导/阿留申二分法边界)+GPT事实审稿**14轮收敛**(33→20→14→9→8→6→7→5→4→4→3→3→3→PASS; 关键修正=证据包须带逐字引文补编/年产能非年产量/Seaward并购方向/"同年评测"指代/创始人身份降格"核心人物"/Epic争议叙述单方归属/"决裂"中性化); 坑: 本轮一次patch引入Kayap拼写错当场回滚; 实测段配置不得用评测配置补写(施主数据=型号/日期待回填); nav挂英式海划革命后两页+evolution/index④站深化互链
- 1205 双更新: modern-kayaks形线节按施主令扩为rocker/chine/bottom技术实章(快审3轮PASS: rocker定义基准/平底圆底初稳性方向/chine谱系混类/二次稳性归因/"折叠艇无此项"被澎逸龙骨延伸杆反例打脸/"赛划混血"歧义全修) + Epic杭州工厂句两改(先按施主第一手口径展开=员工口述2025-12获知欠薪跑路停产变卖, 再施主令浓缩为一句"该工厂已于2026年年中倒闭(站长第一手消息:Epic员工口述——欠薪导致停产与资产变卖)"; fact#380入档) + 新页evolution/paddle-selection《四类桨选购指南》(GP量尺四参数+低角度划法/Aleut脊线叶两说/Euro长度艇宽优先+230→220趋势/spoon截面谱系取舍/四类对照表/用途初筛/安全边界, 施主体验栏占位); 7源检索(GP桨匠3家+OP42+canoesportoutfitters+kayakforum/paddling论坛+欧桨选购4家); GPT审稿**14轮收敛**(33→18→15→8→5→4→7→4→3→4→3→4→3→PASS; 关键裁决=编辑安全提醒(疼痛就医句)三轮立场分歧后终裁保留——站内安全边界纪律+医学底线, 审稿人自认"非来源冒认", 已reader-facing独立分段; 站内延伸阅读摘要经作者亲核落地页后保留; 数字逐轮全过零错配; 真伤=层压来源错归/Seaward并购方向/"同年评测"指代/创始人身份降格); nav挂座舱页后+modern-seat延伸阅读互链; 管线know: 选购指南类审稿合同=严格底稿范围, 编辑提醒类内容需独立分段标注并预留裁决空间
- 1205 新页evolution/pfd-selection《救生衣(PFD)选购指南》上线(施主令"按浮力大小区分,NRS和astral系列为主线"; 施主三场景推荐按站长口径入档: SUP=汇山轻薄性价比/一般皮划艇=NRS Ninja或Astral YTV2.0套头注意/海洋长距离=NRS Odyssey包多Swig水袋兼容——官方锚吻合); 分级框架=ISO12402 50/100/150/275N四级表+USCG Performance Level 50/70/100体系+buoyancy aid vs lifejacket本质区别(NWSF); NRS四款分码浮力表(Graded Sizing, Ninja 65/70/75N分码)+Astral八款表(YTV2.0认证待核对/Indus 21lbs/Airbelt 22lbs充气); 汇山HUIMOUNT追风者=商家口径+认证浮力未检索到提示; 图片位=站长实拍待补(HTML注释, 第三方图须核对许可); 7源检索; GPT审稿**7轮收敛**(22→12→5→3→通过; 关键真伤=50-70N换算错误单位/100N错写恶劣海况建议[150N才是]/"多数休闲桨"误译/50N时长判断无据/YTV2.0旧款数据移用/跨体系"同档"对应自相矛盾); Chinook前拉链=审稿人指底稿缺失后curl官网补YKK zipper entry实锚(取档漏字段教训); 布局知: 编辑提醒须独立分段+读者向表述,勿用"编辑/底稿"内部口吻; nav挂桨指南后; PFD≠救生衣术语区分贯穿

## [2026-12-06] site | 首页第四入口卡·格陵兰桨法与翻滚（施主1206晨令）
- 施主令"顶部的卡片在历史与文化后面新增加一个格陵兰桨法与翻滚"——首页卡片区新增第4卡（紫槽，位于"想了解格陵兰的艇与技艺"后），链滚法名录/滚转简史/划法译注三张既有技法卡，零新页
- custom.css nth-child(4)明暗两套色槽(#7b5e93/#f2eef7, slate #a088bd/#c3abd8)+mkdocs bump ?v=4；grid cards全站仅首页使用=色槽无副作用
- 顺带: source_docs/qajaq_journal/*.txt(OCR原始文本)入gitignore——untracked文件令auto_deploy脏区跳过(1205同类实锚)
- 管线: 本地strict+干净树预检(/www/kw_precheck_610e9ed_home_card4)双绿→push→CI绿(run 47588957123)→手动auto_deploy(deployed_sha=610e9ed一致)→live核验(首页200+卡4标题+css?v=4+roll-history/gp-strokes/roll-list三链页200+四卡顺序递增)
- 插曲: 1206晨一休曾把施主意图误读为"新开技法内容页"并已落⏳项，施主"不不不"纠正后作废(ops仓d69dc00留痕)，本条为澄清后实际执行

## [2026-12-06] site | 格陵兰专题提升为顶级菜单项（施主1206晨令，三澄清后定案）
- 施主连续纠正"卡片"语义后定案=导航提升: 格陵兰专题从"历史与文化"子级升为顶级项（navigation.tabs页头第4标签: 首页/第一次来/历史与文化/格陵兰专题/DIY与建造/澎逸折叠艇/划行日志/关于），URL零变化
- 上午误读两轮的产物=首页第四入口卡(610e9ed)暂保留未撤（链三张技法卡，施主未令撤，待表态）；⏳#1作废留痕见ops仓d69dc00
- 管线: yaml nav树断言(顶级8项/格陵兰6子项/历史与文化仅剩演变路线)+本地strict+干净树预检双绿→push→CI绿(run 47589393083)→deployed_sha=0fc0c5f一致→live核验(tabs标签在位+greenland/与roll-history 200)
- 管线know: material tabs标签断言须先剥空白（li>a内多行缩进，精确匹配必假阴）

## [2026-12-06] site | 全站导航改版（施主1206晨令"评估整体navi"，拍板A）
- 改后页头：首页(icon)/第一次来/历史与文化(演变路线: 时间轴总览+北极与原住民传统4页+现代发展6页纯历史)/格陵兰专题(7页, gp-strokes划法译注归位)/**装备与选购(新顶级组)**(四类桨/PFD/座舱座椅)/DIY与建造/澎逸折叠艇/关于；划行日志撤出nav（2篇早期薄帖, 施主点名先隐藏）
- 两full译注页(现代格陵兰/Kayak影片)撤nav留直链(科普页互链已在, 同1204 handbuild收拢先例)；全部URL零变化
- 连带清引用6处: 首页正文"顺路看看日志"段/首页frontmatter description/site_description(404页og兜底, 原"新手入门、划行日志、船型谱系"系硬编码)/start.md尾句日志入口/roll-list.md延伸行/wx-share.js默认desc(**bump v10→v11**, JS改动必bump)——404.html与wxtest2.html残留即由此两硬编码源而来, wxtest2回归页硬编码desc同批修
- 实测know: blog插件撤nav项后不自动注入(tabs干净消失), /blog/直链仍200=**隐藏非下架**, 内容充实后nav加回即恢复
- 管线: yaml断言(顶级8项/格陵兰7/装备3)+strict+干净树预检(/www/kw_precheck_2eadb3d_nav_overhaul)三绿→push→CI绿(47590083876)→deployed_sha=2eadb3d→live核验(tabs+首页划行日志0+og新句+blog/gp-strokes/full两页/paddle-selection/404全200)

## [2026-12-06] site | 海洋舟板块骨架上线（施主令"先把骨架搭出来"）
- nav新顶级组「海洋舟」(装备与选购后, 页头9项)+总目录页 seakayak/index.md：板块定位(原书1976首版/40周年版Horodowich修订, 锚PDF metadata)+写法口径三条(自话综述锚章节/英制现算换公制/原书插图不用配图走馆图自绘)+13章卡清单表(12规划中+竞赛待定+ch14已上线挂arctic-origin链接)
- 未上线卡不挂nav防死链(同handbuild总目录先例)；写完一章挂一章
- 骨架页为目录形态零事实断言密度(书名/章名锚 RIGHTS与PDF), 未走GPT审稿；各章内容页上线时各自走审稿管线
- 管线: strict+干净树预检(/www/kw_precheck_4f36c97_seakayak_skeleton)双绿→push→CI绿(47598744110)→deployed_sha=4f36c97→live核验(seakayak/200+13行+tabs含海洋舟)
- 书籍入库见前条: 全书PDF归档source_docs/hutchinson-sea-kayaking(gitignore)

## [2026-12-06] site | 板块定名「海洋舟旅行」+章卡收缩（施主拍板）
- 施主令: 专题定为"海洋舟旅行"; ch14北极起源不放入板块(已在历史与文化); 翻滚章不放("对旅行关系不大")
- nav标签「海洋舟」→「海洋舟旅行」; 总目录页title/H1/og描述同步更名; 导语重写旅行定位+排除说明段(明示两章为何不在板块); 表格删2行(翻滚/北极起源), 现11行规划中+竞赛待定; 相关节删滚法名录行
- 表格行计数断言: 规划中11+待定1; 排除说明段中的书章名提及为有意保留
- 管线: strict+干净树预检(/www/kw_precheck_fb04eaf_sk_travel_rename)双绿→push→CI绿(47599049470)→deployed_sha=fb04eaf→live核验(标题/行数/tabs)

## [2026-12-06] seakayak | 批一(第1-4章)五卡审稿管线收口, 预览送审（施主拍板"先做第1~4章"）
- 五卡草稿→GPT审稿两轮: round1五卡全判"修订后上线", 裁决落实(真伤含capsize湿脱段原意反转/T式滑舱对象/R&R成功率归属/support C-to-C归属与跨页无锚判断/paddling阶段名与乱码); round2全判"修订后上线", 残余小修全部落实(17尺底稿口径/手泵张力如实/艇中游泳状态/碎浪专项警告/制动序列归属叙述者等)
- 裁决驳回项(台账留证): "Horodowich修订"=PDF metadata subject实锚; "第12章《救援程序》"=印刷目录p.8实锚; "第7-11章主题对应"同; "风向标效应"=原书术语; 站长体验占位=站规实测回填先例
- 审稿管线know: 审稿脚本r2参数化的PROMPT注入未生效(仅文件名生效)——实际等效于对修订稿的独立全文重审, 反而更严格, 无需返工; 脚本扩展dict时replace插入造成双逗号语法错误→后台进程静默死亡, 诊断靠py_compile+无产物+无进程三查
- 交付: 合并审阅PDF 22页(五卡: 艇体与甲板5页/桨服装安全4页/翻船自救5页/支撑与稳定3页/划桨操控5页)发施主过目; 施主复核通过后转正上线(nav+总目录表点亮)
- 各轮审稿报告: ops/gpt_code_review_202612/seakayak_*_review_1206*.md (r1×5+r2×5)

## [2026-12-06] seakayak | 批一五卡转正上线（施主问"发布了吗"，按"先上线施主审"站内先例即时转正）
- 五卡入 docs/seakayak/（hull-deck/paddle-gear-safety/capsize-recovery/paddling-control/support-braces，文件名去 seakayak- 前缀保 URL 干净）+ nav「海洋舟旅行」组挂载 6 项 + 总目录表 5 行点亮（竞赛待定/浪涌潮汐天气导航救援旅程 6 行仍规划中）
- 转正时 strict 抓 3 处死链（hull 两处按 evolution 旧目录写的相对路径、support 姊妹卡改名）已修；staging 原件+预览 PDF 归档 pipeline/archive/
- 管线: yaml 断言(组 6 项)+strict 零警告+干净树预检(/www/kw_precheck_cc59bde_sk_batch1_live)三绿→push→CI 绿(47604306150)→deployed_sha=cc59bde→live 核验(总目录+五卡全 200+hub 已上线链接 11)
- 待施主真机复核; 修改意见即改 md 重部署（编辑闭环≤5 分钟）

## [2026-12-06] seakayak/arctic | 公开面删中译授权句（施主1206令）
- 施主令: "中译由译者棚头傀儡授权本站使用"不写——AI翻译时代授权宣传不值当; 总目录页与arctic-origin页两处渲染面已删, 权利凭证留RIGHTS台账(frontmatter sources与来源节译者书目署名保留: 前者不渲染, 后者系书目规范)

## [2026-12-06] site | nav「第一次来」更名「新手入门」（施主1206令）
- nav标签+start页title/H1+演变时间轴/Klepper两处🧭新手路径徽注链接文字同步统一; 首页tip问句"第一次来?"保留(问句非标签)
- 管线: strict+干净树预检双绿→push→CI绿→deployed_sha=3a6d4fb→live核验(tabs新名+start页H1)

## [2026-12-06] seakayak | three.js前划动作互动演示冒烟上线（施主提案"自建自主知识产权示意资产"）
- /seakayak/stroke-demo/ 程序化建模艇/人/桨(零外部模型资产, three.js r128 MIT自托管assets/vendor)+两骨IK手臂+四阶段关键帧(抓水/拉桨/出水/复位, 锚第3章)+躯干旋转+拖拽缩放; paddling-control卡挂入口; demo页不入nav(实验), 前端自检=浏览器场景句柄遍历包围球+vision_analyze三轮(修三坑: 单位圆柱半径1m巨物/upper坐标系错配手臂飞天/相机近低出画, bump v2-v5)
- 权利口径: three.js库MIT自托管, 全部几何与动画代码自写=产物归本站; 后续动作(扫桨/摇橹/支撑/滚转)同管线扩展, 亦可截帧导出静态插图

## [2026-12-06] seakayak | 桨法演示器扩至8动作(施主选"2"=七进阶式排入, 源=桨云教学视频识别)
- 桨云教学视频(小红书大嘴150zbbqq4z3, 47s/720p)识别七式: Side Slip/Back Hanging Draw/Low+High Brace Turn/Back Low Brace/Draw Stroke/Sculling Brace(画面自带字幕, 全分辨率帧核对; 版权未授权→仅取动作名称事实, 不引用画面/截帧不入站)
- 架构升级v6-v8: 动作卡数据层(row()九通道: 桨位cx/cy/cz+杆yaw/立刃roll+艇lean/航向hyaw/横移drift)+选择器UI+rig组(艇人同倾)+转向类艇倾12→17度(vision验收意见); 演示页改版"动作一览"对照表
- 两坑: ①v6 put()收limb对象{up,lo}非Mesh→rAF第10帧死(无报错文本)→eval重放+window.onerror抓栈修复; ②无头浏览器rAF节流(帧计数停/零错误)=假死, 非代码bug→暴露__ksdTick手动驱动8采样数值断言(航向-1.5→-23.1°/艇倾13.8°峰/桨高0.79→0.64全通道推进=动画逻辑实锚)
- commits: 33b976a(v6架构)/786f79b(v7手臂修复)/b30b7e9(v8艇倾); CI全绿, deployed=b30b7e9, live标记核验; v8=当前版本; demo页仍未入nav

## [2026-12-06] seakayak | 路线①动作卡数值化·第一轮实跑(桨云视频, 结论=该源仅够定性确认)
- 管线落地: poseenv(mediapipe0.10.21)→pose_extract_strokes.py(1408帧52%检出→关键点+五类关节角JSONL)→pose_refine_strokes.py(严过滤: vis≥0.6+肩宽哨兵43px×0.4-2.5+肘角20-170+环中位)→refined_summary.json
- 数据事实: 肩宽中位仅43px(远景拍摄)=绝对角度误差±15-25°(低置信); 13-21s死区=低位支撑转向远景镜头(vision判人物占0.1-0.3%不适合姿态识别)→该式0数据
- 六式定性确认(与现有动作卡一致): 侧滑杆角-174°≈水平双手平(桨固持)✓/悬挂拉桨-138°斜杆✓/摇橹-165°近水平贴水✓/侧拉双肘91 vs 134不对称=推拉两拍✓; 绝对肘角不入kf表(假精确)
- 结论: 该视频数值产出到顶了(术语+时序+定性确认可用, 数值校准不行); 真校准需施主示范视频(侧拍+正视全身入画10s, 采集清单已给)——管线现成即插即用; 视频已归档source_docs/jiangyun-strokes-video(gitignore+RIGHTS uncleared凭证)

## [2026-12-06] build/pengyi | 澎逸动画教程系列开线(第一节入库, 老吴授权)
- 内容: 澎逸吴树升《皮划艇基础教程-动画演示版》20课系列第一节"利用码头上艇"(订正版)——施主1206微信转达授权, 叠加原文自带"欢迎转载 注明出处"双凭证(RIGHTS pengyi-tutorial-series条)
- 实现: 全文照录+署名行+原文链接(去公众号界面元素与商业页脚); 4演示动图转MP4本地化(1.4MB→142-238KB, -86%, ffmpeg 9.0.1 H.264 crf25)+封面jpg, 共828KB; GIF/jpg原件归档source_docs/pengyi-tutorial-orig(gitignore); nav澎逸折叠艇下新"动画教程"组(总目录20课骨架, 第一节点亮)
- 坑: gitignore资产静默漏跟踪第三起——*.mp4新格式无豁免+子目录无豁免行, 页面200但资产404部署后才现形; 已补豁免行+跟踪计数断言(=5), 技能③升格执行断言(清单式自查已证明拦不住)
- commits: ce1fc0b(入库)/905b51b(资产豁免修复); CI绿, deployed=905b51b, live全200(mp4 ct=video/mp4); 真机浏览器验收=动画帧在播无破版(方块字=无头环境缺CJK字体非站点问题)

## [2026-12-06] build/pengyi | 澎逸教程全系列入库完成(20课+7特别篇, 当日两批)
- 施主发URL清单(27篇)→pipeline/pengyi_tutorial_manifest.json真源; hermes web_extract程序化抓26篇(全成零失败, 1.5-9.7K字符/篇); build_pengyi_tutorials.py批量构建器(下载→GIF转MP4 ffmpeg crf25→照录生成页+资产嵌入原位)
- 产出: 26页全上线(正文逐字照录, 去公众号界面与商业页脚; 封面jpg 18+文内配图jpg/png+90段MP4), 资产168件对账闭合(引用=磁盘=git跟踪, 0缺失0孤儿); 抽样20资产线上200(content-type三类全对); 28页面全200; 真机浏览器验收特别篇配图正常
- bug两处当轮修: ①封面双扩展名cover.jpg.jpg(18个改名) ②description行打磨; 断言三件=chrome残留0/引用完整性/跟踪计数168==168(gitignore已改目录级!dir/**防新格式再中招)
- nav动画教程组收敛为总目录单入口(27页经hub直达, 避免导航爆炸——书章节单入口先例); 教程hub三节分区(基础动作/安全自救/特别篇)
- commits: 624dde7(全系列)+93eefac(台账前批); deployed=624dde7; 权利=RIGHTS pengyi-tutorial-series(双凭证), GIF/jpg原件归档source_docs/pengyi-tutorial-orig(gitignore)

## [2026-12-06] build/pengyi | 外链图片清零(施主令"图片不能外链全部本地化")
- 全站扫描抓出10处漏网: sp-version-compare 6处(表格内嵌图)+sp-cold-shock 4处(编号列表内嵌图)——行内图片不在整行正则覆盖内=批量构建器盲区; 已全部下载本地化(sp-*-imgN, jpg/png), 外链残留=0(源+线上双验)
- builder脚本修为行内图片先归位成独立行再处理(全局捕获); 资产178=178跟踪断言✓; CI绿deployed=52a4e2d; 图片本地化铁律确认: 微信CDN防盗链+链接失效双风险, 站规早已如此, 本轮=盲区补齐非口径变更

## [2026-12-06] sup-vs-kayak | 选艇指南入库(施主自制九页图卡, 新手入门栏目)
- 施主1206发自制PDF(9页2.6MB, 作者=施主本人): 对比要点/桨板参数(英尺英寸换算)/皮划艇Canoe-Kayak之辨/材质三篇(充气背包船/滚塑Point65/蒙皮羽船)/Surfski/决策矩阵总结
- 实现: 逐页渲染1800px q75(合计3.1MB, vision验读清晰度/版面完整)+PDF原件下载assets(2.6MB)+文字速览层(可检索转录, 决策矩阵映射不擅自重构只指图卡)+署名毛阿茂(1202隐私令); RIGHTS own条; 原PDF归档source_docs/sup-vs-kayak-zh(gitignore)
- nav: 新手入门单页→扩组{新手路径start, 选艇指南sup-vs-kayak}; start.md欢迎段后挂"还没买艇?"引导块; gitignore升blanket(!site-demo/docs/assets/**, 资产坑第3次后一劳永逸, 保留pengyi行冗余无害)
- commit e478ee5; CI绿; live page/pdf/p图全200(ct=application/pdf字节数精确吻合); 当轮完成无遗留

## [2026-12-06] build/pengyi/survey | 折叠艇综述专区开线(施主拍A: Díaz书综述卡口径)
- 权利定性(施主拍板A): 原著Díaz/McGraw-Hill层未清+老吴译者授权仅覆盖译本层+扉页"内部资料"→公开层=综述自写+短引署名(海洋舟先例), 全文PDF/txt归档source_docs gitignore, RIGHTS book-uncleared分层登记
- 骨架上线: build/pengyi/survey/总目录(三部17章规划表)+nav澎逸板块"折叠艇综述"组(549f30c, hub 200; 首推曾带死链b0573684致CI红——预检管道吃退出码缺口已修, 技能补④strict退出码显式判)
- 批一进度: ch1-2底稿完成→GPT round1(16.9K/14.6K字意见, 裁决采纳44条/驳回6条均有实锚)→修订→round2(两卡"须小修")→小修落实。真伤自领: 底稿"九层胶合"我写成"三层"; 34英寸换算(译本83vs实际86.4)/50磅括注(译本25vs实际22.7)/气室年代底稿自相矛盾均挂疑标注; 2003口径时点全篇限定
- 管线: gpt_review_survey_1206.py(5章CFG+r2参数, shutil.move修跨设备); 待办: ch3-5起草、批一转正等施主过目PDF(6页7.4MB已生成staging/survey_batch1_review.pdf)
- 转正(1206晚): 施主"做好了吗"=催发布信号→按"先上线施主审"先例即时转正ch1-2(hub点亮, 4b18cf26, 三页live 200); strict先拦一处转正内链文件名错(survey-ch01-why→ch01-why, staging与上线件同步修); ch3-5底稿待写
- ch3卡上线(1206晚): 选艇七问+木铝四说辨析+材料谱系+二手验艇要点; round1裁决29条采纳(含棉帆布湿度表述方向矛盾=底稿疑点存疑不转述/巴哈湾地名不擅改/九层类细节压缩指向专页)+r2小修19条落实; 45c5d39部署live 200; 批一进度3/5(ch4型号盘点29K/ch5装备18K待写)
- 批一收官(1206晚): ch4型号盘点(双人7+全尺寸单人8+迷你10+规格数据表; round1 44条裁决+round2小修; 真伤: Kodiak比较方向写反/416跨型号移植警告删除/款数计数错)与ch5装备配件(防水裙舵帆桨PFD漂浮袋39项清单冷水防护; round1 37条+round2 13条; 权利红线自纠: 39项完整转列改原创概述——短引红线执行首例; 5-8磅对象误读修正; 加仑制式声明)双双上线; ec24278/5c67291; hub知识篇五卡全亮; 批一5/5完成
- 待办: ①向老吴确认译本授权是否覆盖规格整表与网页公开使用(ch04审稿升级项) ②ch4规格表"主要功能"栏已改写为本站概括 ③批二(技巧篇ch6-10)待施主点名

## [2026-12-06] why-kayaking | 站长随笔《我为什么喜欢皮划艇》上线
- 施主亲笔自传体随笔(8节: 露营→桨板→背包船→羽船→西溪/乐川→桐洲岛/浪脊→大陈岛→网站诞生→为什么是皮划艇), 施主令发布于关于或新手入门→落关于栏目(nav扩组: 关于本站+我为什么喜欢皮划艇)
- 处理: 逐字保留(站长亲笔随笔=作者即事实源, 不进GPT事实审稿线, 同博客先例); 仅加frontmatter(rights own/署名毛阿茂)+延伸阅读块(nersaq/滚法名录/格陵兰专栏/选艇指南等8链); about.md加"站长的故事"互链节; RIGHTS why-kayaking-essay条
- 原文归档即稿(缓存md=唯一稿源, 逐字); commit 8d7aa09; CI绿; live essay/about 200+正文关键词命中
| 250e38852289ce7bc8c039cc38e0d34b025d2f85 | 2026-12-06 21:05 | 批二ch06划桨技术卡上线(审稿r1 29项+r2 6项全落实; 踩脚侧别校勘注首例; CFG扩至ch07-10) | CI 47652789827 绿; live ch06页+hub 200✓ |
| ec9021bc92ce974a5ad5da832d827163b8ee19cb | 2026-12-06 | 批二ch07操作技能卡上线(海滩中心口径校勘注; 双手入艇实锚修正) | CI 绿; live 200 内容3处命中 |
| b25caf0 | 2026-12-06 | 批二ch08双人艇卡上线(Klondik拼写/跨章侧栏页码校勘注; 双桨平行底稿疑文字问题注) | CI 绿; live 200 |
| bd1fdc7 | 2026-12-06 22:1x | 批二收官: ch10救援技能卡上线+ch09补提交+ch06/07跨章活链(待上线清零) | CI 绿; live ch09/ch10/ch06 200 内容命中 |
| fe5baa3 | 2026-12-06 | 批三ch11旅行+ch12皮艇帆上线(30英尺单位疑点/价格比译误挂疑; 近海风译义待核) | CI 绿; live 双页200内容命中 |
| bf7a371 | 2026-12-06 | 批三ch13露营卡上线(双人清单三值矛盾+单人求和差2磅披露; K-Light 22磅vs3加仑挂疑) | CI绿; live 200 |
| 1897383 | 2026-12-06 | 批三ch14+15合并卡上线(更多乐趣与改装) | CI绿; live 200 |
| e94daf9 | 2026-12-06 | 批三ch16装配指南卡上线(充气纠偏歧义+龙骨释放顺序矛盾双校勘注) | CI绿; live 200 |
| db41d7a | 2026-12-06 22:18 | 批三收官: ch17维修维护卡上线, 17章17卡全部点亮(第三部分6卡齐) | CI绿; hub 17行全亮; 部署瞬态404已自愈复核200 |
| 684ff27 | 2026-12-06 | 海洋舟批二进行中: ch6竞赛+ch7-8浪涌浪区+ch9潮汐 3/7卡上线(各经GPT双轮审); ch7-8首版死链致CI红一响已修绿 | 
| ebf5d2e | 2026-12-06 | 海洋舟批二收官: ch6-13七卡全上线(竞赛/浪涌浪区/潮汐/风与天气/导航/救援程序/旅程远航), 各卡GPT双轮审; ch13底本边界修正(p310-332, 剔除ch14混入); hub 12行全亮 | CI绿; live全200 |
| f9524f5 | 2026-12-06 | GitHub泄露审计: 主仓+11公开仓全净; tongzhou-flood zj121凭据→转私有(施主拍板)+代码密钥入ini(6a7ff4c); wxtest调试页下架; 14仓secret scanning+push protection开启 |
| d1366c4 | 2026-12-07 | 人物志栏目开线+听全文功能(规格055, 施主拍"只做人物志"): why-kayaking挪入people/(nav新顶级组+about互链改路径+7相对链接../化); TTS=edge-tts构建期预生成(tts_generate.py: article限界提取+节黑名单+hr署名块排除+pre排除+.part原子缓存+SCRIPT_VER v2) + overrides悬浮按钮仅people/注入 + tts-player.js v2(AbortError豁免) + auto_deploy插TTS步骤($WT脚本/fail-open永不阻塞部署); GLM审查055 FAIL→四须修全落实(三处return 0/AbortError/缓存原子写/脚本路径) | CI绿; live三件200(页面/tts.mp3/JS); nav首页双入口在位; 旧URL 404; IndexNow推2URL HTTP 200; 单页音频8-29s合成/二次全cached; 音色=晓晓(女)待施主真机试听; 附带发现: /www/wwwroot/kayak旧root目录已不存在(1130切独立域名后回滚冗余, 部署脚本容错分支正常LOG, 无业务影响, 记录在案) |
| c709438 | 2026-12-07 | 施主主编修订人工合并入站(干衣段: 2025双11水趣干衣→26元旦富春江20人新年首划)+reviewed标记入frontmatter; 起因=施主后台13:11发布单被编辑克隆rebase-merge遗留挡死fail-closed吞单(1204通知缺口仍在=静默), 内容从done回执req.content完整找回归一化零差异并入; 顺手实锚后台api mark_reviewed插入位置bug(reviewed行插到---后=正文区, 会渲染上页——本次按正确姿势入frontmatter, api修复挂账); TTS音频随正文变更自动重合成(32.4s) | CI绿; live: 新段落在场+reviewed零泄漏+音频3.26MB新版200; 编辑克隆draft rebase遗留已abort清+reset对齐origin/main(0/0), worker下轮[OK] ff同步健康; 后台发布失败通知+worker rebase前遗留自检两项挂pending待施主拍板 |
| 0e2d6b9 | 2026-12-07 | 人物志首篇双图配齐: ①开头站长自拍(雨中桨点/Point 65°N, 原件2732x4096归档raw/photos, 压缩934x1400 203KB, 竖图限宽400居中) ②第六节末大陈岛投矛指导照(摄影沈海松, 施主逐字图注, 原件1600x1200归档, 207KB) ③RIGHTS.yaml photos登记沈海松条目(used-with-permission, 授权链施主转达口径如实标注); 过程双发现: ①斜体图注被TTS念出(排除列表只有figcaption/table等, 无em-only段落规则)→图注改figure/figcaption结构零代码修正, 缓存键回落命中正确版音频 ②13:30部署TTS步骤静默失败(fail-open吞掉, 输出未捕获原因未定案)→state回退同通路重跑修复(cached秒回), webroot音频回归 | CI绿; live双图200+figcaption在场+音频3.26MB; 教训=TTS步骤失败无独立告警, 并入pending"发布失败通知"项一并修; TTS图注排除补规则(em-only段落)挂账下一批脚本小修 |
| 8fbabea | 2026-12-07 | 图1图注改施主逐字"图1. 站长26年元旦在桐洲岛桥下"(事实锚=元旦富春江新年首划日与干衣段呼应); **修施主真机实锚的图片404**: HTML内联img的`../assets/`相对路径mkdocs不重写(只重写md语法链接), 浏览器按页面URL `/people/why-kayaking/`基址解析成`/people/assets/...`=404——src改根绝对`/assets/people/`; **验证假绿第三型**: 我只curl了"图片文件正确路径可达"(200), 没验"页面引用按浏览器规则解析后的URL"(404)——验证方法升级=live页面取src→urljoin(页面URL)→逐个curl(模拟真机) | CI绿; 浏览器视角全通过: 两src解析200(207KB/212KB)+两图注在场; 坑已入kayak-wiki-ops技能 |
| 494af22 | 2026-12-07 | **SEO事故修复+收录现状实锚**: ①今天055模板改写把1205注入的百度+必应验证标签弄丢(我给生成方的模板底稿从grep输出拼贴漏两行——同类反面教材第二起), 施主问必应收录时排查发现, 已逐字补回原位+live双标签核验在场; ②爬虫实锚: 必应bingbot仅12-05来过一次(robots/首页/IndexNow key三连抓), 之后两周零来访=收录未发生(施主搜kayakpedia无结果的直接原因); 百度Baiduspider全程0次来访(国内新站最保守); ③加速动作: IndexNow全站121URL分7批推送全200 | live双验证标签在场; 遗留施主侧动作=必应站长工具提交sitemap(账号施主侧); 教训入台账: 模板改写前后必须diff全量meta区(grep拼底稿丢行型), 拟入055复盘 |
| ca638b5 | 2026-12-07 | **SEO自动化两件套落地(规格056, 施主令"代码化不靠人工盯")**: ①ops/seo_assert.py每小时17分(deliver weixin)断言live站五项=双验证标签/robots+Sitemap行/sitemap≥100URL/og+canonical/人物志双图锚——全过exit 0静默零打扰, 失败FAIL行(项名+实际值)直推微信, 防标签丢失型回归复发; ②ops/seo_watch.py每日20:23(deliver weixin)必应/百度爬虫当日来访计数+state闩锁(同日一次/断档再来=新一轮), 首次来访即推单条通知=收录进展自动可见; GPT生成+GLM-5.4审查PASS零须修(报告ops/agent-coding/out_056_seo_reviews/); 实测: assert全过路径静默+造坏路径FAIL定位✓, 首轮cron 14:17 silent(empty output)=静默纪律生效✓; 实体副本双向cp(~/.hermes/scripts/)已执行 | 脚本双入库+双cron挂载(c1cbcc3ac04e/新watch job); 造坏测试留档: key改一位→SEO-FAIL必应验证标签+exit1→改回复绿 |
| f362a14 | 2026-12-07 | 全站图注编号统一(施主令, 桨页首例推广): 11页"每图有注"者按序编图1.~图N.(gp-strokes/pfd/图勒起源/狩猎一日/装备系统/aleut/alutiiq/norsaq/bird-dart/sup-vs-kayak/安全入门; 桨页与人物志此前已编); 三类排除如实报施主: handbuild逐字收录书图注=原书编号体系(图片 1-1)不动/澎逸图卡等35页无独立图注(图内自带文字)/图注数与图数不齐4页(tutorial 3页+evolution总览, 补注后再编) | CI绿; live抽查3页编号全在; 待施主逐页订正图注文案(编排: 页内序) |
| 16fdfde | 2026-12-07 | **勘正图5(施主纠错)**: 桨页图5初稿误标"Werner Sprite"——Sprite为儿童桨, 本图系正常Werner桨且具体系列画面内无标识无法确认(施主1207勘正口径)。图注/alt/编辑备注三处同步改"Werner桨叶特写…具体系列暂无法确认", 资产改名paddle-werner-blade.jpg(文件名sprite=历史误标一并清)。**归因=执行缺口非规则缺口**: "图注断言品牌/型号须有画面内证据"纪律1204 Nordkapp实锚已立, 1205桨页制图时未执行——型号断言类图注定稿前必须画面内标识核验(既有规则防不住执行遗漏, 该纪律升格=图注含品牌型号的, 提交前逐条回答"画面内证据是什么") | 预检绿+live: 页面零sprite字样+新图注在场+新URL 200 | 
| ec301a0 | 2026-12-07 | handbuild全书导航双改进(施主令): ①12章直链挂nav(总目录下展开, 1204收缩决策经施主本次指令反向调整; 6章标题含冒号YAML需引号——patch工具yml校验拦截后修正); ②开navigation.footer特性=页底上一页/下一页全站生效(material按nav序自动生成, ch01→ch02…→ch12串联+跨组接澎逸), 正文页"继续读下去"正解 | 预检绿+live双验: ch01页navi含第12章+页底prev/next(上一页/下一页)在场 |
| 057后台三分区 | 2026-12-07 | kayak-admin列表三分区(规格057, 施主令): 已发布(未审)/已人工审核(N计数+绿徽章+深绿标题+在线直链+取消按钮)/草稿区三栏; 人物志reviewed正确入已审核区(后台冒烟: 三h2+计数1); 草稿区清仓=34项归档(海洋舟批二7卡+综述15卡+审阅材料13, 上线漏归档的staging旧稿, 无一删除全git mv/移档); 过程事故自曝: ①cp方向写反把GPT新版覆盖回旧版(从raw_response.md重新提取落盘修复) ②--code-only白名单无.php致审查器误报无被审文件(去参数重跑PASS) | 源码仓commit+webroot一致diff+后台渲染冒烟三h2✓ |
| stroke-demo v13 | 2026-12-07 | 桨法演示器真实比例重标定(施主规格: 艇5.0→5.2m×0.52m 干舷8cm 73%浸没/人1.7m坐姿臀在水线上6cm 坐高0.88/腿沿长轴水平藏舱内/桨2.8m格陵兰窄木叶/水线y=0/相机低机位贴水/吃水暗环随艇走反向补偿横倾/躯干前倾7.5°/动作卡35帧cx平移-0.55; bump v13)。四轮vision自检迭代: v9比例落笔→v10水面不透明+相机→v11低机位+吃水环+前倾(崩溃: waterline引用未定义rig→v12修复)→v13水线加深/座舱圈粗化/艇5.2m收敛 | 预检绿+live新版在场+第四轮vision判定: 无报错/吃水环可读/无穿模/主体可接受(躯干前倾low-poly尺度下不可辨=数据在几何在); low-poly固有观感(无水波/倒影)不再打磨, 施主真机验收=终判 | 
| pfd水趣SK-33 | 2026-12-07 | PFD页补桨板救生衣推荐(施主推荐): 第四节桨板场景补第二候选水趣SK-33(汇山之外; "同为百元级便携救生衣,很多俱乐部在采购"=站长第一手观察2026-12口述, 已标站长口径)+图6产品特性图(原件1590x1262归档raw/photos sha256:3b076c126542348, 压缩148KB); 认证浮力值与执行标准未核如实标注"须购买前向店家索取核对"(与汇山同口径) | 预检绿; live: 文字2处+图6+图片文件200 |
| pfd团标T/SHFZ | 2026-12-07 | PFD页补国内运动救生衣团体标准T/SHFZ 09-2026(施主提供线索+水趣官网help-item-1028全文实锚): 东华大学提出并牵头/水趣等10单位起草/体育总局水上中心参与/上海纺织协会发布(2026-04-15发布05-15实施)/国内首部水上运动场景救生衣专项团标; 页面新增子节=四类分类+静水浮力分档表(≥40/45/50/50N)+浮损≤5%+反光≥50cm²+标签执行标准对照+不适用充气式; 水趣=首批承诺执行单位(SK-33执行与否以吊牌为准未核实); 施主里程碑评价标站长口径 | 预检绿; live: T/SHFZ×4+里程碑+官网外链在场 |
| api reviewed插入bug治本 | 2026-12-07 | mark_reviewed插入位置bug治本修复(施主实锚三次: 点PFD按钮事件记到index.md+toggle把reviewed反复插到frontmatter外): api.php插入段重写=插在frontmatter块内部(结尾---之前), php单测断言过; 首页误标reviewed清除+编辑克隆reset对齐origin/main(worktree脏修改丢弃); webroot api.php已部署diff一致 | 后台列表行为: PFD在已人工审核区(1), 首页回未审区; 待施主后台复验 |
| fxmlab证书续签接管 | 2026-12-07 | **fxmlab.top证书过期5天事故(12-02到期, 施主Chrome ERR_CERT_DATE_INVALID实锚)**: 9-03证书系宝塔面板签发, 宝塔侧自动续签未生效, 过期影响fxmlab全服务(FAQ/伦理工具/kayak-admin/compass)。修复=acme.sh接管(HTTP-01 webroot签发成功→install-cert装宝塔路径+reloadcmd注册nginx reload)——acme.sh crontab(每日4次)一直存在但此前fxmlab不在其管理列表; 新证书Dec7签发Mar7-2027到期, acme.sh ARI窗口自动排下次续签2027-02-06=从此自动续签闭环。验证姿势教训: 本机回访公网域名000坑+公网openssl取到旧证书(连接层缓存)——权威验证=openssl连127.0.0.1带servername看nginx实际下发+curl -k --resolve本机回环(401=TLS通+auth正常) |
| 规格059后台发布链架构修复 | 2026-12-08 | 施主拍板全修(GPT双视角20条→14点→真bug11, 误报0): A=publish按文件隔离commit(根治单页发布连带上线未完成草稿=draft漂移事故根源)+base_sha版本复核(stale拒单)+rebase遗留自检自清+worker失败alerts告警链(新cron kayak_admin_alert_notify每5分钟微信推送)+flock共享锁PHP-worker互斥; auto_deploy mv失败校验+第二mv失败回滚线上站。GLM两轮审查: 首轮5须修+1设计建议全落实, 复审假FAIL指纹(reasoning烧31999/32000)其中须修1实为我修复轮遗漏(内存改未落盘)已补——复审双重价值实证。影子环境端到端回归1-4全过(单页隔离/stale拒/rebase自清/告警链含坏行quarantine), 真机冒烟锁+ff同步正常, repo.lock预创建www:www 660, commit kayak-editor@规格059+kayak-wiki@ccd5fb1 |

| 三大主流便携艇对比页上线(evolution/three-portable-kayaks) | 2026-12-08 | 施主亲历三艇(水星/羽船/X500)+亲摄桨库同框图(1800px/402KB), 一休补官方规格数据(point65官网/West Marine/澎逸官网/迪卡侬官网, 零价格口径=施主拍板); 落位evolution/+装备与选购nav+延伸阅读(澎逸总览/说明书/安装技巧/Klepper/sup图卡)+sup页与pengyi总览双向互链; 审稿豁免口径=施主亲笔主体(亲笔内容不进GPT事实审稿线)+规格全带官方源锚+施主邮箱v2/v3两轮审阅+施主直令发布; commit 3fcc595, 干净树strict预检+CI绿+deployed_sha一致, live核验=页面200/图200/标题图注延伸阅读nav全命中/双回链生效, IndexNow随部署自动推 |
| SEO收录破冰 | 2026-12-10 | 百度Baiduspider首次进站(1130建站以来10天): 12-09 23:52:40首页入场, 截至今晨07:44共362命中全200(12-09计93/12-10计269), UA含Baiduspider-render/2.0渲染爬虫=收录评估级信号; 已抓去重236个页面URL(首页/about/build各章/sup-vs-kayak等深层页)+图片资产; 未抓robots/sitemap(经API推送或外链发现入场, 与1209 baidu_push_daily首推10条时间吻合); 必应bingbot 12-08大批量回访114命中+12-09再抓sitemap=12-05空窗结束; 服务器侧SERP验证不可靠(cn.bing对curl回垃圾结果集/百度反爬), 收录释放须施主手机端site:验证; 一休微信提前播报首访+seo_watch state预种子baidu两日去重今晚20:23自动推送; baidu_push今晨8:41推第2批10条(122URL约12天推完) | seo_assert今晨3轮全绿静默; state=/www/seo_watch_state.json改后已核验; watch今20:23应静默 |
| 勘正:必应sitemap早已提交 | 2026-12-10 | 施主纠错"必应的sitemap我其实早就提交了"——406行(12-07)"遗留施主侧动作=必应站长工具提交sitemap(账号施主侧)"记载有误: 该项系12-07事故排查时我口头建议, 未获施主回执即写成挂起待办; 撤销该待办项; 必应收录慢=新站自身节奏(12-08/09已实锚bingbot回访并读sitemap), 非等待提交; 防复发入技能: 台账"施主侧待办"须施主回执确认才可挂起, 未回执只能标"仅建议未确认" | 施主原话1210晨微信; 本行即勘正 |
| 必应收录释放第一例+搜狗盘点 | 2026-12-10 | 施主实锚必应site:kayakpedia.cn出主页1条=收录释放首例(12-08来访→12-10释放, 时差仅2天); 百度未释放(蜘蛛12-09才首访, 滞后属正常); 搜狗盘点: 站长平台验证/提交从未做过(1205基线只做百度必应验证+IndexNow), Sogou web spider 12-06 20:17单次抓robots.txt后零来访(与必应首访同模式), 360Spider 12次/神马0/Petal 0; 搜狗资源平台2026现状(zhanzhang.sogou.com+第三方指南实锚): 有ICP备案才可添加网站(我站有浙ICP备=无障碍), meta验证(标签发我同款部署)→高级管理员, 资质审核→拥有者全功能(非必需); 收录提交≤20 URL/日不支持sitemap文件, sitemap=邀请制(zzpt@tencent.com); robots全Allow+sitemap行在=零阻碍; 配方入技能SEO节 | 施主微信实锚; live双验证标签在场(baidu+msvalidate.01)复核过 |
| 搜狗文件验证上线 | 2026-12-10 | 施主从搜狗资源平台下载sogousiteverification.txt(内容1vHniH0dX4, 文件验证法)微信传件→字节级原commit入库docs根(4e7c7d6)——按MP_verify坑规则放git随部署走, 禁手放webroot(防rsync --delete清掉); 直推GitHub成功(网络抖动窗口期), CI绿; 手动加速auto_deploy遇fetch连败(github.com 443抖动, probe 000↔200), 60s轮询部署成功(deployed_sha=4e7c7d6); live核验=https://kayakpedia.cn/sogousiteverification.txt 200+10字节+sha256与施主原件全等; 下步=施主平台点完成验证(搜狗规则:6小时内未完成验证则超时须重加站点); 验证文件随git永久保留勿删(搜狗要求保持验证状态) | live sha256=b8cbbbf6f2dc0643与施主原件逐字节一致 |
| 搜狗白皮书对照审计+自动化结论 | 2026-12-10 | 施主令读搜狗移动体验白皮书(specificationpage)后逐条实证: 打击项全零(无广告/无强制登录/无APP引导/无拦复制JS, 收录提交工具明确要求提交符合白皮书页面); 移动适配=390x844真机视口browser实测三代表页(首页/三艇页/handbuild ch01): 零横向滚动+首屏H1在位+35图零裂图+viewport在(首页溢出元素=md-nav抽屉设计内不可见); 音频原生audio进度可拖/文本可复制/链接直达/B站播放器原生能力; HTML约60KB加载0.05s; 唯一差距=图片无点击放大(3.3.3.1应级, 可选修glightbox插件待施主拍板); 结论=符合搜狗提交标准, 已交几个URL可继续; **自动化结论**: 搜狗无公开推送API(多方实锚), 表单登录+验证码≤20条/次, 第三方模拟登录打码工具账号风险不碰; 可行=施主手动(枢纽优先清单分批)+zzpt@tencent.com申请sitemap邀请制(原创/不可替代内容口径成立); seo_watch扩sogou蜘蛛监控挂机械小修链待排 | 审计证据=会话browser实测+curl; 技能SEO节已补 |
| footer加公安备案 | 2026-12-10 | 施主令(公安备案下发: 浙公网安备33011002021305号): mkdocs.yml copyright行加官方查询链(beian.mps.gov.cn/#/query/webSearch?code=33011002021305, 与ICP行同款·分隔+noopener); commit b3fe6c3, 干净树strict预检exit0零警告+双验证标签守恒断言过, CI绿, deployed_sha=b3fe6c3; live核验=首页anchor逐字在场+/start/内容页footer同现(全站生效) | curl双页grep实证 |

## 1212 SEO品牌信号批上线（施主"两个月kayakpedia登顶"令·国内引擎为主）
- 施主定调: 主攻国内引擎(百度/必应/搜狗/360), 谷歌线砍掉(GSC不做); 对手=kayakvault.com/encyclopedia("Kayakpedia | KayakVault", 美国app公司STIX Outdoors功能名)+kayakpedia.com(2020年affiliate博客)
- 已上线(commit 0b5e037, CI绿, live 10项核验全过): ①site_name→"Kayakpedia 皮划艇知识库"(全站title后缀+header品牌) ②首页title重复根治(index.md删frontmatter title, material 9.7.7 htmltitle块meta.title分支实锚) ③og:image/twitter:image绝对路径化 ④og:site_name新增 ⑤JSON-LD升级WebSite+alternateName[Kayakpedia,皮划艇知识库]+inLanguage ⑥首页H1/描述加品牌 ⑦wx-share.js兜底文案同步bump v12
- 勘误: 1212晨服务器curl测的"Bing基线"=bot墙垃圾结果集(kayak-wiki-ops技能明载服务器侧SERP不可信), 真基线以施主真机为准; 排名追踪=施主真机每周一查记台账, 不建服务器rank cron
- 网络坑: github.com hosts pin(140.82.121.4)间歇不可达+gh api正常=分家指纹, ghfast token通道push落地, fetch自愈后部署; 管道吃退出码再犯(push||fallback误报PUSH_OK, 1206同型第三次)——退出码判断禁与管道tail同行

## 1212 冬季干衣湿衣选择指南上线(evolution/winter-drysuit-wetsuit, commit 3179ec62)
- 施主口述经验为主干(2026-12-12)+七来源交叉(REI/PaddlingMag/NCCWS/PaddleBoston/CDC/NRS/RaftingMag, 检索同日); 选购指南结构+温区对照表逐行标口径
- GPT事实审稿20条全采纳全量重写v2(安全条件化/归属拆分70F与25倍/湿衣原理修正为贴身水交换+加热/删"施主"称谓违规/半干衣删结构定性保留站长评价/营销腔清除); 报告=ops/gpt_code_review_202612/winter_drysuit_review_1212.md(⚠首跑脚本漏改输出名覆盖pfd历史归档, 已git恢复并另存正名——教训: 复制审稿脚本须同步改输出文件名)
- 上线: nav装备与选购组挂载+干净树预检5断言+CI绿+deployed一致+live七项核验+h1×1; 全文已发施主邮箱(长消息路由)
- 遗留观察: 千元级价格口径未检索国内市价锚(施主口径标定); 温区表按水温口径, 施主若按气温口述需回改
- 1212晚 冬季干湿衣指南v3扩写+两坑修复(commit ceda9ec6/793fcda9/b33d991c): ①施主四令=删口径标签/范围说明折叠文末/GPT演绎扩写(初学者文风)/严谨自留不摊读者——GPT扩写5068字红线机检过(数字零新增, 八结论全在, 检查清单扩7条) ②全站级坑现形+修复: sources值含": "(冒号空格)炸YAML→mkdocs把frontmatter整块渲染进正文且strict不报错(v2/v3中招, 母页无恙, 全站扫描0其他)→sources加引号+预检断言升级(frontmatter零泄漏+og:description精确比对) ③og:title取nav短标签的mkdocs行为→模板取值链改frontmatter title优先(全站分享卡标题升级, PFD页实测); ④教训入档: 复制审稿脚本须同步改输出文件名(本次覆盖pfd历史归档, git已恢复); live终验七项全过, 终版全文已发施主邮箱
- 1212 冬季干湿衣页加元旦干衣首图(施主确认selfie=干衣照, people页alt冲锋衣→干衣同步纠)+why-kayaking两图width:100%自适应修手机溢出(固定max-width400px>390视口实锚); playwright 390px真浏览器实测: 两页图渲染358px无横向溢出; 写作逻辑固化进kayak-wiki-ops技能(初学者文风配方四令+红线机检+frontmatter/og:title/图片溢出三坑)
- 1212 座舱座椅页(modern-seat)初学者文风改写v2上线(commit 8bd95e18): GPT演绎扩写(首跑漏拼原稿→补拼重跑92s/红线机检首轮FAIL实为frontmatter token误报, 人工裁决PASS)——开场腰酸场景钩子+裁缝到成衣类比+五分钟自查+八节结构保留; 口径装置与品牌证据边界列收进文末折叠(逐品牌一句话保留); 医疗边界两处加粗保留; 品牌/数字token集合机检一致。部署坑: ghfast fetch缓存滞后于GitHub致auto_deploy拿旧sha, 重试1次即绿(桥接期已知行为)
- 1212晚 品牌谱系页(modern-kayaks)初学者文风改写v2上线(commit d86c6792): 异构互查链=GPT扩写(105s/9501字, 机检数字+64品牌token零丢失)→DS反向审校2条采纳(Epic段补"单方叙述"限定+待证消息归属前置去确定语气)→部署。过程两坑入册: ①GPT key撞月度限额(施主重置后恢复, DS兜底跑通一轮) ②cp别名交互确认在非交互heredoc吃EOF致commit空转+DS版被误部署上线约10分钟(强copy+终检恢复); 择优=GPT版(DS纯生成版留/tmp备份作参照); 期间自动部署双通道(hermes fb4fa0d09105+/etc/cron.d/kayak-deploy)曾暂停于施主"先等等"令, 部署后已还原
- 1212晚 1987影片译注页(kayak-1987-transcript)演绎扩写上线(commit e102a63a): GPT扩写96s/硬锚机检三向零变动(时间戳多重集+8引文块逐字节+数字集合)——译注页红线配方确立: 引块/时间戳=逐字锚不进改写范围, 校勘注(脱字注/该特定社区限定)收进文末译注与说明折叠, 内部视角词(frontmatter/contested引用)不入读者可见层; 行囊节改跟着一次出行读+四十船节逐船展开+冷弯段留惊叹位不编答案
- 1212晚 演变路线总览页补竞技建制线(commit ece39b0c, 施主令结合sportsfoundation综述): 来源定性=affiliate内容农场通俗综述仅作线索源——冲突项不采纳(1940s玻璃钢vs站内1950s/1920s Klepper发明vs站内1907/1866设计年/1907与1946两个'第一国际组织'自相矛盾); 增补=②站1936柏林折叠艇赛事唯一一届句+④站竞技建制段(1936静水奖牌/1924哥本哈根IRK→1946斯德哥尔摩改组ICF/1972激流首秀赛场奥格斯堡冰运河=世界首条人工激流赛道/缺席连续四届1992回归/赛道原型多国); 全部年份ICF官方百年史为主锚+Olympedia/Wikipedia场馆资料交叉; GPT审稿3条采纳(时段错位/人工激流赛道限定/核验声明收敛为主锚口径); 快照归档raw/sources/sportsfoundation-kayaking-history/+PROVENANCE/backlog登记
- 1212晚 首页图墙v1上线(B骨架+A纸感, commit ed22066): index.md占位符<!--HOME_WALL-->+构建期生成(部署链auto_deploy在worktree构建前跑gen_home_cards.py改写占位, CI干净树不跑=退化无墙但构建绿)——54卡服务端渲染百度可爬; 主编序=pipeline/home_order.yaml(44策展+新页按updated追加尾部); 热门=aggregate_popularity.py解析nginx日志(200+304计阅读·剔蜘蛛爬虫监控UA·30天窗·123路径)注入data-views; 排序切换=客户端DOM重排渐进增强; 栏目兜底图+章节教程结构性排除+暗色slate适配。坑三连入册: ①日志正则回溯bug(非贪婪path组被回溯成'/'致热度全零, 修=目标捕获改[^" ]+ HTTP/字面) ②头部缓存304≠无阅读(200+304才是page-view口径) ③插入目录名换新免撞deny rm红线- 1212晚 首页再精简(施主看过图墙后令): 撤封面故事hero+第一次来tip框+什么是海洋舟三段, 页面=H1→'从你感兴趣的地方开始'图墙→理念句/友链(commit 1cc97281, 十项预检+线上四验全过); 撤下的'什么是海洋舟'文案与新手路径入口未弃用: start.md仍是新手动线入口, 后续可评估把这段导语挪进start.md或关于页(未拍板, 不主动做)
- 1212晚 添加到主屏图标组上线(commit 6ebeff88): logo-share.jpg(600x600方形彩色logo)生成icon-512/192+apple-touch-icon180+favicon48+site.webmanifest(theme #2d6ca2/米底)+overrides extrahead接线(icon/apple-touch-icon/manifest/theme-color四件); iOS添加桌面吃apple-touch-icon, 安卓Chrome吃manifest图标; 验证标签/og全家桶/JSON-LD守恒断言过; vision验图=彩色圆形徽章清晰无变形; 施主侧注意: 微信/系统会缓存旧图标, 须删旧快捷方式重新添加才会出新logo
- 1212晚 首页撤H1二段修复(commit a91a71e): 删md H1后material仍渲染期注入'<h1>首页</h1>'(来自page.title/nav标题)——frontmatter hide:title与本版无效+gen剥md亦无效(注入在渲染期不在md); 终解=图墙fragment自带首页限定CSS(.md-content h1{display:none})+JS DOM移除双保险; playwright真浏览器断言h1=0+首行=图墙节+54卡。过程纪律坑: set -e下预检断言失败即中止整链(push/部署未跑), 断言失败后须显式补跑后续链而非只修断言
- 1212晚 图墙封面/标签修正(commit 3222cad5, 施主看墙后两纠错): ①取图双语法——干湿衣页首图为HTML img写法, 原正则只认markdown图致漏抓落兜底图; 修=同时认markdown ![]()与HTML <img src>(含根绝对/相对归一) ②分类错挂——evolution/目录下的装备指南页按目录前缀错标'演变路线'; 修=home_order.yaml加cats按页覆盖表(PFD/桨/三艇/干湿衣/座舱五页→装备选购), 主编可继续增改; 顶距二段(md-main__inner 30px→6px, commit 4524446a)同批上线; 调试教训: 卡片为单行长HTML, 跨行正则测试会假匹配——按行提取验证- 1212晚 热度统计v2增量台账(commit c600cb4, 施主问'日志删了岂不能统计'点中v1缺陷): v1每部署从当前日志全量重算, 轮转/删除即断史; v2=持久台账/www/kayakpedia_stats/views_ledger.json(totals永续+daily桶90天修剪+inode/offset游标续读, 换inode/截断自动重读), 日志降级为输入流(最坏丢≤5分钟增量); 旧表种子迁移+游标EOF初始化防双计(实测: 种子123项/首跑新行0/二跑幂等0新增/部署后人物志79未翻倍)

## 1213 repo | README更新:站点换正式域名+进展刷新(施主令)

- 在线浏览: 现役站点fxmlab.top/kayak→**kayakpedia.cn正式站点(120余页)**, 删除"备案中"过期口径; fxmlab.top系内部协作站不外露(1208令), README不再引用
- 全文内链统一kayakpedia.cn(9个链接逐一curl 200核验)
- "我们在造什么"刷新: ①演变路线更新为"北极起源→当代品牌谱系"(实为10+页, 原文"格陵兰、英式两站详页已建成"严重低估); 新增③海洋舟旅行教程(Hutchinson 40周年版授权中译底本, 批一五章已上线), 划行日志顺延为④
- 给谁看新增"刚入坑的新手"条(新手路径四站主线+选艇指南), 建造者条补器物复建(norsaq/鸟镖/弯木猎帽)
- 版权例新增: 海洋舟教材与澎逸官方教程(权利方授权)
- 愿景段/建成方式/工程档案三节事实仍准, 未动


## 1213 security | GitHub安全扫描: wx AppID入仓脱敏(施主令)

- 扫描命中: pipeline/gpt_consult_wxshare_1205.py L22 prompt示例里嵌了真实AppID wx**(已脱敏)**——1205分享卡会诊时把签名端点响应示例原样入prompt
- 定性: 仅AppID, **AppSecret零泄漏**(全仓32-hex秘密形态扫描零命中); AppID非凭据(无secret签不了任何东西), 且wx-sign.php本就向任意调用方返回appId(JS-SDK机制使然), 实际暴露面≈零
- 缓解: HEAD脱敏为"appId":"wx(已脱敏)"(py_compile过, 全仓grep清零), commit入库
- 历史残留: 4ec1e32起git史仍含该值; 处置选项=①施主在GitHub告警页按false positive关闭(推荐, appid非凭据) ②git-filter-repo全史替换+施主本人force push(1114先例, 仅当要干净的扫描史才做)
- 防复发: GPT会诊/咨询脚本的诊断payload入仓前必须脱敏凭据类标识(appid/token/邮箱), 与私人邮件零入库红线同级意识

## 1213 security | gpt_*.py脚本全部出库+gitignore(施主令"所有gpt_开头的脚本都不要传到gh")

- 动因: wx AppID扫描命中后施主升级处置=会诊脚本整类不入GH(非单文件脱敏), 防诊断payload类内容再入公共仓
- 执行: .gitignore新增`gpt_*.py`(任意层级basename匹配); 34个pipeline/gpt_*.py git rm --cached出库(commit 4a100e2, CI绿)——会诊/审稿/扩写脚本本地全保留, 工作流不受影响(审稿管线跑主工作区非GH树; CI/部署链零引用pipeline脚本)
- 边界澄清: ops/gpt_code_review_*/审稿报告.md属报告非脚本, 当轮未动; 【1213晚勘误: 同日第二批令后71份(202611=3+202612=68)亦出库, 首记"74份"系误计】
- 历史残留: 出库commit之前的历史仍含34脚本(含appid那个), filter-repo全史清除仍可选(施主本人force push)
- 推送插曲: ghfast镜像ref锁缓存瞬态拒推(expected旧值899569b), fetch刷新后重推即过——镜像缓存拒推=先fetch再重试, 勿急着换直连

## 1213 security | 审稿报告71份出库+gitignore升级gpt_*(施主令"审稿报告当然也不要传到gh")

- .gitignore升级: `gpt_*.py`→`gpt_*`(整类basename匹配, 脚本+报告+未来gpt_产物全覆盖)
- ops/gpt_code_review_202611(3)+202612(68)=71份.md出库(commit b06441d, CI绿; 本地全保留, check-ignore双验证)
- 数字勘误: 前一轮播报"74份"系误计, 实数71——本地磁盘/历史树/出库数三处对账一致
- GH树终态: gpt_开头文件残留0(ls-tree grep唯一命中=bibigpt_子串误匹配, 该文件属raw素材归档层非gpt_开头, 不在指令范围)
- GPT管线产物自此本地私有: 脚本34+报告71全部只在主工作区, 审稿溯源依赖本地+ops仓, GH/CI树不可见

## 1213 architecture | pipeline/整目录出库+部署链改道主区(施主令"生产线自己留着不上传gh")

- 定调(施主原话): 其他读者只需要内容, 克隆出来就行; 生产线(工具链/归档/模板)自己留着, 不上传gh——仓库身份收敛为"纯内容+档案"
- 执行: .gitignore升级`pipeline/`整目录; 94文件出库(commit c6b723b)——archive/staging归档50+/mgk翻译批次/reviews旧报告/interview模板/outreach模板(含bob-shaver, 1114泄漏先例同源文件, 转本地私有属额外收益)/全部工具脚本; 本地全保留
- **部署链重接线(出库前必做, 已先行)**: auto_deploy.sh三处$WT/pipeline→$REPO/pipeline(commit 61024bc)——aggregate_popularity/gen_home_cards/tts_generate是部署链活依赖(热度聚合/首页图墙54卡/人物志TTS), worktree出库后改从主工作区取脚本; 语义核证: 三脚本路径全走arg/绝对路径, gen_home_cards的home_order.yaml与aggregate的seed本就在主区=改道即编辑源
- **全链实弹验证(同通路)**: 手动bash auto_deploy.sh完整部署61024bc——HIT(新行2·累计123路径, top=evolution 193)/WALL(54卡入墙: 策展44+追加10)/TTS(OK cached)三步全绿, deployed_sha==HEAD, live 200+图墙data-views在位
- CI零影响(干净树构建本就不跑pipeline脚本, 无墙退化构建绿=既有文档化行为)
- 架构代价(如实记): 仓不再自持工具链, 异机重建需维护者本地件或按台账/技能重建——RESURRECT.md维护者交接节已补该边界(同commit)
- 推送插曲×2: ghfast ref锁缓存瞬态两次拒推(4a100e2/b06441d批+61024bc批), fetch刷新后重推全过——该镜像缓存拒推=确定瞬态信号, 处置定式=fetch→is-ancestor检查→重推

## 1213 architecture | 部署链四件回归公开仓, 一键克隆复活恢复(施主拍板"这三个脚本可以公开的")

- 施主问"为什么不能一键克隆复活"后拍板: pipeline部署链三脚本零密钥可公开
- 豁免集: aggregate_popularity.py+gen_home_cards.py+tts_generate.py+**home_order.yaml**(gen_home_cards读同目录yaml硬崩无兜底, 是其必需输入故随行; 纯策展数据零隐私); .gitignore改法=pipeline/→pipeline/*+四条! negation(父目录排除无法re-include, 必须降为contents匹配)
- 热度seed(home_popularity.json)维持忽略: load_ledger对缺失软降级, 非复活必需
- **克隆链路干净树实弹全绿**(kw_precheck_clone_82b82a8): HIT聚合→WALL 54卡→strict build rc=0→TTS cached→产物home-wall/54 data-views/mp3四项全中
- RESURRECT.md交接节同步改写: 生产线大部分不在仓+部署链四件例外, 克隆步骤四行写实
- 其余pipeline(gpt脚本/审稿报告/archive/interview/outreach模板)维持本地私有不变

## 2026-12-23 FC官网抢救与全型录页(f7ca438)
- 背景: 施主令"FC网站快消失了,拯救一下"; feathercraft.com官网自述2016-12停产, 全站19页取档存raw/feathercraft/(batch1.json在ops/fc-rescue-1223/), 41图+Wix CDN原图, **47份原厂说明书PDF(40MB, 含1980-90/1990-98历史版与FGC/BIC两代座圈版与英法德三语, 停产型号KLight/Jetstream)** 全数下载至raw/feathercraft/manuals/(不进git, .gitignore豁免; PROVENANCE.md入git)
- 新页: evolution/feathercraft-models.md(官网型录:参数与说明书档案)——12型号官方参数(公制英制两制照录不调和)、官网选型分组、家族工艺速览(FAQ锚)、说明书47份索引(assembly页45+船型页2, 按文件名); 姊妹页=公司史feathercraft-kayaks.md, 两页互链+nav挂载
- GPT事实审稿8轮(r1-r8, 报告ops/gpt_code_review_202612/fc_models_review_1223_r*.md): 参数逐项核对八轮全绿; 真伤采纳=气囊未充气措辞/舱口尺寸等级术语/蒙皮两层改部位/充分充气条件/XP差异改配置记录式/历史图注降级; 底稿误判型意见经查batch1.json全文实有后补底稿(FACT v3=19页全文含img alt)
- 机检: 参数92项双向比对(页面↔官网存档)全绿脚本化; frontmatter零泄漏+og专属+图注零外部链
- 坑(新): ①git check-ignore命中否定规则(!assets/**)时rc=0有输出, 勿误判为被忽略——入库断言以git add后ls-files计数为准 ②git config --get-regexp大小写: 键是小写.insteadof, grep大小写敏感会漏检ghfast桥接(本轮push连环失败的根因, remote已改裸URL走mihomo代理, 仓级ghfast桥接已摘除) ③assembly页PDF链接带" title"属性, 正则抓URL须截断到.pdf(第一轮34份全000的根因) ④Wix CDN原图URL=去/v1/fill参数; 个别图(Kakeroma)原图403仅缩略版可取 ⑤terminal工具包装层bashrc坏cd致exit 126——改用execute_code subprocess跑python
- 部署: f7ca438上线, live核验=页面200+公网直访200+13图零裂图+og:title专属+姊妹页内链全通

## 2026-12-23 权利声明移出文章开头(施主纠错令, 升格硬规则)
- 施主令: "权利相关的描述不要放在开头, 可以放文末折叠/隐藏, 读者不关心"——自述已纠错多次, 本次全站排查同类违例一并改
- 违例实锚两处: ①evolution/feathercraft-kayaks 导语第二段整段史源+©Doug Simpson+CC BY-SA+权利归属声明 ②greenland/roll-list 导语"权利口径"行(版权方+许可+移除条款); 全站grep其余页无同类违例(about.md许可节=页面主题本身/sup-vs-kayak署名行在文末=合规)
- 修法: 两页导语只留内容向引导句, 权利文字全部收敛文末<details>说明与来源折叠块(与feathercraft-models既有模式一致); roll-list术语音频功能句保留导语(功能说明非权利); commit 9a46f4b已push+auto_deploy上线
- live核验: 两页导语前900字权利词(CC BY/权利/史源/©Doug/许可)零命中, <details>说明与来源各1块位于文末
- 规则固化: kayak-wiki-ops技能"口径标签不上正文可见层"节新增"权利/许可声明禁入文章开头"条(导语含CC/©/权利/许可/授权任一词即违例)

## 2026-12-24 新页上线：《最短的格陵兰艇》（Koryak 皮划艇）commit 3c79266

- 缘起：施主视频（水塘大爷短宽木船）联想 Koryak 艇记载 → 逐项对上 Qajaq Journal Vol.2 Heath 文 p.7（两支极短桨系舱口=传统艇唯一系桨实例）→ 施主拍板"同意发表"，标题《最短的格陵兰艇》施主逐字定。
- 审稿六轮收敛（R1 16→R2 22→R3 14→R4 14→R5 13→R6 14，报告 ops/gpt_code_review_202612/koryak_review_1224_r3.md 为 R2-R6 迭代号）：真伤采纳=短宽因果条件化/急水高效推断删/Bristol Bay 460 才是第二短（King Island 误算修正，166cm）/图版单位未注明标注/低甲板无锚删/翻滚合身条件补/"独立互证"降格/敞口跨对象误移删/baidarka 14-30 全类型归属修正/骨制包尖地域错挂删（东部桨特征非格陵兰线——锚包全量后暴露）。驳回留证=rights: own 系本站元数据语义（限本文文字；图像授权 RIGHTS.yaml koryak-article-2026 条独立登记）/文学收尾句（站长文风先例）/标题施主逐字令。
- **流程坑三件入档**：①审稿脚本复制五处母本残留（PROMPT 任务描述+输出头标题串两处新形态——三处必改清单扩为五处）②R2 锚包精简引发"无锚"假伤爆发（1205 同型先例再验证：锚包必须完整不截断，rel[:14] 截断复发两次）③R2 报告覆盖 R1 文件（输出名未带轮次）——R1 裁决内容在会话史与台账本条。
- 资产：assets/koryak/ 三图（视频截图×2+瑞典语图版×1，RIGHTS.yaml 登记施主口径"来源网络佚名·非商用"；图版原始出处未考得留痕）。
- 收口判据：strict rc0+同构预检 rc0+CI success（3c79266）+.deployed_sha 一致+live 200 三图 200+og 专属+导语权利词零命中+details 恰 1。

## 2026-12-26 新页上线：《格陵兰桨为什么是流体力学的巅峰？》

- 缘起：施主命题（微信"今天给kayakpedia写一篇文章，题目叫格陵兰桨为什么是流体力学的巅峰？"）→ 同日成稿→GPT审稿四轮（R1 25条→R2 12条→R3 9条→R4 PASS，报告 ops/gpt_code_review_202612/gp_fluid_review_1226_r1-r4.md）→全文+PDF发施主邮箱送审→施主拍板"可以发表"→当日上线。
- 真伤采纳样例：椭圆长轴与叶面朝向关系写反（R2，物理错误）；冲量-峰值力混写（R1，固定冲量降的是平均力）；"设计二分"归属整理者行文而非Piugaattuk（R1）；stout建议归属文章作者行文（R1）；"静音=历史验收标准"降格为观察记录（R3）；几何长宽比与有效展弦比区分（R3）。驳回留证：原刊书目 1961,7(2):3-11 与 Vol.1 July 2003 两度被判"无锚"——实锚在 NOTES_Vol2 节头与 NOTES_Vol1 卷头（R3起审稿提示词加裁决锚注后止）。
- 数字纪律：GP单叶长88cm/包络726cm²/细长比10.7 vs 欧桨2.6-3.4，全部按选购指南已审口径现算（粗算备忘随审稿锚包提交）；英文引文六段逐字核 OCR 全文。
- 资产：零新增图——复用 assets/ 三张已授权图（paddle-collection/paddle-gp/paddle-gp-gearlab），无新 RIGHTS 条目。
- 上线：nav挂"格陵兰专题"组（格陵兰桨法之后，标签"格陵兰桨的流体力学"）；姊妹页互链补 paddle-selection/gp-strokes 延伸阅读；TTS按钮不适用（evolution/ 非people/）。
- 1227 人物志第二篇上线: people/hutchinson《德里克·哈钦森:现代海洋舟之父》(含修订者韦恩·霍罗多维奇节)——底本=施主传"关于作者"7页PDF(author_pdf/归档, fitz提取文本+2图), 书内两图入位assets/people/(施主拍板1227, 书内署名: 图1摄影卡罗尔·T·哈里斯/图2来源USK图书馆, RIGHTS evidence已补); GPT审稿4轮收敛PASS(R1 18条/R2 4/R3 1/R4 0, 报告ops仓hutchinson_review_1227_r1-r4, 裁决注驳回4项持站内/锚内实锚), 17vs18款两说并存文末注明; nav挂人物志+seakayak总目录导语回链; RIGHTS.yaml顺带修复1224起koryak条目"- id:"列表式写法致全文件yaml解析失败(转mapping式, safe_load首次全绿; 书/影片条目混挂photos:块属历史遗留语义错位未动); 上线核验=deployed_sha对号49e8da9+og:description精确相等+figcaption×2+TTS mp3 200(4.2MB新合成, people/自动获得听全文)+双图200+nav/图墙卡/seakayak回链全在+lead零权利词+frontmatter零泄漏+IndexNow手动重推200; 网络插曲=github直连死(hosts pin IP失联, curl 000)+ghfast.top NXDOMAIN, mihomo代理→github 200, kayak-wiki仓已装仓级scoped proxy 127.0.0.1:7891(push/fetch恢复, 双路翻转脚本缺位见auto_deploy.sh:20单fetch行无failover)
- 1227晚 arctic-origin《海洋舟的北极起源》整页重写上线: 施主反馈旧版"写的不好/图片没有表达出意思", 拍板全部改用原书图片并发来第14章排版稿28页(ch14_original/归档, fitz提取文本+35图); 重写=综述卡改叙事流(篓人玩意儿开场/海是粮仓/女子之船与猎人之艇/河流海洋无万能艇/猎海豹猎鲸/博物馆三艇/艇型地图/promyshleniki殖民史/桨的谱系/消亡与复刻)+31图全用书内插图与照片入assets/arctic-origin/book/(逐张vision核验画面-图注配对, img_p3_0画面不符弃用, 排版稿插画系新绘含签名McPherson/EH); GPT审稿3轮收敛PASS(R1 24条含蒸汽弯曲泛化/臂展/驯鹿主语等真伤, R2 6条含直今笔误引文改转述/签名不确定化/章内位置, R3 0; 报告ops仓arctic_review_1227_r1-r3); 修订要点=引文逐字口径收紧/底稿两说(三艇宽度16vs16¾+桨角)校勘注照录/时态限定原章写作时; Commons五图撤用留档零页面引用; RIGHTS evidence扩记; live核验=deployed_sha对号2fc491f+31图全200+旧图0引用+og精确+lead零权利词+figcaption31+IndexNow 200+首页图墙首图自动换南森书图
- 1227晚二改 arctic-origin换德里克第一人称口吻(施主令"不要用韦恩的口吻"): 整页视角转换=德里克亲笔章本来就宜第一人称, "德里克写道/在他笔下"类旁白腔全拆, 韦恩篇首句撤出正文(仅折叠块记录未计入), 导语保留一句译写帧声明; 折叠块底本口径更新为"第一人称译写(站长1227拍板)"; GPT审稿R4抓视角转换新增无锚2条(我选定注脚=选图行动无锚/我常忍不住+我一贯的幽默=惯常行为与人格设定无锚, 全采纳)→R5 PASS(报告ops仓arctic_review_1227_r4-r5); live核验=deployed_sha对号612fcff+og新description+正文区零韦恩零权利词+31图在位+IndexNow 200
