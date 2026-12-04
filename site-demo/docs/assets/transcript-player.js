/* transcript-player.js — 1987影片译注页专用: 站内B站播放器+译文时间戳联动
 * (1204施主拍板A增强版; 版权口径不变=iframe引用B站搬运, 影像本体仍不转载)
 * 依赖: 页面存在 #kayak-video iframe; 渐进增强——JS失效时译文链接保持跳B站原页
 * 样式自注入, 不依赖 custom.css(避免全站css bump)
 */
(function () {
  function injectStyle() {
    var st = document.createElement('style');
    st.textContent =
      '.video-embed{aspect-ratio:16/9;margin:1.2em 0 0.6em;border-radius:6px;overflow:hidden;background:#000}' +
      '.video-embed iframe{width:100%;height:100%;border:0;display:block}' +
      '.video-hint{margin:0 0 1.2em;color:var(--md-default-fg-color--light);font-size:0.85em}';
    document.head.appendChild(st);
  }
  function init() {
    var frame = document.getElementById('kayak-video');
    if (!frame) return;
    injectStyle();
    var base = 'https://player.bilibili.com/player.html?bvid=BV1rM4y1Y734&page=1&high_quality=1&danmaku=0';
    document.querySelectorAll('.md-content a[href*="bilibili.com/video/BV1rM4y1Y734"], article a[href*="bilibili.com/video/BV1rM4y1Y734"]')
      .forEach(function (a) {
        a.addEventListener('click', function (ev) {
          var m = a.href.match(/[?&]t=(\d+)/);
          if (!m) return;  // 无时间戳(搬运主页)→保持跳转
          ev.preventDefault();
          frame.src = base + '&autoplay=1&t=' + m[1];
          frame.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
      });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
