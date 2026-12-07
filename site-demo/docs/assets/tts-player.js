(function () {
  'use strict';

  var button = document.getElementById('tts-btn');
  if (!button) {
    return;
  }

  var audio = document.getElementById('tts-audio');
  var failed = false;
  var ended = false;

  function setLabel(label) {
    if (!failed) {
      button.textContent = label;
      button.setAttribute('aria-label', label);
    }
  }

  function unavailable() {
    if (failed) {
      return;
    }
    failed = true;
    button.textContent = '音频暂缺';
    button.setAttribute('aria-label', '音频暂缺');
    button.disabled = true;
    button.removeEventListener('click', toggle);
    if (audio) {
      audio.removeEventListener('error', unavailable);
    }
  }

  function toggle() {
    try {
      if (audio.paused) {
        if (ended) {
          audio.currentTime = 0;
        }
        var playback = audio.play();
        if (playback && typeof playback.catch === 'function') {
          playback.catch(function (error) {
            // pause() 打断 play() 抛 AbortError 属正常路径(审查055须修③), 非故障
            if (error && error.name === 'AbortError') {
              return;
            }
            unavailable();
          });
        }
      } else {
        audio.pause();
      }
    } catch (error) {
      unavailable();
    }
  }

  if (!audio) {
    unavailable();
    return;
  }

  audio.addEventListener('play', function () {
    ended = false;
    setLabel('❚❚ 暂停');
  });
  audio.addEventListener('pause', function () {
    setLabel(ended || audio.ended ? '▶ 听全文' : '▶ 继续听');
  });
  audio.addEventListener('ended', function () {
    ended = true;
    setLabel('▶ 听全文');
  });
  audio.addEventListener('error', unavailable, { once: true });
  button.addEventListener('click', toggle);
}());
