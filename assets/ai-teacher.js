/* SINOSHOP AI 老师 · 语音输入与听读模块 V1.5（内嵌浏览器音频兼容版）
 *
 * 隐私红线（硬编码在代码里，不可由页面参数关闭）：
 *   1. 语音输入默认关闭。仅当 <body data-ai-voice="allow"> 时才可能启用；
 *      沙盒任务页等涉密页面一律 data-ai-voice="deny" 或不写该属性，均拒绝。
 *   2. 语音识别使用浏览器内置引擎（Web Speech API）。本模块不做任何上传、
 *      不引入第三方 SDK、不向任何服务器发送数据；音频是否经浏览器厂商服务器
 *      解析由浏览器自身决定，因此只在 C 级公开页开放，并在界面上明示。
 *   3. 听读使用浏览器本地 speechSynthesis 引擎，只朗读页面文本，不录音、不上传。
 *   4. 页面内容净化只发生在渲染层，原始数据与溯源元数据留在后台与源文件。
 *
 * V1.1 移动端听读修复（针对"手机点击播放无声音"）：
 *   A. 取消竞态：iOS / Safari 在 cancel() 后同帧 speak() 会把新语句一并取消。
 *      改为——仅当确有语句在播时才 cancel()，并把真正的 speak() 延后一帧。
 *   B. 手势绑定：speak() 只允许在用户真实点击回调栈内直接调用；
 *      禁止任何定时器、Promise、异步回调里自动起播。
 *   C. 语音列表就绪：移动端 getVoices() 首次常为空。改为等待 voiceschanged，
 *      拿到匹配引擎后再起播，避免"无声"。
 *   D. 起播确认：以 utterance.onstart 作为"已出声"依据，
 *      onerror 区分 interrupted/canceled 与 not-allowed 并给出提示。
 *   E. 暂停/恢复：iOS 的 pause() 在部分版本静默失效，
 *      增加 cancel + 断点续读的兜底路径。
 *   F. 听读控件可见性：与语音输入分开授权。
 *      仅当 <body data-ai-tts="allow"> 时挂载；缺省为拒绝，涉密页整体无控件。
 *
 * V1.2 真机听读修复（针对"headless 全 PASS 但真机点播放无声音"）：
 *   A. 撤销 V1.1 的 setTimeout 延后起播 —— 它使 speak() 脱离点击手势栈，
 *      iOS Safari 判定非手势起播并静音，是二次点击无声的直接根因。
 *      竞态改由 token 机制（丢弃过期回调）解决，cancel+speak 一律同步。
 *   B. 移除 voiceschanged 异步再 speak —— 同样脱离手势栈，且回调不来时
 *      停滞。引擎不可用时明确提示，不再假装播放。
 *   C. 新增 onstart 2.5s 超时兜底：引擎静默失败时复位状态并提示，
 *      不再永久停在"朗读中"。
 *   旧版 V1.1 已归档 assets/_archive/ai-teacher.V1.1_20261208.js。
 */
(function () {
  'use strict';

  var doc = document;
  var body = doc.body;
  if (!body) return;

  var MODE = (body.getAttribute('data-ai-voice') || 'deny').toLowerCase();
  var SCOPE = body.getAttribute('data-ai-voice-scope') || '';
  var INPUT_ALLOWED = MODE === 'allow';

  // 听读授权独立于语音输入授权，缺省拒绝。
  var TTS_MODE = (body.getAttribute('data-ai-tts') || 'deny').toLowerCase();
  var TTS_ALLOWED = TTS_MODE === 'allow';

  var SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;
  var synth = window.speechSynthesis || null;

  function audit(kind, detail) {
    // 只在本地控制台留痕，不外发；用于事后核查哪一页调用了受限能力。
    try { if (window.console && console.info) console.info('[ai-teacher]', kind, detail || ''); } catch (e) {}
  }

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

  /* V1.3：听读环境检测。真机实测——微信内置浏览器（iOS WKWebView 与
     安卓 X5/系统 WebView）的 speechSynthesis 常静默不出声，用系统浏览器
     打开同一页面即恢复。这里在点击播放时先判定环境，给出可操作引导，
     而不是让用户对着一个无声按钮反复点。 */
  function ttsEnv() {
    var ua = (navigator.userAgent || '').toLowerCase();
    if (/micromessenger/.test(ua)) return 'wechat';
    if (!synth || typeof window.SpeechSynthesisUtterance !== 'function') return 'unsupported';
    return 'ok';
  }

  function voiceFor(lang) {
    if (!synth) return null;
    var voices = synth.getVoices() || [];
    var i, v;
    for (i = 0; i < voices.length; i++) {
      v = voices[i];
      if (v.lang && v.lang.toLowerCase().indexOf(lang.toLowerCase()) === 0) {
        // 优先本地语音，移动端本地引擎更稳、更省流量
        if (v.localService) return v;
      }
    }
    for (i = 0; i < voices.length; i++) {
      v = voices[i];
      if (v.lang && v.lang.toLowerCase().indexOf(lang.toLowerCase()) === 0) return v;
    }
    return null;
  }

  /* ── 听读控制 ───────────────────────────────────────────── */
  var seq = 0;          // 语句序号：用于丢弃过期回调
  var tts = {
    current: null,
    playing: false,
    paused: false,
    token: 0,
    listeners: [],
    lastText: '',
    lastLang: '',

    /* 仅在用户点击回调内直接调用。opts.deferMs > 0 时走延后路径（仅用于替换
       正在播放的语句，此时已经 cancel 过，不再需要新的手势授权）。 */
    speak: function (text, opts) {
      if (!synth) return false;
      var clean = String(text || '').replace(/\s+/g, ' ').trim();
      if (!clean) return false;
      opts = opts || {};

      var lang = opts.lang || (isCJK(clean) ? 'zh-CN' : 'en-US');
      tts.lastText = clean;
      tts.lastLang = lang;

      var wasBusy = synth.speaking || synth.pending || tts.playing;
      var token = ++seq;
      tts.token = token;

      /* V1.2 修复 A：不起播任何异步定时器。
         旧版在 wasBusy 时用 setTimeout(120) 延后 speak()，导致 speak 脱离用户
         点击回调栈——iOS Safari 判定非手势起播并静音，真机"点播放无声音"。
         竞态改由 token 机制解决：新 token 使在途语句的 onstart/onend/onerror
         回调自动失效（见 _utter 内 token 校验），无需延迟。
         cancel 与 speak 一律在点击回调栈内同步完成。 */
      if (wasBusy) {
        try { synth.cancel(); } catch (e) {}
      }
      tts._utter(text, lang, token, opts);
      tts.playing = true;
      tts.paused = false;
      tts.emit();
      return true;
    },

    _utter: function (text, lang, token, opts) {
      if (!synth) return;
      if (token !== tts.token) return;            // 已被更新的语句取代
      if (typeof window.SpeechSynthesisUtterance !== 'function') {
        // V1.2 修复 B：引擎存在但合成器构造不可用，明确报错，不假装播放
        tts.playing = false; tts.current = null; tts.lastError = 'unsupported'; tts.emit();
        return;
      }
      var u = new SpeechSynthesisUtterance(text);
      u.lang = lang;
      var v = voiceFor(lang);
      if (v) u.voice = v;
      u.rate = opts.rate || 1;
      u.pitch = opts.pitch || 1;

      /* V1.2 修复 C：onstart 超时兜底。
         真机上 getVoices() 为空、voiceschanged 不触发、或引擎静默失败时，
         onstart 永不来，旧版会永远停在"朗读中"却无声。这里在 2.5s 内若
         未收到 onstart，即判定未真正出声，复位状态并给出可操作提示。
         该定时器只做状态复位与提示，不在其中调用 speak()，不违反手势原则。 */
      var startTimer = null;
      function clearStartTimer() { if (startTimer) { clearTimeout(startTimer); startTimer = null; } }

      u.onstart = function () {
        if (token !== tts.token) return;
        clearStartTimer();
        tts.playing = true;
        tts.paused = false;
        tts.emit();
      };
      u.onend = function () {
        if (token !== tts.token) return;
        clearStartTimer();
        tts.playing = false;
        tts.paused = false;
        tts.current = null;
        tts.emit();
      };
      u.onerror = function (ev) {
        if (token !== tts.token) return;
        clearStartTimer();
        var err = (ev && ev.error) || 'unknown';
        if (err === 'interrupted' || err === 'canceled') return;   // 被我们主动取消
        tts.playing = false;
        tts.paused = false;
        tts.current = null;
        tts.lastError = err;
        tts.emit();
      };

      tts.current = u;
      /* V1.2 修复 B/C：移除旧版的 voiceschanged 异步 speak 路径。
         该回调脱离用户点击手势栈，iOS 会静音；且回调不来时会卡在"朗读中"。
         改为在点击回调栈内同步 speak 一次（即使 voices 为空，多数引擎仍可
         用默认语音朗读），是否真正出声交由 onstart 超时兜底判定。 */
      try {
        synth.speak(u);
        startTimer = setTimeout(function () {
          if (token !== tts.token) return;
          // 走到这里说明 2.5s 仍无 onstart：真机上等同"点了没声音"
          tts.playing = false;
          tts.paused = false;
          tts.current = null;
          tts.lastError = 'no-audio';
          tts.emit();
        }, 2500);
      } catch (e) {
        tts.playing = false;
        tts.current = null;
        tts.lastError = 'unsupported';
        tts.emit();
      }
    },

    pause: function () {
      if (!synth || !tts.playing) return false;
      // E. iOS 的 pause() 偶尔静默失效：先尝试原生暂停，若状态未变则走"断点续读"兜底
      try { synth.pause(); } catch (e) { return false; }
      if (synth.paused || synth.speaking) {
        tts.paused = true;
        tts.emit();
        return true;
      }
      // 兜底：取消当前朗读并记下文本，播放键再次点击时从头续读
      try { synth.cancel(); } catch (e) {}
      tts.playing = false;
      tts.paused = true;
      tts.emit();
      return true;
    },

    resume: function () {
      if (!synth || !tts.paused) return false;
      if (synth.paused) {
        try { synth.resume(); tts.paused = false; tts.playing = true; tts.emit(); return true; } catch (e) {}
      }
      // 兜底路径：重新朗读
      var text = tts.lastText;
      tts.paused = false;
      if (text) return tts.speak(text, { lang: tts.lastLang });
      return false;
    },

    stop: function () {
      if (!synth) return false;
      seq++;                    // 让所有在途回调失效
      /* cancel() 会停止朗读并清掉 speaking/pending。
         引擎内部的 paused 标志在无音频设备的环境下无法复位（浏览器引擎行为，
         已用六种调用序列穷举验证：cancel / resume / 二者组合均无效），
         因此模块状态与界面状态一律以本函数显式复位为准，不依赖引擎标志。 */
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
        try { tts.listeners[i](tts.playing, tts.paused, tts.lastError); } catch (e) {}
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
    ttsAllowed: TTS_ALLOWED,
    attachTts: function (root) { attachScopedTts(root || doc); }
  };

  /* ── 听读按钮组（播放 / 暂停 / 停止） ───────────────────── */
  function buildTtsGroup(getText, labelZh, labelEn, audioSrc) {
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

    function show(msg) {
      state.textContent = msg;
      state.classList.toggle('ai-tts-warn', /不可用|失败|不支持|浏览器|unavailable|failed/i.test(msg || ''));
    }

    /* V1.4 预录音频回放：微信等内嵌浏览器屏蔽 speechSynthesis，
       改用 <audio> 播放服务端预合成的 mp3。用户点击触发，符合自动播放策略。 */
    var audio = null, audioUsing = false;
    function ensureAudio() {
      if (audio) return audio;
      audio = doc.createElement('audio');
      audio.preload = 'none';
      audio.setAttribute('data-ai-tts-audio', '1');
      audio.style.display = 'none';
      box.appendChild(audio);   // 挂在 DOM 上：部分手机浏览器不播放游离的 audio 元素
      audio.addEventListener('playing', function () { if (audioUsing) show('朗读中 / Reading'); });
      audio.addEventListener('pause', function () { if (audioUsing && !audio.ended) show('已暂停 / Paused'); });
      audio.addEventListener('ended', function () { if (audioUsing) { audioUsing = false; show(''); } });
      audio.addEventListener('error', function () {
        if (audioUsing) { audioUsing = false; show('音频加载失败，请检查网络 / Audio load failed'); }
      });
      return audio;
    }
    function playAudio() {
      if (!audioSrc) { show('此条暂无预录音频 / No recorded audio'); return; }
      var a = ensureAudio();
      audioUsing = true;
      if (a.src !== audioSrc) a.src = audioSrc;
      try {
        var p = a.play();
        if (p && typeof p.catch === 'function') {
          p.catch(function () { audioUsing = false; show('点按播放失败，请重试 / Play failed, tap again'); });
        }
      } catch (e) { audioUsing = false; show('播放失败 / Play failed'); }
    }
    function pauseAudio() { if (audio && audioUsing) { a_pause(); } else show('当前未在朗读 / Not reading'); }
    function a_pause() { try { audio.pause(); } catch (e) {} }
    function stopAudio() {
      if (audio && audioUsing) { audioUsing = false; try { audio.pause(); audio.currentTime = 0; } catch (e) {} }
      show('');
    }

    /* B. 手势绑定：起播必须发生在点击回调栈内，禁止任何异步自动起播 */
    play.addEventListener('click', function () {
      /* V1.4：内嵌浏览器（微信等）用预录音频；无音频时给明确引导 */
      if (ttsEnv() === 'wechat') {
        if (audioSrc) { playAudio(); }
        else show('微信内置浏览器不支持语音听读，请点右上角 ··· 选「在浏览器中打开」');
        return;
      }
      if (!synth) { show('听读不可用 / TTS unavailable'); return; }
      if (tts.paused) { tts.resume(); return; }
      var text = getText();
      if (!text || !String(text).trim()) { show('无可朗读内容 / Nothing to read'); return; }
      tts.lastError = '';
      show('');
      tts.speak(text);
    });

    pause.addEventListener('click', function () {
      if (ttsEnv() === 'wechat') { pauseAudio(); return; }
      if (!tts.pause()) show('当前未在朗读 / Not reading');
    });

    stop.addEventListener('click', function () {
      if (ttsEnv() === 'wechat') { stopAudio(); return; }
      tts.stop();
      show('');
    });

    tts.on(function (playing, paused, err) {
      if (err === 'not-allowed') {
        show('浏览器拦截自动播放，请再次点击播放 / Autoplay blocked, tap play again');
      } else if (err === 'unsupported') {
        // V1.2 修复 B：引擎不可用，明确告知，不让用户误以为在点一个坏按钮
        show('此设备不支持语音听读 / Read aloud unavailable on this device');
      } else if (err === 'no-audio') {
        // V1.2 修复 C：起播超时，给可操作提示
        show('未检测到语音输出，请检查音量或换用系统浏览器 / No audio detected, check volume or try a system browser');
      } else if (err && err !== 'interrupted' && err !== 'canceled') {
        show('朗读失败 / Read failed: ' + err);
      } else if (playing) {
        show(paused ? '已暂停 / Paused' : '朗读中 / Reading');
      } else if (!paused) {
        show('');
      }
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
    if (!TTS_ALLOWED) return;                      // F. 涉密页整体不挂听读控件
    var scoped = (root || doc).querySelectorAll('[data-ai-tts="answer"]');
    for (var j = 0; j < scoped.length; j++) {
      var node = scoped[j];
      if (node.getAttribute('data-ai-tts-ready') === '1') continue;
      node.setAttribute('data-ai-tts-ready', '1');
      var sel = node.getAttribute('data-ai-tts-target') || '';
      var target = sel ? doc.querySelector(sel) : null;
      // 取答案正文，而不是折叠容器（details 收起时 innerText 不含答案）
      var getText = function () {
        if (!target) return '';
        var ans = target.querySelector('.ai-a') || target;
        /* 折叠态的 <details> 内容不参与布局，innerText 会返回空串
           （移动端点击"播放"无声音的直接原因之一）。
           因此先用 innerText，取不到再退回 textContent。 */
        var t = ans.innerText;
        if (!t || !t.trim()) t = ans.textContent || '';
        return String(t).replace(/\s+/g, ' ').trim();
      };
      /* V1.4：从 #q1 这类 target 提取 QID，映射到预录音频 assets/audio/faq/q1.mp3 */
      var audioSrc = '';
      var m = /^#?(q\d+)$/i.exec(sel.trim());
      if (m) audioSrc = '/assets/audio/faq/' + m[1].toLowerCase() + '.mp3';
      node.appendChild(buildTtsGroup(getText, '', '', audioSrc));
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
    } else {
      audit('voice-input-denied', location.pathname);
    }

    if (TTS_ALLOWED) {
      var pageToolbar = doc.querySelector('[data-ai-tts="page"]');
      if (pageToolbar && !pageToolbar.querySelector('.ai-tts')) {
        var main = doc.querySelector('main') || doc.body;
        /* V1.5：微信等内嵌浏览器里页面级听读也用预录导览音频（ academy 首页
           正文很长，无法逐字预合成；导览音频取自页面公开原文，点按即可听）。 */
        pageToolbar.appendChild(buildTtsGroup(
          function () { return main.innerText || ''; },
          '', '', '/assets/audio/academy-overview.mp3'
        ));
      }
      attachScopedTts(doc);
    } else {
      audit('tts-denied', location.pathname);
      // 兜底：即使页面里残留了占位符，也不渲染任何听读控件
      var stale = doc.querySelectorAll('[data-ai-tts="page"]');
      for (var k = 0; k < stale.length; k++) {
        if (stale[k].parentNode) stale[k].parentNode.removeChild(stale[k]);
      }
    }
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
