/* SINOSHOP AI 老师 · 语音输入与听读模块 V1.0（灰度区：ou 学院区）
 *
 * 隐私红线（硬编码在代码里，不可由页面参数关闭）：
 *   1. 语音输入默认关闭。仅当 <body data-ai-voice="allow"> 时才可能启用；
 *      沙盒任务页等涉密页面一律 data-ai-voice="deny" 或不写该属性，均拒绝。
 *   2. 语音识别使用浏览器内置引擎（Web Speech API）。本模块不做任何上传、
 *      不引入第三方 SDK、不向任何服务器发送数据；音频是否经浏览器厂商服务器
 *      解析由浏览器自身决定，因此只在 C 级公开页开放，并在界面上明示。
 *   3. 听读使用浏览器本地 speechSynthesis 引擎，只朗读页面文本，不录音、不上传。
 *   4. 页面内容净化只发生在渲染层，原始数据与溯源元数据留在后台与源文件。
 */
(function () {
  'use strict';

  var doc = document;
  var body = doc.body;
  if (!body) return;

  var MODE = (body.getAttribute('data-ai-voice') || 'deny').toLowerCase();
  var SCOPE = body.getAttribute('data-ai-voice-scope') || '';
  var INPUT_ALLOWED = MODE === 'allow';

  var SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;
  var synth = window.speechSynthesis || null;

  function pageLang() {
    var html = doc.documentElement;
    var l = html.getAttribute('data-lang') || html.getAttribute('lang') || 'zh-CN';
    return (l || '').toLowerCase().indexOf('en') === 0 ? 'en-US' : 'zh-CN';
  }

  function isCJK(text) {
    var cjk = (text.match(/[\u4e00-\u9fff]/g) || []).length;
    var latin = (text.match(/[A-Za-z]/g) || []).length;
    return cjk > 0 && cjk * 3 >= latin;
  }

  function voiceFor(lang) {
    if (!synth) return null;
    var voices = synth.getVoices() || [];
    for (var i = 0; i < voices.length; i++) {
      if (voices[i].lang && voices[i].lang.toLowerCase().indexOf(lang.toLowerCase()) === 0) return voices[i];
    }
    return null;
  }

  /* ── 听读控制 ───────────────────────────────────────────── */
  var tts = {
    current: null,
    playing: false,
    paused: false,
    listeners: [],
    speak: function (text, opts) {
      if (!synth) return false;
      var clean = String(text || '').replace(/\s+/g, ' ').trim();
      if (!clean) return false;
      try { synth.cancel(); } catch (e) {}
      var u = new SpeechSynthesisUtterance(clean);
      var lang = (opts && opts.lang) || (isCJK(clean) ? 'zh-CN' : 'en-US');
      u.lang = lang;
      var v = voiceFor(lang);
      if (v) u.voice = v;
      u.rate = (opts && opts.rate) || 1;
      u.onend = function () { tts.playing = false; tts.paused = false; tts.current = null; tts.emit(); };
      u.onerror = function () { tts.playing = false; tts.paused = false; tts.current = null; tts.emit(); };
      tts.current = u;
      tts.playing = true;
      tts.paused = false;
      synth.speak(u);
      tts.emit();
      return true;
    },
    pause: function () {
      if (!synth || !tts.playing) return false;
      try { synth.pause(); tts.paused = true; } catch (e) { return false; }
      tts.emit();
      return true;
    },
    resume: function () {
      if (!synth || !tts.paused) return false;
      try { synth.resume(); tts.paused = false; } catch (e) { return false; }
      tts.emit();
      return true;
    },
    stop: function () {
      if (!synth) return false;
      try { synth.cancel(); } catch (e) {}
      tts.playing = false;
      tts.paused = false;
      tts.current = null;
      tts.emit();
      return true;
    },
    on: function (fn) { tts.listeners.push(fn); },
    emit: function () {
      for (var i = 0; i < tts.listeners.length; i++) {
        try { tts.listeners[i](tts.playing, tts.paused); } catch (e) {}
      }
    }
  };

  window.SinoAITutor = {
    read: tts.speak,
    pause: tts.pause,
    resume: tts.resume,
    stop: tts.stop,
    mode: MODE,
    scope: SCOPE,
    attachTts: function (root) { attachScopedTts(root || doc); }
  };

  /* ── 听读按钮组（播放 / 暂停 / 停止） ───────────────────── */
  function buildTtsGroup(getText, labelZh, labelEn) {
    var box = doc.createElement('span');
    box.className = 'ai-tts';
    box.setAttribute('role', 'group');
    box.setAttribute('aria-label', 'Read aloud / 语音听读');

    var play = doc.createElement('button');
    play.type = 'button';
    play.className = 'ai-tts-btn';
    play.textContent = '▶ 播放';
    play.setAttribute('aria-label', 'Play / 播放');

    var pause = doc.createElement('button');
    pause.type = 'button';
    pause.className = 'ai-tts-btn';
    pause.textContent = '⏸ 暂停';
    pause.setAttribute('aria-label', 'Pause / 暂停');

    var stop = doc.createElement('button');
    stop.type = 'button';
    stop.className = 'ai-tts-btn';
    stop.textContent = '⏹ 停止';
    stop.setAttribute('aria-label', 'Stop / 停止');

    var state = doc.createElement('span');
    state.className = 'ai-tts-state';

    play.addEventListener('click', function () {
      if (!synth) { state.textContent = '听读不可用 / TTS unavailable'; return; }
      var text = getText();
      if (!tts.playing || tts.paused) {
        if (tts.paused) tts.resume();
        else tts.speak(text);
      } else {
        tts.pause();
      }
    });
    pause.addEventListener('click', function () { tts.pause(); });
    stop.addEventListener('click', function () { tts.stop(); });

    tts.on(function (playing, paused) {
      state.textContent = playing ? (paused ? '已暂停 / Paused' : '朗读中 / Reading') : '';
    });

    box.appendChild(play);
    box.appendChild(pause);
    box.appendChild(stop);
    box.appendChild(state);
    box.setAttribute('data-label-zh', labelZh || '语音听读');
    box.setAttribute('data-label-en', labelEn || 'Read aloud');
    return box;
  }

  /* ── 语音输入（白名单门禁内） ───────────────────────────── */
  var recognition = null;
  var listening = false;

  var mics = [];
  function micLabel() {
    return pageLang() === 'en-US' ? 'Voice' : '语音';
  }

  function attachMic(field) {
    if (!INPUT_ALLOWED) return;
    if (!SR) {
      var warn = doc.createElement('span');
      warn.className = 'ai-mic ai-mic-off';
      warn.textContent = pageLang() === 'en-US' ? 'Voice unavailable' : '语音不可用';
      warn.setAttribute('title', '当前浏览器不支持语音识别 / Speech recognition unavailable in this browser');
      if (field.parentNode) field.parentNode.insertBefore(warn, field.nextSibling);
      return;
    }
    var btn = doc.createElement('button');
    btn.type = 'button';
    btn.className = 'ai-mic';
    btn.textContent = micLabel();
    btn.setAttribute('aria-label', 'Voice input / 语音输入');
    btn.setAttribute('title', '语音输入：点击开始或结束。识别由浏览器内置引擎完成，可能经浏览器厂商服务器解析；涉密页面不提供此功能。');
    mics.push(btn);

    var status = doc.createElement('span');
    status.className = 'ai-mic-state';

    btn.addEventListener('click', function () {
      if (listening) { try { recognition.stop(); } catch (e) {} return; }
      try {
        recognition = new SR();
      } catch (e) {
        status.textContent = '语音不可用';
        return;
      }
      recognition.lang = pageLang();
      recognition.interimResults = false;
      recognition.continuous = false;
      recognition.onresult = function (ev) {
        var txt = '';
        for (var i = 0; i < ev.results.length; i++) txt += ev.results[i][0].transcript;
        if (!txt) return;
        var v = field.value ? field.value + ' ' : '';
        field.value = v + txt.trim();
        field.dispatchEvent(new Event('input', { bubbles: true }));
      };
      recognition.onerror = function () { status.textContent = '识别未完成'; };
      recognition.onend = function () {
        listening = false;
        btn.classList.remove('ai-mic-on');
        status.textContent = '';
      };
      try {
        recognition.start();
        listening = true;
        btn.classList.add('ai-mic-on');
        status.textContent = recognition.lang === 'zh-CN' ? '正在听…' : 'Listening…';
      } catch (e) {
        status.textContent = '无法启动语音识别';
      }
    });

    var wrap = doc.createElement('span');
    wrap.className = 'ai-mic-wrap';
    wrap.appendChild(btn);
    wrap.appendChild(status);
    if (field.parentNode) field.parentNode.insertBefore(wrap, field.nextSibling);
  }

  function attachScopedTts(root) {
    var scoped = (root || doc).querySelectorAll('[data-ai-tts="answer"]');
    for (var j = 0; j < scoped.length; j++) {
      var node = scoped[j];
      if (node.getAttribute('data-ai-tts-ready') === '1') continue;
      node.setAttribute('data-ai-tts-ready', '1');
      var target = doc.querySelector(node.getAttribute('data-ai-tts-target') || '');
      var getText = function () { return target ? target.innerText : ''; };
      node.appendChild(buildTtsGroup(getText));
    }
  }

  /* ── 自动挂载 ───────────────────────────────────────────── */
  function mount() {
    if (INPUT_ALLOWED) {
      var scopeSel = SCOPE ? '[data-ai-scope="' + SCOPE + '"] ' : '';
      var fields = doc.querySelectorAll(
        (scopeSel || '') + 'input:not([type]), input[type="text"], input[type="search"], input[type="url"], input[type="email"], input[type="tel"], textarea:not([readonly])'
      );
      for (var i = 0; i < fields.length; i++) {
        if (fields[i].getAttribute('data-ai-voice') === 'off') continue;
        attachMic(fields[i]);
      }
    }

    var pageToolbar = doc.querySelector('[data-ai-tts="page"]');
    if (pageToolbar && !pageToolbar.querySelector('.ai-tts')) {
      var main = doc.querySelector('main') || doc.body;
      pageToolbar.appendChild(buildTtsGroup(function () { return main.innerText || ''; }));
    }

    attachScopedTts(doc);
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', mount);
  else mount();

  if (synth && typeof synth.onvoiceschanged !== 'undefined') {
    synth.onvoiceschanged = function () { try { synth.getVoices(); } catch (e) {} };
  }

  if (window.MutationObserver) {
    try {
      new MutationObserver(function () {
        var label = micLabel();
        for (var i = 0; i < mics.length; i++) {
          if (!mics[i].classList.contains('ai-mic-on')) mics[i].textContent = label;
        }
      }).observe(doc.documentElement, { attributes: true, attributeFilter: ['data-lang', 'lang'] });
    } catch (e) {}
  }
})();
