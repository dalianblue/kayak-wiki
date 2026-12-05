#!/usr/bin/env python3
"""gpt_consult_wxshare_1205.py — kayakpedia微信分享卡不显示·GPT会诊(施主令'先问问GPT')
输出: ops/gpt_code_review_202612/wxshare_card_consult_1205.md ; exit 1 = API失败
"""
import json, sys, time, urllib.request

cfg = {}
for line in open('/root/workspace/gpt.md'):
    line = line.strip()
    if line.startswith('http'): cfg['base'] = line
    elif line.startswith('sk-'): cfg['key'] = line
    elif line.lower().startswith('model:'): cfg['model'] = line.split(':', 1)[1].strip()
assert {'base', 'key', 'model'} <= cfg.keys(), f'gpt.md缺字段: {cfg.keys()}'

PROMPT = """你是精通微信JS-SDK、微信外链卡片机制与移动端WebView排障的资深顾问。请对下述问题做机制级诊断。我方是站点运维方(一休)，用户(施主)是站长，设备为OpenHarmony 7.0手机、微信Android版8.0.23.48(ArkWeb内核)。

## 问题
自有静态站 https://kayakpedia.cn/ (已ICP备案, 认证服务号JS-SDK) 的页面在微信里分享**不出卡片**：粘贴链接路径与页内"转发给朋友"面板都显示**裸URL文本形态**(无缩略图/标题/描述)。以 /evolution/feathercraft-kayaks/ 页为样本。

## 我方已排除的服务端故障面(全部有实测证据)
1. 页面 og meta 完整且专属：og:title/og:description(专属句非站语)/og:url/og:image(logo-share.jpg 600x600 83KB)/twitter:card=summary 全在；页面200。
2. 签名端点 GET /wx-sign.php?url=<页面URL> 返回 {"ok":true,"appId":"wxe822388b9fcd5285",timestamp,nonceStr,signature}；jsapi_ticket缓存为06:48从微信侧新鲜拉取(errcode=0才写缓存，7000s窗口)，签名URL与页面URL一致(含query时JS以location.href去#传参，端点按同URL签名)。
3. 页面JS(wx-share.js v8)：仅微信UA激活；boot探针→加载jweixin-1.6.0.js→fetch签名→beacon回传sign_raw原始响应。今晨设备实测：boot+sign_raw ok:true，**零错误回传**(wx.error/config:fail/updateAppMessageShareData的fail回调/onMenuShare系列失败都会beacon，一条都没有)。
4. JS对新旧接口双挂兜底：wx.updateAppMessageShareData + wx.updateTimelineShareData(带fail回调) + wx.onMenuShareAppMessage/Timeline(旧接口)。
5. 页面正文首图 fc_brand_ad.jpg (97KB jpg, 非webp) 200可达；v5时代修过"webp首图致面板裸URL"的坑，本次首图为合法jpg。
6. og:image 与 jsapi 域名：kayakpedia.cn 在公众号JS接口安全域名内(12-01域名切换后配置，12-02与12-04施主真机验证出卡成功)。

## 微信爬虫与消息侧实测
- 微信爬虫(UA=Mozilla/5.0 Linux Android 6.0 Nexus 5)今晨06:12:26抓取该页(裸URL，无query)，同样执行了页面JS拿到签名。
- 另一爬虫源(180.163.30.100抓页+39.170.2.66抓正文图)08:29刷新裸URL快照。
- 带 ?v=1 的URL爬虫**从未抓过**(施主08:32粘贴发送后至今无爬虫命中记录)。
- 施主重发裸URL(快照已存在)后**粘贴路径仍无卡**(施主口头"好像还是不行"，未带截图)。
- 截图(08:33)：面板标题"发送给：文件传输助手"，内容区只显示URL文本，下方有"发消息"输入框+表情+"取消/发送"按钮——**注意：有发消息输入框这一点更像聊天发送确认而非WebView转发面板**，请分析两种流程各自意味着什么。

## 历史(同域名同设备)
- 12-02: v4探针曾证实 appshare:success 回调但面板仍裸URL → 当时裁决"success回调≠面板渲染(两阶段)，裸URL面板=文本消息形态(客户端分支或对新域名的安全降级)，无确证鸿蒙缺陷**需跨设备对照**(此对照至今未做)" → v5修webp首图误选后施主真机确认全通。
- v7: 新旧接口双挂+成功静默仅错误回传。
- 12-03: 两次 config:invalid signature=ticket瞬时无效，次日缓存过期重拉自愈。
- 12-04: 施主复测"现在好了"。
- 今日(12-05): 探针特征与12-04完全相同(boot+sign_raw ok+零错误)但面板/粘贴均无卡。08:22我方做过一次webroot原子替换部署(内容不变，ticket缓存不在webroot未受影响)。

## 请你回答(按编号，给机制级判断而非泛泛建议)
1. "签名ok+config无错+新旧接口注册无fail+面板仍裸URL"这个组合下，剩余可能的故障机制有哪些？逐条给出：机制名/成立条件/可判别观测。
2. 截图面板形态的定性：它更支持"WebView转发面板未应用运行时配置"还是"这是聊天文本发送确认流(与JS配置无关)"？判别点是什么？
3. 粘贴路径：爬虫已抓(06:12+08:29)但重发仍无卡，微信把URL文本消息渲染成卡的条件有哪些？**域名冷启动/信誉分/备案/公众号主体类型/域名白名单类策略**在2025-2026有没有已知的新站无卡现象？多久/多少次分享后才会"养"出卡片？
4. 设计最小判别实验(≤4步，施主只有一台OpenHarmony手机+微信，可借用一台iPhone或他神手机做跨设备对照)：把"客户端分支问题 / 页面数据问题 / 域名策略降级 / 微信账号状态"四个假设切开，每步给判读表。
5. 微信侧有没有官方自助诊断通道(公众平台后台工具/社区/客服)能查"某URL的卡片快照状态"或"域名卡片资格"？
6. 如果最终定性是"新域名安全降级/冷启动"，运维侧有没有主动改善手段(公众号文章内嵌链接引导爬虫、多篇互链提高域名活跃度、还是只能等)？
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
print(f"finish={ch.get('finish_reason')} usage={usage.get('completion_tokens')}tok/{usage.get('total_tokens')} latency={time.time()-t0:.0f}s")
if not content.strip():
    print('FAIL: 空content(预算被reasoning吃光) — 加大预算重试'); sys.exit(2)
raw = '/root/.hermes/cache/scratch/wxshare_consult_raw_1205.md'
open(raw, 'w').write(content)
final = '/root/workspace/ops/gpt_code_review_202612/wxshare_card_consult_1205.md'
hdr = (f"# GPT会诊: kayakpedia微信分享卡不显示(1205 {time.strftime('%H:%M')})\n\n"
       f"模型: {cfg['model']} | finish={ch.get('finish_reason')} | completion={usage.get('completion_tokens')}\n\n")
open(final, 'w').write(hdr + content)
print('SAVED', final)
