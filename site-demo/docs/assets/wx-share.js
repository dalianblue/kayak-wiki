/* kayakpedia 微信分享卡 (1202, v8探针版): JS-SDK全卡 + 旧接口双挂兜底 + meta静态层
* 仅微信内激活(非微信走og meta层); 失败回传wx-log.php(诊断), 成功静默
* v8(1204诊断): boot/CDN失败/sign响应原文三探针 + beacon加Image-GET兜底通道
*   (12-04实锚: 设备拿到143B非标响应且beacon静默——fetch通道疑被客户端吞, img兜底保底)
*   诊断收案后撤探针恢复静默
* imgUrl=正文jpg/png首图(微信缩略图不支持webp), 无图页用logo-share.jpg
 * 旧接口双挂兜底: 部分安卓/鸿蒙微信新接口注册不生效(1103 FAQ同型根因实锚fact#298)
 */
function beacon(obj) {
    obj.url = location.href.split('#')[0];
    var m = encodeURIComponent(JSON.stringify(obj).substring(0, 500));
    try { new Image().src = '/wx-log.php?m=' + m; } catch (e) {}
    try { fetch('/wx-log.php', { method: 'POST', body: JSON.stringify(obj) }); } catch (e) {}
}
(function () {
  if (!/MicroMessenger/i.test(navigator.userAgent)) return;
  beacon({ probe: 'boot' });
  var s = document.createElement('script');
  s.src = 'https://res.wx.qq.com/open/js/jweixin-1.6.0.js';
  s.onerror = function () { beacon({ probe: 'cdn fail' }); };
  s.onload = function () {
    var url = location.href.split('#')[0];
    fetch('/wx-sign.php?url=' + encodeURIComponent(url))
      .then(function (r) { return r.text(); })
      .then(function (t) {
        beacon({ probe: 'sign_raw', body: String(t).substring(0, 300) });
        var d;
        try { d = JSON.parse(t); } catch (e) { beacon({ err: 'sign json fail' }); return; }
        if (!d.ok) { beacon({ err: 'sign:' + (d.error || 'unknown') }); return; }
        beacon({ probe: 'config_called' });
        var readySeen = false;
        setTimeout(function () { if (!readySeen) beacon({ probe: 'config_timeout' }); }, 10000);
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
          beacon({ probe: 'ready' }); readySeen = true;
          var img = document.querySelector('.md-content img[src$=".jpg"], .md-content img[src$=".jpeg"], .md-content img[src$=".png"], article img[src$=".jpg"], article img[src$=".png"]');
          var imgUrl = 'https://kayakpedia.cn/assets/logo-share.jpg';
          if (img && img.getAttribute('src')) {
            imgUrl = new URL(img.getAttribute('src'), location.href).href;
          }
          var descMeta = document.querySelector('meta[property="og:description"], meta[name="description"]');
          var link = location.href.split('#')[0];
          var title = '诊断A-1205 ' + (document.title.replace(/ - 皮划艇知识库$/, '') || '皮划艇知识库');
          var shareData = {
            title: title,
            desc: (descMeta && descMeta.content) || '皮划艇历史与经验档案——新手入门、划行日志、船型谱系',
            link: link,
            imgUrl: imgUrl
          };
          // 新接口(1.6): v9诊断期成功/失败均回传(收案后恢复成功静默)
          wx.updateAppMessageShareData({
            title: shareData.title,
            desc: shareData.desc,
            link: shareData.link,
            imgUrl: shareData.imgUrl,
            success: function () { beacon({ probe: 'appshare_set:success' }); },
            fail: function (res) { beacon({ err: 'appshare:fail:' + ((res && res.errMsg) || '') }); }
          });
          wx.updateTimelineShareData({
            title: title, link: link, imgUrl: imgUrl,
            success: function () { beacon({ probe: 'timeline_set:success' }); },
            fail: function (res) { beacon({ err: 'timeline:fail:' + ((res && res.errMsg) || '') }); }
          });
          // 旧接口双挂兜底(注册不生效的客户端由旧接口接管)
          if (wx.onMenuShareAppMessage) wx.onMenuShareAppMessage(shareData);
          if (wx.onMenuShareTimeline) wx.onMenuShareTimeline({ title: title, link: link, imgUrl: imgUrl });
          beacon({ probe: 'oldmenu_set:ok' });
        });
        wx.error(function (e) { beacon({ err: 'config:' + ((e && e.errMsg) || '') }); });
      })
      .catch(function () { beacon({ err: 'fetch fail' }); });
  };
  document.head.appendChild(s);
})();
