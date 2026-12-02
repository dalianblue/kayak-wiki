/* kayakpedia 微信分享卡 (1202, v7): JS-SDK全卡 + 旧接口双挂兜底 + meta静态层
 * 仅微信内激活(非微信走og meta层); 失败回传wx-log.php(诊断), 成功静默
 * imgUrl=正文jpg/png首图(微信缩略图不支持webp), 无图页用logo-share.jpg
 * 旧接口双挂兜底: 部分安卓/鸿蒙微信新接口注册不生效(1103 FAQ同型根因实锚fact#298)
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
          jsApiList: ['updateAppMessageShareData', 'updateTimelineShareData',
                      'onMenuShareAppMessage', 'onMenuShareTimeline']
        });
        wx.ready(function () {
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
          // 新接口(1.6): 失败回传诊断, 成功静默
          wx.updateAppMessageShareData({
            title: shareData.title,
            desc: shareData.desc,
            link: shareData.link,
            imgUrl: shareData.imgUrl,
            fail: function (res) { beacon({ err: 'appshare:fail:' + ((res && res.errMsg) || '') }); }
          });
          wx.updateTimelineShareData({
            title: title, link: link, imgUrl: imgUrl,
            fail: function (res) { beacon({ err: 'timeline:fail:' + ((res && res.errMsg) || '') }); }
          });
          // 旧接口双挂兜底(注册不生效的客户端由旧接口接管)
          if (wx.onMenuShareAppMessage) wx.onMenuShareAppMessage(shareData);
          if (wx.onMenuShareTimeline) wx.onMenuShareTimeline({ title: title, link: link, imgUrl: imgUrl });
        });
        wx.error(function (e) { beacon({ err: 'config:' + ((e && e.errMsg) || '') }); });
      })
      .catch(function () { beacon({ err: 'fetch fail' }); });
  };
  document.head.appendChild(s);
})();
