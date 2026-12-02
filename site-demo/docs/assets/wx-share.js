/* kayakpedia 微信分享卡 (1202): JS-SDK全卡控制 + meta静态层双保险
 * 仅微信内激活(非微信走og meta层); 签名失败静默(meta兜底)
 * imgUrl优先取正文首图, 否则统一封面cover.jpg
 */
function beacon(obj) {
    obj.url = location.href.split('#')[0];
    try {
        fetch('/wx-log.php', { method: 'POST', body: JSON.stringify(obj) });
    } catch (e) {}
}
(function () {
  if (!/MicroMessenger/i.test(navigator.userAgent)) return;
  var s = document.createElement('script');
  s.src = 'https://res.wx.qq.com/open/js/jweixin-1.6.0.js';
  s.onload = function () {
    var url = location.href.split('#')[0];
    fetch('/wx-sign.php?url=' + encodeURIComponent(url))
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (!d.ok) { beacon({ err: 'sign:' + (d.error || 'unknown') }); return; }
        wx.config({
          debug: false,
          appId: d.appId,
          timestamp: d.timestamp,
          nonceStr: d.nonceStr,
          signature: d.signature,
          jsApiList: ['updateAppMessageShareData', 'updateTimelineShareData']
        });
        wx.ready(function () {
          wx.checkJsApi({
            jsApiList: ['updateAppMessageShareData', 'updateTimelineShareData'],
            success: function (r) { beacon({ ok: 'checkJsApi:' + JSON.stringify(r.checkResult) }); },
            fail: function (r) { beacon({ err: 'checkJsApi fail:' + JSON.stringify(r) }); }
          });
          var img = document.querySelector('.md-content img[src$=".jpg"], .md-content img[src$=".jpeg"], .md-content img[src$=".png"], article img[src$=".jpg"], article img[src$=".png"]');
          var imgUrl = 'https://kayakpedia.cn/assets/logo-share.jpg';
          if (img && img.getAttribute('src')) {
            imgUrl = new URL(img.getAttribute('src'), location.href).href;
          }
          var descMeta = document.querySelector('meta[property="og:description"], meta[name="description"]');
          var link = location.href.split('#')[0];
          var title = document.title.replace(/ - 皮划艇知识库$/, '') || '皮划艇知识库';
          var shareData = {
            title: title,
            desc: (descMeta && descMeta.content) || '皮划艇历史与经验档案——新手入门、划行日志、船型谱系',
            link: link,
            imgUrl: imgUrl
          };
          wx.updateAppMessageShareData({
            title: shareData.title,
            desc: shareData.desc,
            link: shareData.link,
            imgUrl: shareData.imgUrl,
            success: function (res) { beacon({ ok: 'appshare:success' }); },
            fail: function (res) { beacon({ err: 'appshare:fail:' + ((res && res.errMsg) || JSON.stringify(res) || '') }); },
            cancel: function () { beacon({ ok: 'appshare:cancel' }); }
          });
          wx.updateTimelineShareData({
            title: title, link: link, imgUrl: imgUrl,
            success: function (res) { beacon({ ok: 'timeline:success' }); },
            fail: function (res) { beacon({ err: 'timeline:fail:' + ((res && res.errMsg) || JSON.stringify(res) || '') }); }
          });
          beacon({ ok: 'ready' });
          beacon({ ok: 'P1|' + title + '|' + (descMeta && descMeta.content || '').slice(0, 60) });
          beacon({ ok: 'P2|' + link + '|' + imgUrl });
        });
        wx.error(function (e) { beacon({ err: (e && e.errMsg) || 'wx.error' }); });
      })
      .catch(function () { beacon({ err: 'fetch fail' }); });
  };
  document.head.appendChild(s);
})();
