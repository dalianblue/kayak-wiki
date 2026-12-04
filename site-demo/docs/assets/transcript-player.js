/* transcript-player.js — 影片译注页通用版(1204重构): 站内B站播放器+译文时间戳联动
 * v3: 多片支持——从页面 iframe src 提取 bvid, 译文链接按同 bvid 匹配(1987页/现代格陵兰页共用)
 * 版权口径不变=iframe引用B站搬运, 影像本体仍不转载; 渐进增强, JS失效时译文链接跳B站原页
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
    var frame = document.querySelector('.video-embed iframe');
    if (!frame) return;
    var m = (frame.getAttribute('src') || '').match(/bvid=([A-Za-z0-9]+)/);
    if (!m) return;
    var bvid = m[1];
    injectStyle();
    var base = 'https://player.bilibili.com/player.html?bvid=' + bvid + '&page=1&high_quality=1&danmaku=0';
    document.querySelectorAll('.md-content a[href*="bilibili.com/video/' + bvid + '"], article a[href*="bilibili.com/video/' + bvid + '"]')
      .forEach(function (a) {
        var t = a.href.match(/[?&]t=(\d+)/);
        if (!t) return;  // 无时间戳(搬运主页)→保持跳转, 不做块化
        a.classList.add('tline');
        var sec = parseInt(t[1], 10);
        a.dataset.ts = Math.floor(sec / 60) + ':' + ('0' + (sec % 60)).slice(-2);
        a.addEventListener('click', function (ev) {
          ev.preventDefault();
          frame.src = base + '&autoplay=1&t=' + t[1];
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
