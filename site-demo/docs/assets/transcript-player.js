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
      '.video-hint{margin:0 0 1.2em;color:var(--md-default-fg-color--light);font-size:0.85em}' +
      '.tline{display:block;padding:0.45em 0.65em;margin:0 0 0.3em;border-left:3px solid transparent;border-radius:4px;line-height:1.6;color:inherit;transition:background-color 0.15s ease,border-color 0.15s ease}' +
      '.tline:hover{background:var(--md-default-fg-color--lightest,rgba(0,0,0,0.04));border-left-color:var(--md-primary-fg-color)}' +
      '.tline::before{content:attr(data-ts);display:inline-block;font-family:var(--md-code-font-family,_),monospace;font-size:0.75em;color:var(--md-default-fg-color--light);margin-right:0.6em;padding:0.05em 0.4em;background:var(--md-default-fg-color--lightest,rgba(0,0,0,0.05));border-radius:3px;vertical-align:0.05em}';
    document.head.appendChild(st);
  }
  function init() {
    var frame = document.getElementById('kayak-video');
    if (!frame) return;
    injectStyle();
    var base = 'https://player.bilibili.com/player.html?bvid=BV1rM4y1Y734&page=1&high_quality=1&danmaku=0';
    document.querySelectorAll('.md-content a[href*="bilibili.com/video/BV1rM4y1Y734"], article a[href*="bilibili.com/video/BV1rM4y1Y734"]')
      .forEach(function (a) {
        var m = a.href.match(/[?&]t=(\d+)/);
        if (!m) return;  // 无时间戳(搬运主页)→保持跳转, 不做块化
        a.classList.add('tline');
        var sec = parseInt(m[1], 10);
        a.dataset.ts = Math.floor(sec / 60) + ':' + ('0' + (sec % 60)).slice(-2);
        a.addEventListener('click', function (ev) {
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
