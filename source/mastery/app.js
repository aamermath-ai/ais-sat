// ===== MAP Mastery: student app (join, mission control, the feed, level tests, placement, skill map) =====
const app = document.getElementById('mapp');
const API_URL = '@@STATS_URL@@';
let state = loadState();
const save = () => saveState(state);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fill = (str, n) => { if (n === undefined || str === undefined) return str || ''; const o = typeof n === 'object' ? n : { n }; return str.replace(/\{(\w+)\}/g, (m, k) => o[k] === undefined ? m : '<bdi dir="ltr">' + esc(o[k]) + '</bdi>'); };
function t(key, n) {
  let h = '<span class="en">' + fill(T.en[key], n) + '</span>';
  const L = state.lang;
  if (L !== 'off' && T[L] && T[L][key]) h += '<span class="tr" lang="' + L + '" dir="' + (RTL.includes(L) ? 'rtl' : 'ltr') + '">' + fill(T[L][key], n) + '</span>';
  return h;
}
const en = k => T.en[k] || k;
const tx = (s, d) => typeof katex === 'undefined' ? '<code>' + esc(s) + '</code>' : katex.renderToString(s, { throwOnError: false, displayMode: !!d });
const areaOf = k => AREAS.find(a => a.k === k);
const skillById = id => SKILLS.find(s => s.id === id);
const first = n => String(n || '').split(/\s+/)[0];
const LV = { none: ['Not started', '#8a93a6'], start: ['Started', '#d64541'], fam: ['Familiar', '#f5a623'], prof: ['Proficient', '#2ea043'], mast: ['Mastered', '#f5821f'] };

// ---------- language ----------
const langSel = document.getElementById('lang');
Object.entries(LANGS).forEach(([k, v]) => { const o = document.createElement('option'); o.value = k; o.textContent = v; langSel.appendChild(o); });
langSel.value = state.lang;
langSel.onchange = () => { state.lang = langSel.value; save(); rerender(); };
let rerender = () => home();
let curView = 'home';
function header() {
  document.querySelectorAll('[data-go]').forEach(a => a.setAttribute('aria-current', a.dataset.go === curView ? 'page' : 'false'));
  try { window.scrollTo({ top: 0 }); } catch (e) {}
}

// ---------- sounds (made in the browser, no files) ----------
let actx = null;
function beep(kind) {
  if (!state.sound) return;
  try {
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    const notes = { ok: [660, 880], combo: [660, 880, 1175], bad: [220, 180], level: [523, 659, 784, 1047], tap: [440] }[kind] || [440];
    notes.forEach((f, i) => {
      const o = actx.createOscillator(), g = actx.createGain(), t0 = actx.currentTime + i * 0.09;
      o.type = kind === 'bad' ? 'triangle' : 'sine'; o.frequency.value = f;
      g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(0.18, t0 + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.22);
      o.connect(g).connect(actx.destination); o.start(t0); o.stop(t0 + 0.25);
    });
  } catch (e) {}
  if (kind === 'ok' || kind === 'combo') try { navigator.vibrate && navigator.vibrate(12); } catch (e) {}
}
// ---------- voice (a human-style voice in the first seconds keeps attention) ----------
const plainText = k => String(T.en[k] || '').replace(/[{}]/g, '');
function say(text) {
  if (!state.voice || !('speechSynthesis' in window)) return;
  try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text); u.rate = 1.02; u.lang = 'en-US'; speechSynthesis.speak(u); } catch (e) {}
}
function hush() { try { speechSynthesis.cancel(); } catch (e) {} }

// ---------- the school server ----------
async function api(body) {
  const r = await fetch(API_URL, { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(body) });
  return r.json();
}
let syncing = false, syncMsg = '', syncTimer = 0;
function syncState() { return !state.me ? 'solo' : syncing ? 'saving' : state.queue.length ? 'waiting' : 'saved'; }
async function syncNow() {
  if (!state.me || !state.me.tok || syncing || !API_URL || API_URL.indexOf('@@') === 0) return;
  syncing = true; paintSync();
  const batch = state.queue.slice(0, 20);
  try {
    const r = await api({ a: 'map-sync', tok: state.me.tok, rounds: batch, state: packState(state) });
    if (r && r.ok) { state.queue = state.queue.slice(batch.length); state.me.saved = new Date().toISOString(); syncMsg = ''; save(); }
    else if (r && r.error === 'signin') { syncMsg = 'Please sign in to your class again.'; state.me.tok = ''; save(); }
    else throw new Error(r && r.error || 'no');
  } catch (e) { syncMsg = 'Offline: your work is kept on this device and will be saved to school automatically.'; clearTimeout(syncTimer); syncTimer = setTimeout(syncNow, 30000); }
  syncing = false; paintSync();
  if (state.queue.length && !syncMsg) syncNow();
}
function syncBadge() {
  const st = syncState(), when = state.me && state.me.saved ? new Date(state.me.saved).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : '';
  const txt = st === 'solo' ? 'Practising on this device only' : st === 'saving' ? 'Saving to school…' : st === 'waiting' ? (syncMsg || 'Waiting to save…') : 'Saved to school ✓' + (when ? ' ' + when : '');
  return '<span class="sync sync-' + st + '" id="syncBadge"><i></i>' + esc(txt) + '</span>';
}
function paintSync() { const el = document.getElementById('syncBadge'); if (el) el.outerHTML = syncBadge(); }
window.addEventListener('online', () => syncNow());
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') save(); });

// ---------- join a class ----------
function codeFromUrl() { const m = /[#?&]c=([A-Za-z0-9]{6})/.exec(location.hash + location.search); return m ? m[1].toUpperCase() : ''; }
function joinScreen(msg) {
  curView = 'home'; header(); rerender = () => joinScreen();
  const code = codeFromUrl();
  app.innerHTML = '<div class="hero"><div class="hero-k">MAP Growth Math 6+ · Grades 6–9</div><h2>Level up your MAP score, one skill at a time.</h2>' +
    '<p>Short rounds that adapt to you, a 30-second lesson before every new skill, and a level test to move up. Your teacher sees your progress.</p></div>' +
    '<div class="panel joinbox"><h3>Join your class</h3><div class="mx-small">Type the 6-letter class code from your teacher, or scan the QR code on the board.</div>' +
    '<div class="ansrow" style="margin-top:12px"><input class="mx-txt code-in" id="jcode" maxlength="6" autocomplete="off" autocapitalize="characters" placeholder="CODE" value="' + esc(code) + '"><button class="btn primary" id="jgo">Next →</button></div>' +
    '<div class="fb" id="jmsg"></div></div>' +
    '<button class="linkbtn" id="solo">Practise on my own (progress stays on this device)</button>';
  const go = () => joinCode(document.getElementById('jcode').value.trim().toUpperCase());
  document.getElementById('jgo').onclick = go;
  document.getElementById('jcode').addEventListener('keydown', e => { if (e.key === 'Enter') go(); });
  document.getElementById('solo').onclick = () => { state.solo = true; save(); home(); };
  if (msg) showMsg('jmsg', msg, 'bad');
  if (code && !msg) go();
}
function showMsg(id, html, kind) { const el = document.getElementById(id); if (el) { el.className = 'fb ' + (kind === 'ok' ? 'mx-ok' : kind === 'bad' ? 'bad' : 'info'); el.innerHTML = html; } }
async function joinCode(code) {
  if (!/^[A-Z0-9]{6}$/.test(code)) return showMsg('jmsg', 'The class code has 6 letters or numbers.', 'bad');
  showMsg('jmsg', 'Finding your class…');
  let r; try { r = await api({ a: 'map-join', c: code }); } catch (e) { return showMsg('jmsg', 'Could not reach the school server. Check the Wi-Fi and try again.', 'bad'); }
  if (!r || !r.ok) return showMsg('jmsg', esc(r && r.error || 'The school server needs the latest update (ask your teacher).'), 'bad');
  pickName(r);
}
function pickName(c) {
  rerender = () => pickName(c);
  app.innerHTML = '<div class="panel"><button class="backbtn" id="back">← Back</button><h3 style="margin-top:0">' + esc(c.cls) + ' <span class="mx-small">· ' + esc(c.teacher) + '</span></h3>' +
    '<div class="mx-small">Tap your name.</div><div class="names">' + c.names.map(n => '<button class="namebtn" data-n="' + esc(n) + '">' + esc(n) + '</button>').join('') + '</div></div>';
  document.getElementById('back').onclick = () => joinScreen();
  app.querySelectorAll('.namebtn').forEach(b => b.onclick = () => pinPad(c, b.dataset.n));
}
function pinPad(c, name) {
  let pin = '';
  rerender = () => pinPad(c, name);
  const draw = () => {
    app.innerHTML = '<div class="panel pinbox"><button class="backbtn" id="back">← Not me</button><h3 style="margin:0">Hi ' + esc(first(name)) + '!</h3><div class="mx-small">Type your 4-digit PIN from your PIN card.</div>' +
      '<div class="pindots">' + [0, 1, 2, 3].map(i => '<i class="' + (i < pin.length ? 'on' : '') + '"></i>').join('') + '</div>' +
      '<div class="pinpad">' + [1, 2, 3, 4, 5, 6, 7, 8, 9, '⌫', 0, '✓'].map(k => '<button data-k="' + k + '">' + k + '</button>').join('') + '</div><div class="fb" id="pmsg"></div></div>';
    document.getElementById('back').onclick = () => pickName(c);
    app.querySelectorAll('.pinpad button').forEach(b => b.onclick = () => key(String(b.dataset.k)));
  };
  const key = async k => {
    if (k === '⌫') pin = pin.slice(0, -1); else if (k === '✓') return submit(); else if (pin.length < 4) pin += k;
    draw(); if (pin.length === 4) submit();
  };
  const submit = async () => {
    showMsg('pmsg', 'Signing in…');
    let r; try { r = await api({ a: 'map-login', c: c.code, name, pin }); } catch (e) { return showMsg('pmsg', 'Could not reach the school server.', 'bad'); }
    if (!r || !r.ok) { pin = ''; draw(); return showMsg('pmsg', esc(r && r.error || 'Try again.'), 'bad'); }
    const keepQueue = state.me && state.me.sid === r.sid ? state.queue : [];
    if (!state.me || state.me.sid !== r.sid) { const lang = state.lang; state = newState(); state.lang = lang; }
    state.queue = keepQueue;
    state.me = { sid: r.sid, tok: r.tok, name: r.name, code: r.code, cls: r.cls, teacher: r.teacher, grade: r.grade, term: r.term, rit: r.rit };
    if (r.state) unpackState(state, r.state);
    placeFromRit(state, r.rit); save(); beep('level'); home();
  };
  document.addEventListener('keydown', function kb(e) { if (!document.querySelector('.pinpad')) return document.removeEventListener('keydown', kb); if (/^\d$/.test(e.key)) key(e.key); else if (e.key === 'Backspace') key('⌫'); });
  draw();
}

// ---------- mission control (home) ----------
function ring(pct, color, label) {
  const r = 30, c = 2 * Math.PI * r;
  return '<svg class="ring" viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="' + r + '" fill="none" stroke="var(--fill)" stroke-width="8"/><circle cx="36" cy="36" r="' + r + '" fill="none" stroke="' + color + '" stroke-width="8" stroke-linecap="round" stroke-dasharray="' + (c * pct / 100).toFixed(1) + ' ' + c.toFixed(1) + '" transform="rotate(-90 36 36)"/><text x="36" y="41" text-anchor="middle" font-size="15" font-weight="800" fill="currentColor">' + label + '</text></svg>';
}
function home() {
  curView = 'home'; header(); rerender = home; hush();
  if (location.hash === '#teacher') { try { history.replaceState(null, '', location.pathname); } catch (e) {} }
  if (!state.me && !state.solo) return joinScreen();
  const missing = AREAS.filter(A => areaBand(state, A.k) < 0);
  const sm = summary(state), me = state.me;
  let h = '<div class="mc-top panel"><div><div class="mx-small">' + (me ? esc(me.cls) + ' · ' + esc(me.teacher) : 'Practising on my own') + '</div><h2 class="mc-hi">Hi ' + esc(me ? first(me.name) : 'there') + ' 👋</h2>' + syncBadge() + '</div>' +
    '<div class="mc-stats"><div><b>' + sm.xp.toLocaleString() + '</b>XP</div><div><b>' + sm.streak + '</b>week streak</div><div><b>' + sm.prof + '</b>skills proficient</div><div><b>' + sm.mast + '</b>mastered</div><div><b>' + sm.q + '</b>questions</div></div></div>';
  if (missing.length) {
    h += '<div class="panel cta"><h2 style="margin:0 0 6px">Quick warm-up</h2><div>Answer 5 questions in ' + (missing.length === 4 ? 'each area' : missing.map(a => a.short).join(', ')) + ' so the feed starts at the right level for you. No hints, no pressure.</div>' +
      '<button class="btn primary big" id="placeGo">Start the warm-up →</button></div>';
  } else {
    const ready = AREAS.filter(A => testReady(state, A.k));
    h += '<button class="startfeed" id="feedGo"><span class="sf-play">▶</span><span><b>Start my feed</b><small>10 questions picked for you · about 6 minutes</small></span></button>';
    ready.forEach(A => h += '<button class="lvlready" data-test="' + A.k + '"><span>🏁</span><span><b>' + en('f_lvl_ready') + ': ' + A.short + '</b><small>Level ' + (areaBand(state, A.k) + 1) + ' · ' + BANDS[areaBand(state, A.k)].label + ' → pass to move up</small></span><i>→</i></button>');
  }
  h += '<div class="areas">';
  AREAS.forEach(A => {
    const b = areaBand(state, A.k), done = b >= BANDS.length, pct = areaProgress(state, A.k);
    const st = b >= 0 && !done ? bandStatus(state, A.k, b) : null;
    h += '<div class="area" style="--ac:' + A.color + '">' + ring(pct, A.color, b < 0 ? '–' : done ? '★' : 'L' + (b + 1)) +
      '<div class="area-b"><div class="area-n">' + A.name + '</div><div class="mx-small">' + (b < 0 ? 'Warm-up needed' : done ? 'All levels passed: try the course skills below' : 'Level ' + (b + 1) + ' of 6 · RIT ' + BANDS[b].label + ' · ' + st.prof + '/' + st.list.length + ' proficient') + '</div>' +
      (st ? '<div class="chips">' + st.list.map(s => { const k = state.sk[s.id], lv = k ? levelOf(k) : 'none'; return '<button class="chip" data-id="' + s.id + '" style="--cc:' + LV[lv][1] + '" title="' + LV[lv][0] + '">' + en(s.titleKey) + '</button>'; }).join('') + '</div>' : '') + '</div></div>';
  });
  h += '</div>';
  h += '<details class="panel course"><summary><b>Course skills (HMH lessons)</b> <span class="mx-small">Grade 8, Grade 9 Algebra 1, Calculus</span></summary><div class="grid" style="margin-top:14px">' +
    SKILLS.filter(s => !s.map).map(s => { const k = state.sk[s.id], lv = k ? levelOf(k) : 'none'; return '<button class="skill" data-id="' + s.id + '"><div class="mx-small">' + (s.grade === 'calc' ? 'Calculus' : 'Grade ' + s.grade) + (s.lesson ? ' · HMH ' + s.lesson : '') + '</div><div class="mx-t">' + en(s.titleKey) + '</div><div class="bar"><i style="width:' + (k ? score100(k) : 0) + '%;background:' + LV[lv][1] + '"></i></div><div class="meta"><span>' + LV[lv][0] + '</span></div></button>'; }).join('') + '</div></details>';
  h += '<div class="mc-foot">' + (me ? '<button class="linkbtn" id="signout">Not ' + esc(first(me.name)) + '? Sign out</button>' : '<button class="linkbtn" id="joincls">Join a class</button>') +
    '<label class="tog"><input type="checkbox" id="sndT"' + (state.sound ? ' checked' : '') + '> Sounds</label><label class="tog"><input type="checkbox" id="vceT"' + (state.voice ? ' checked' : '') + '> Voice in lessons</label></div>';
  app.innerHTML = h;
  const pg = document.getElementById('placeGo'); if (pg) pg.onclick = () => startPlacement(missing.map(a => a.k));
  const fg = document.getElementById('feedGo'); if (fg) fg.onclick = () => startFeed();
  app.querySelectorAll('[data-test]').forEach(b => b.onclick = () => startTest(b.dataset.test));
  app.querySelectorAll('[data-id]').forEach(b => b.onclick = () => startFeed(null, b.dataset.id));
  const so = document.getElementById('signout'); if (so) so.onclick = e => { if (!e.target.dataset.armed) { e.target.dataset.armed = 1; e.target.textContent = 'Tap again to sign out' + (state.queue.length ? ' (unsaved work will be lost)' : ''); return; } state = newState(); save(); joinScreen(); };
  const jc = document.getElementById('joincls'); if (jc) jc.onclick = () => { state.solo = false; save(); joinScreen(); };
  document.getElementById('sndT').onchange = e => { state.sound = e.target.checked; save(); };
  document.getElementById('vceT').onchange = e => { state.voice = e.target.checked; save(); };
  if (state.queue.length) syncNow();
}

// ---------- the feed (full screen, one card at a time, swipe up for the next) ----------
const feedEl = () => document.getElementById('feed');
let FD = null;   // the running round
function openFeed() {
  let el = feedEl();
  if (!el) { el = document.createElement('div'); el.id = 'feed'; el.className = 'feed'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', 'MAP Mastery feed'); document.body.appendChild(el); }
  el.innerHTML = '<div class="f-top"><button class="f-x" id="fClose" aria-label="Close">×</button><div class="f-dots" id="fDots"></div><div class="f-combo" id="fCombo"></div><div class="f-xp" id="fXp">⚡ ' + state.xp.toLocaleString() + '</div></div><div class="f-stage" id="fStage"></div>';
  document.body.classList.add('feed-on'); el.hidden = false;
  document.getElementById('fClose').onclick = closeFeed;
  // swipe up (touch) or wheel down = next, when the card allows it
  let y0 = null;
  el.ontouchstart = e => { y0 = e.touches[0].clientY; };
  el.ontouchend = e => { if (y0 === null) return; const dy = e.changedTouches[0].clientY - y0; y0 = null; if (dy < -60 && FD && FD.canNext) FD.next(); };
  el.onwheel = e => { if (e.deltaY > 40 && FD && FD.canNext && !el.querySelector('.f-card:hover input:focus')) { FD.next(); } };
  return el;
}
function closeFeed() {
  hush();
  if (FD && FD.items && FD.items.length && !FD.saved) saveRound();
  const el = feedEl(); if (el) { el.hidden = true; el.innerHTML = ''; }
  document.body.classList.remove('feed-on'); FD = null; home();
}
document.addEventListener('keydown', e => {
  if (!FD || !feedEl() || feedEl().hidden) return;
  if (e.key === 'Escape') return closeFeed();
  if ((e.key === 'Enter' || e.key === 'ArrowDown' || e.key === 'PageDown') && FD.canNext && !(e.target && e.target.tagName === 'INPUT' && !FD.answered)) { e.preventDefault(); FD.next(); }
});
function dots() {
  const d = document.getElementById('fDots'); if (!d || !FD) return;
  const n = FD.mode === 'test' ? FD.test.qs.length : FD.mode === 'place' ? FD.total : MM.ROUND;
  d.innerHTML = Array.from({ length: n }, (_, i) => '<i class="' + (i < FD.done.length ? (FD.done[i] ? 'ok' : 'no') : i === FD.done.length ? 'cur' : '') + '"></i>').join('');
  const cb = document.getElementById('fCombo'); if (cb) cb.innerHTML = FD.combo >= 2 ? '🔥 ' + FD.combo + ' ' + en('f_combo') : '';
  const xp = document.getElementById('fXp'); if (xp) xp.textContent = '⚡ ' + state.xp.toLocaleString();
}
function showCard(html, cls) {
  const st = document.getElementById('fStage'); if (!st) return;
  const old = st.querySelector('.f-card');
  const card = document.createElement('div'); card.className = 'f-card ' + (cls || ''); card.innerHTML = html;
  if (old) { old.classList.add('out'); setTimeout(() => old.remove(), 380); }
  st.appendChild(card); dots();
  return card;
}
function floatXp(n) { if (!n) return; const st = document.getElementById('fStage'); if (!st) return; const f = document.createElement('div'); f.className = 'xpfloat'; f.textContent = '+' + n + ' XP'; st.appendChild(f); setTimeout(() => f.remove(), 1200); }
function burst() { const st = document.getElementById('fStage'); if (!st) return; const b = document.createElement('div'); b.className = 'burst'; b.innerHTML = Array.from({ length: 14 }, (_, i) => '<i style="--a:' + (i * 360 / 14) + 'deg;--c:' + ['#f5821f', '#2ea043', '#7c5cff', '#00a3a3', '#e0457b'][i % 5] + '"></i>').join(''); st.appendChild(b); setTimeout(() => b.remove(), 900); }

// ---- answer inputs (shared by feed, test and placement) ----
function fracBox(id, small) { return '<span class="fracin' + (small ? ' mx-sm' : '') + '"><input class="mx-num" id="' + id + 'n" inputmode="numeric" autocomplete="off" aria-label="numerator"' + (small ? '' : ' placeholder="top"') + '><hr><input class="mx-num" id="' + id + 'd" inputmode="numeric" autocomplete="off" aria-label="denominator"' + (small ? ' placeholder="1"' : ' placeholder="bottom"') + '></span>'; }
function qType(q, skill) { const t_ = q.type || skill.type; return t_ === 'auto' ? 'int' : t_; }
function inputHtml(q, skill) {
  const type = qType(q, skill);
  if (type === 'int' || type === 'dec') return '<input class="mx-num" id="a1" inputmode="' + (type === 'dec' ? 'decimal' : 'decimal') + '" autocomplete="off" aria-label="answer">';
  if (type === 'frac') return fracBox('a', false);
  return '<span class="formrow">' + q.form.map(p => {
    if (p.tex) return '<span class="ftex">' + tx(p.tex) + '</span>';
    if (p.sel) return '<select class="sel fsel" id="fs_' + p.sel + '" aria-label="sign"><option value="">?</option>' + p.opts.map(o => '<option value="' + o + '">' + { lt: '<', gt: '>', le: '≤', ge: '≥' }[o] + '</option>').join('') + '</select>';
    if (p.frac) return fracBox('ff_' + p.f, true);
    return '<input class="mx-num fnum" id="ff_' + p.f + '" inputmode="decimal" autocomplete="off" aria-label="' + p.f + '" style="width:' + (p.w || 90) + 'px">';
  }).join('') + '</span>';
}
function readInput(q, skill) {
  const type = qType(q, skill), v = id => (document.getElementById(id) || {}).value || '';
  if (type === 'int' || type === 'dec') return { v: v('a1') };
  if (type === 'frac') return { n: v('an'), d: v('ad') };
  const out = {}; q.form.forEach(p => { if (p.sel) out[p.sel] = v('fs_' + p.sel); else if (p.frac) out[p.f] = { n: v('ff_' + p.f + 'n'), d: v('ff_' + p.f + 'd') }; else if (p.f) out[p.f] = v('ff_' + p.f); });
  return out;
}
function check(q, skill, input) { const sk_ = Object.assign({}, skill, { type: qType(q, skill) }); return checkMap(q, sk_, input); }
function triSvg(tri) {
  const lab_ = (x, y, anchor, name, v) => '<text x="' + x + '" y="' + y + '" text-anchor="' + anchor + '" font-size="18" font-weight="700" fill="currentColor">' + name + ' = <tspan fill="' + (v === '?' ? 'var(--gold)' : 'var(--accent)') + '">' + v + '</tspan></text>';
  return '<svg class="qsvg" viewBox="0 0 300 175" width="300" height="175" aria-hidden="true"><polygon points="90,140 280,140 90,30" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/><rect x="90" y="122" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"/>' + lab_(80, 92, 'end', 'a', tri.a) + lab_(185, 166, 'middle', 'b', tri.b) + lab_(195, 74, 'start', 'c', tri.c) + '</svg>';
}
function qBody(q) {
  return '<div class="qprompt">' + t(q.prompt) + '</div>' + (q.sub ? '<div class="qprompt qsub">' + t(q.sub.k, q.sub) + '</div>' : '') +
    (q.html ? '<div class="qhtml">' + q.html + '</div>' : '') + (q.svg ? '<div class="qfig">' + q.svg + '</div>' : '') + (q.tri ? '<div class="qfig">' + triSvg(q.tri) + '</div>' : '') +
    (q.tex ? '<div class="qmath">' + tx(q.tex, true) + '</div>' : '');
}
function stepHtml(s, i) { return '<div class="step" style="--d:' + (i || 0) * 0.12 + 's">' + t(s.k, s.n) + '<div class="mx-m">' + tx(s.m, true) + '</div></div>'; }

// ---- start a round ----
function startFeed(area, skillId) {
  const s = state; touchSession(s);
  if (skillId && !skillById(skillId)) skillId = null;
  FD = { mode: skillId ? 'skill' : 'feed', i: 0, done: [], items: [], combo: 0, rapid: 0, rapidRun: 0, xp: 0, hints: 0, sec: 0, t0: Date.now(), levelUps: [], canNext: false, saved: false,
    round: skillId ? null : planRound(s, area), skillId };
  if (FD.mode === 'feed' && !FD.round.slots.length) return home();
  openFeed(); nextFeedCard();
}
function nextFeedCard() {
  if (!FD) return;
  FD.canNext = false; FD.answered = false;
  if (FD.done.length >= MM.ROUND) return roundDone();
  if (FD.rapidRun >= 3) return slowCard();
  let c;
  if (FD.mode === 'skill') { const sk_ = skillById(FD.skillId); c = { skill: sk_, review: false, lesson: sk(state, sk_.id).n === 0 && !FD.lessoned }; }
  else c = nextCard(state, FD.round, FD.done.length);
  if (!c) return roundDone();
  if (c.lesson && !FD['ls_' + c.skill.id]) { FD['ls_' + c.skill.id] = 1; FD.lessoned = 1; return lessonCard(c); }
  questionCard(c);
}
function lessonCard(c) {
  const ex = c.skill.gen(1), title = en(c.skill.titleKey);
  const card = showCard('<div class="f-tag">✨ ' + t('f_new') + ' · ' + t('f_learn') + '</div><h2 class="f-title">' + t(c.skill.titleKey) + '</h2>' + qBody(ex) +
    '<div class="f-ans"><span class="mx-small">' + t('f_answer') + ':</span> ' + tx(ex.ansTex) + '</div><div class="mx-steps lesson-steps" id="lsteps"></div>' +
    '<div class="f-acts"><button class="btn ghost" id="lsListen">🔊 ' + t('f_listen') + '</button><button class="btn primary" id="lsGo">' + t('f_try') + ' →</button></div>', 'lesson');
  let i = 0;
  const reveal = () => { if (!FD || i >= ex.steps.length) return; document.getElementById('lsteps').insertAdjacentHTML('beforeend', stepHtml(ex.steps[i])); i++; if (i < ex.steps.length) FD.lt = setTimeout(reveal, 1700); };
  FD.lt = setTimeout(reveal, 600);
  const narrate = () => say(title + '. ' + plainText(ex.prompt) + ' ' + ex.steps.map(s => plainText(s.k).replace(/\{n\}/g, s.n === undefined ? '' : s.n)).join(' '));
  narrate();
  card.querySelector('#lsListen').onclick = () => { state.voice = true; save(); narrate(); };
  card.querySelector('#lsGo').onclick = () => { clearTimeout(FD.lt); hush(); questionCard(c); };
  FD.canNext = true; FD.next = () => { clearTimeout(FD.lt); hush(); questionCard(c); };
}
function questionCard(c) {
  const skill = c.skill, k = sk(state, skill.id), q = skill.gen(FD.mode === 'skill' ? diffFor(k, false) : diffFor(k, c.review));
  FD.cur = { c, q, hints: 0, t0: Date.now(), done: false };
  const tag = c.review ? '🔁 ' + t('f_comeback') : '<span style="color:' + (areaOf(skill.areaK) || { color: 'var(--accent)' }).color + '">●</span> ' + (skill.map ? areaOf(skill.areaK).short + ' · L' + (skill.band + 1) : 'HMH ' + (skill.lesson || ''));
  const card = showCard('<div class="f-tag">' + tag + ' · ' + en(skill.titleKey) + '</div>' + qBody(q) +
    '<div class="ansrow">' + inputHtml(q, skill) + '<button class="btn primary" id="fSub">' + t('f_check') + '</button></div>' +
    '<div class="f-acts small"><button class="btn ghost" id="fHint">💡 ' + t('f_hint') + '</button><button class="btn ghost" id="fIdk">' + t('f_skip') + '</button></div>' +
    '<div class="hintbox mx-steps" id="fHints"></div><div class="fb" id="ffb"></div>');
  FD.cur.card = card;
  card.querySelector('#fSub').onclick = () => submitAnswer(false);
  card.querySelector('#fIdk').onclick = () => submitAnswer(true);
  card.querySelector('#fHint').onclick = () => {
    const cur = FD.cur; if (cur.done || cur.hints >= cur.q.steps.length - 1) return;
    document.getElementById('fHints').insertAdjacentHTML('beforeend', stepHtml(cur.q.steps[cur.hints])); cur.hints++; FD.hints++;
    if (cur.hints >= cur.q.steps.length - 1) card.querySelector('#fHint').disabled = true;
  };
  if (q.steps.length < 2) card.querySelector('#fHint').disabled = true;
  card.querySelectorAll('input.mx-num, select.fsel').forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter' && !FD.answered) { e.preventDefault(); submitAnswer(false); } }));
  setTimeout(() => { const f = card.querySelector('input.mx-num, select.fsel'); if (f && !matchMedia('(pointer:coarse)').matches) f.focus(); }, 60);
}
function submitAnswer(skipped) {
  const cur = FD.cur; if (!cur || cur.done) return;
  const { c, q } = cur, skill = c.skill;
  let r = 'wrong';
  if (!skipped) {
    r = check(q, skill, readInput(q, skill));
    if (r === 'invalid') return showMsg('ffb', t('invalid'), 'info');
    if (r === 'simplify') return showMsg('ffb', t('simplify'), 'info');
  }
  cur.done = true; FD.answered = true;
  const sec = Math.round((Date.now() - cur.t0) / 1000), ok = r === 'correct';
  const res = recordAnswer(state, skill, q, { correct: ok, hint: cur.hints > 0, sec, review: c.review, skipped });
  FD.items.push([skill.id, diffFor(sk(state, skill.id), c.review), ok ? 1 : 0, cur.hints ? 1 : 0, Math.min(900, sec), c.review ? 1 : 0]);
  FD.done.push(ok); FD.sec += sec; FD.xp += res.xp;
  if (res.rapid) { FD.rapid++; FD.rapidRun++; } else FD.rapidRun = 0;
  if (res.after !== res.before && (res.after === 'prof' || res.after === 'mast')) FD.levelUps.push({ id: skill.id, lv: res.after });
  if (FD.round) FD.round.lastId = skill.id;
  save();
  const card = cur.card;
  card.querySelectorAll('button#fSub,button#fHint,button#fIdk').forEach(b => b.disabled = true);
  if (ok) {
    FD.combo++; beep(FD.combo >= 3 ? 'combo' : 'ok'); burst(); floatXp(res.xp); card.classList.add('good');
    showMsg('ffb', '<b>' + t('f_correct') + '</b>' + (res.after !== res.before && res.after === 'prof' ? ' <span class="lvl" style="background:#2ea043">' + en('f_prof') + '!</span>' : ''), 'ok');
    FD.canNext = true; FD.next = nextFeedCard;
    FD.autoT = setTimeout(() => { if (FD && FD.cur === cur) nextFeedCard(); }, 1100);
  } else {
    FD.combo = 0; beep('bad'); card.classList.add('shake');
    showMsg('ffb', '<b>' + (skipped ? 'Here is how it works.' : t('f_wrong')) + '</b>' + (res.rapid ? '<div class="mx-small">' + t('f_slow') + '</div>' : '') +
      '<div style="margin-top:8px">' + t('f_answer') + ': ' + tx(q.ansTex) + '</div><div class="mx-steps">' + q.steps.map(stepHtml).join('') + '</div>' +
      '<button class="btn primary" style="margin-top:14px" id="fNext">' + t('f_next') + ' ↑</button><div class="mx-small swipehint">' + en('f_swipe') + '</div>', 'bad');
    document.getElementById('fNext').onclick = nextFeedCard;
    FD.canNext = true; FD.next = nextFeedCard;
    setTimeout(() => { const b = document.getElementById('fNext'); if (b) b.focus(); }, 50);
  }
  dots();
}
function slowCard() {
  FD.rapidRun = 0;
  showCard('<div class="slow"><div class="big-emoji">🐢</div><h2>Slow down</h2><div>' + t('f_slow') + '</div><button class="btn primary big" id="slowGo">I will read carefully →</button></div>');
  document.getElementById('slowGo').onclick = nextFeedCard; FD.canNext = true; FD.next = nextFeedCard;
}
function saveRound() {
  if (!FD || FD.saved) return; FD.saved = true;
  const n = FD.done.length; if (!n) return;
  const c = FD.done.filter(Boolean).length;
  finishRound(state, { date: today_(), at: new Date().toISOString(), mode: FD.mode, area: FD.round ? FD.round.A : (skillById(FD.skillId) || {}).areaK || '', n, c, h: FD.hints, sec: FD.sec, xp: FD.xp, rapid: FD.rapid, items: FD.items });
  save(); syncNow();
}
function roundDone() {
  clearTimeout(FD.autoT); saveRound();
  const n = FD.done.length, c = FD.done.filter(Boolean).length, ready = AREAS.filter(A => testReady(state, A.k));
  beep(c >= 8 ? 'level' : 'ok');
  showCard('<div class="done"><div class="f-tag">' + t('f_done_t') + '</div><div class="done-ring">' + ring(Math.round(100 * c / Math.max(1, n)), c / Math.max(1, n) >= 0.75 ? '#2ea043' : '#f5a623', c + '/' + n) + '</div>' +
    '<div class="done-stats"><div><b>+' + FD.xp + '</b>XP</div><div><b>' + Math.max(1, Math.round(FD.sec / 60)) + '</b>min</div><div><b>' + weekStreak(state) + '</b>week streak</div></div>' +
    (FD.levelUps.length ? '<div class="ups">' + FD.levelUps.map(u => '<span class="lvl" style="background:' + LV[u.lv][1] + '">' + LV[u.lv][0] + ': ' + en(skillById(u.id).titleKey) + '</span>').join('') + '</div>' : '') +
    (ready.length ? '<button class="lvlready" id="dTest" data-a="' + ready[0].k + '"><span>🏁</span><span><b>' + en('f_lvl_ready') + ': ' + ready[0].short + '</b><small>' + en('f_lvl_go') + '</small></span><i>→</i></button>' : '') +
    '<div class="f-acts"><button class="btn ghost" id="dFin">' + t('f_finish') + '</button><button class="btn primary" id="dKeep">' + t('f_keep') + ' →</button></div>' +
    '<div class="mx-small">' + syncBadge() + '</div></div>');
  document.getElementById('dFin').onclick = closeFeed;
  document.getElementById('dKeep').onclick = () => { const mode = FD.mode, id = FD.skillId; FD = null; startFeed(null, mode === 'skill' ? id : null); };
  const dt = document.getElementById('dTest'); if (dt) dt.onclick = () => { const a = dt.dataset.a; FD = null; startTest(a); };
  FD.canNext = false;
}

// ---------- level test ----------
function startTest(area) {
  if (!testReady(state, area)) return home();
  const T_ = buildTest(state, area);
  FD = { mode: 'test', test: T_, done: [], items: [], combo: 0, sec: 0, xp: 0, hints: 0, rapid: 0, canNext: false, saved: false };
  openFeed();
  const A = areaOf(area);
  showCard('<div class="slow"><div class="big-emoji">🏁</div><h2>' + t('f_test_t') + ': ' + A.short + ' · Level ' + (T_.band + 1) + '</h2><div class="mx-small">RIT ' + BANDS[T_.band].label + '</div><div style="margin-top:10px">' + t('f_test_i') + '</div><button class="btn primary big" id="tGo">Start →</button></div>');
  document.getElementById('tGo').onclick = testQ;
}
function testQ() {
  const T_ = FD.test; if (T_.i >= T_.qs.length) return testDone();
  const { skill, q } = T_.qs[T_.i]; FD.cur = { skill, q, t0: Date.now() };
  const card = showCard('<div class="f-tag">' + t('f_test_t') + ' · ' + (T_.i + 1) + ' / ' + T_.qs.length + '</div>' + qBody(q) + '<div class="ansrow">' + inputHtml(q, skill) + '<button class="btn primary" id="tSub">' + t('f_check') + '</button><button class="btn ghost" id="tIdk">' + t('f_skip') + '</button></div><div class="fb" id="ffb"></div>');
  const go = idk => {
    let r = 'wrong';
    if (!idk) { r = check(q, skill, readInput(q, skill)); if (r === 'invalid') return showMsg('ffb', t('invalid'), 'info'); }
    const ok = r === 'correct' || r === 'simplify', sec = Math.round((Date.now() - FD.cur.t0) / 1000);
    const rr = T_.res[skill.id] || (T_.res[skill.id] = { r: 0, w: 0 }); ok ? rr.r++ : rr.w++; if (ok) T_.right++;
    FD.done.push(ok); FD.sec += sec; FD.items.push([skill.id, 3, ok ? 1 : 0, 0, Math.min(900, sec), 0]);
    beep('tap'); T_.i++; testQ();
  };
  card.querySelector('#tSub').onclick = () => go(false); card.querySelector('#tIdk').onclick = () => go(true);
  card.querySelectorAll('input.mx-num, select.fsel').forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); go(false); } }));
  setTimeout(() => { const f = card.querySelector('input.mx-num, select.fsel'); if (f && !matchMedia('(pointer:coarse)').matches) f.focus(); }, 60);
}
function testDone() {
  const T_ = FD.test, pass = finishTest(state, T_);
  FD.saved = true;
  finishRound(state, { date: today_(), at: new Date().toISOString(), mode: 'test', area: T_.area, n: T_.qs.length, c: T_.right, h: 0, sec: FD.sec, xp: pass ? 300 : 0, rapid: 0, items: FD.items, test: { area: T_.area, band: T_.band, score: T_.right, of: T_.qs.length, pass } });
  save(); syncNow();
  const weak = Object.keys(T_.res).filter(id => T_.res[id].w > 0);
  if (pass) { beep('level'); burst(); setTimeout(burst, 300); }
  showCard('<div class="slow"><div class="big-emoji">' + (pass ? '🏆' : '💪') + '</div><h2>' + T_.right + ' / ' + T_.qs.length + '</h2><div>' + t(pass ? 'f_lvl_pass' : 'f_lvl_fail') + '</div>' +
    (!pass ? '<div class="chips" style="justify-content:center;margin-top:10px">' + weak.map(id => '<span class="chip" style="--cc:#d64541">' + en(skillById(id).titleKey) + '</span>').join('') + '</div>' : '<div class="mx-small" style="margin-top:6px">' + areaOf(T_.area).short + ': Level ' + (T_.band + 2) + (T_.band + 1 < BANDS.length ? ' · RIT ' + BANDS[T_.band + 1].label : ' · all levels passed') + '</div>') +
    '<div class="f-acts"><button class="btn primary big" id="tFin">' + (pass ? 'Back to my feed →' : 'Practise these →') + '</button></div><div class="mx-small">' + syncBadge() + '</div></div>');
  document.getElementById('tFin').onclick = () => { FD = null; if (pass) closeFeed(); else startFeed(T_.area); };
}

// ---------- warm-up placement (when there is no MAP score for an area) ----------
function startPlacement(areas) {
  FD = { mode: 'place', areas: areas.slice(), P: null, done: [], items: [], total: areas.length * 5, sec: 0, xp: 0, hints: 0, rapid: 0, canNext: false, saved: false };
  openFeed();
  showCard('<div class="slow"><div class="big-emoji">🧭</div><h2>Quick warm-up</h2><div>' + FD.total + ' questions. They get harder when you are right and easier when you are not. Press “' + en('f_skip') + '” if you have not learned it yet: that is fine.</div><button class="btn primary big" id="pGo">Start →</button></div>');
  document.getElementById('pGo').onclick = placeNext;
}
function placeNext() {
  if (!FD.P) { if (!FD.areas.length) return placeDone(); FD.P = buildPlacement(FD.areas.shift()); }
  const { skill, q } = placementNext(FD.P); FD.cur = { skill, q, t0: Date.now() };
  const A = areaOf(FD.P.area);
  const card = showCard('<div class="f-tag"><span style="color:' + A.color + '">●</span> ' + t('diag_title') + ' · ' + A.short + '</div>' + qBody(q) + '<div class="ansrow">' + inputHtml(q, skill) + '<button class="btn primary" id="pSub">' + t('f_check') + '</button><button class="btn ghost" id="pIdk">' + t('f_skip') + '</button></div><div class="fb" id="ffb"></div>');
  const go = idk => {
    let r = 'wrong';
    if (!idk) { r = check(q, skill, readInput(q, skill)); if (r === 'invalid') return showMsg('ffb', t('invalid'), 'info'); }
    const ok = r === 'correct' || r === 'simplify', sec = Math.round((Date.now() - FD.cur.t0) / 1000);
    FD.done.push(ok); FD.sec += sec; FD.items.push([skill.id, 2, ok ? 1 : 0, 0, Math.min(900, sec), 0]); beep('tap');
    if (placementAnswer(state, FD.P, ok)) { finishRound(state, { date: today_(), at: new Date().toISOString(), mode: 'place', area: FD.P.area, n: FD.P.n, c: FD.items.slice(-FD.P.n).filter(x => x[2]).length, h: 0, sec: FD.sec, xp: 0, rapid: 0, items: FD.items.slice(-FD.P.n) }); FD.P = null; save(); }
    placeNext();
  };
  card.querySelector('#pSub').onclick = () => go(false); card.querySelector('#pIdk').onclick = () => go(true);
  card.querySelectorAll('input.mx-num, select.fsel').forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); go(false); } }));
}
function placeDone() {
  FD.saved = true; save(); syncNow(); beep('level');
  showCard('<div class="slow"><div class="big-emoji">🚀</div><h2>You are all set</h2><div class="levels-list">' + AREAS.map(A => '<div><span style="color:' + A.color + '">●</span> ' + A.short + ': <b>Level ' + (areaBand(state, A.k) + 1) + '</b> · RIT ' + (BANDS[areaBand(state, A.k)] || BANDS[0]).label + '</div>').join('') + '</div><button class="btn primary big" id="pFeed">Start my feed →</button></div>');
  document.getElementById('pFeed').onclick = () => { FD = null; startFeed(); };
}

// ---------- skill map (every skill by area and level) ----------
function skillMap() {
  curView = 'map'; header(); rerender = skillMap; hush();
  let h = '<div class="panel"><h2 style="margin-top:0">Skill map</h2><div class="mx-small">Every skill in MAP Mastery, by MAP instructional area and RIT level. Tap a skill to practise it.</div><div class="legend">' + Object.values(LV).map(v => '<span><i style="background:' + v[1] + '"></i>' + v[0] + '</span>').join('') + '</div></div>';
  h += '<div class="smap scroll"><table class="tbl smap-t"><thead><tr><th>Level</th>' + AREAS.map(A => '<th style="color:' + A.color + '">' + A.name + '</th>').join('') + '</tr></thead><tbody>';
  BANDS.slice().reverse().forEach(B => {
    h += '<tr><td><b>L' + (B.i + 1) + '</b><div class="mx-small">RIT ' + B.label + '<br>' + B.gl + '</div></td>' + AREAS.map(A => '<td>' + mapSkills(A.k, B.i).map(s => { const k = state.sk[s.id], lv = k ? levelOf(k) : 'none'; return '<button class="chip" data-id="' + s.id + '" style="--cc:' + LV[lv][1] + '">' + en(s.titleKey) + '<small>' + s.std + '</small></button>'; }).join('') + '</td>').join('') + '</tr>';
  });
  h += '</tbody></table></div>';
  app.innerHTML = h;
  app.querySelectorAll('[data-id]').forEach(b => b.onclick = () => startFeed(null, b.dataset.id));
}

// ---------- navigation ----------
document.querySelectorAll('[data-go]').forEach(a => a.addEventListener('click', e => {
  e.preventDefault(); const g = a.dataset.go;
  if (g === 'teacher') { if (location.hash !== '#teacher') { try { location.hash = 'teacher'; return; } catch (err) {} } teacher(); }
  else if (g === 'map') { try { history.replaceState(null, '', location.pathname); } catch (err) {} skillMap(); }
  else { try { history.replaceState(null, '', location.pathname); } catch (err) {} home(); }
}));
window.addEventListener('hashchange', () => location.hash === '#teacher' ? teacher() : home());
try { if (localStorage.getItem('mm-debug')) window.__mm = { cur: () => FD && FD.cur, state: () => state }; } catch (e) {}   // test hook (off unless the device sets mm-debug)
const mxBoot = () => { if (location.hash === '#teacher') teacher(); else home(); };
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mxBoot); else mxBoot();

// ---- ± key: phone number pads (iPhone especially) have no minus sign ----
// Every numeric answer box gets a small ± button that toggles a leading minus.
(function signKeys() {
  const sync = (b, inp) => b.classList.toggle('on', /^\s*[-−]/.test(inp.value));
  const deco = inp => {
    if (inp.dataset.pm || /d$/.test(inp.id) && inp.closest('.fracin')) return; // skip denominators
    inp.dataset.pm = '1';
    const w = document.createElement('span'); w.className = 'pmw';
    const b = document.createElement('button'); b.type = 'button'; b.className = 'pm'; b.textContent = '±';
    b.setAttribute('aria-label', 'make negative or positive'); b.tabIndex = -1;
    inp.parentNode.insertBefore(w, inp); w.appendChild(b); w.appendChild(inp);
    b.addEventListener('pointerdown', e => e.preventDefault()); // keep the keyboard open
    b.addEventListener('mousedown', e => e.preventDefault());
    b.addEventListener('click', e => {
      e.preventDefault(); if (inp.disabled || inp.readOnly) return;
      const s = inp.value.replace(/^\s+/, '');
      inp.value = /^[-−]/.test(s) ? s.slice(1) : '-' + s;
      sync(b, inp); inp.dispatchEvent(new Event('input', { bubbles: true }));
      try { inp.focus({ preventScroll: true }); const n = inp.value.length; inp.setSelectionRange(n, n); } catch (_) {}
    });
    inp.addEventListener('input', () => sync(b, inp));
  };
  const scan = root => { if (root.querySelectorAll) root.querySelectorAll('input.mx-num').forEach(deco); };
  const start = () => { scan(document); new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(scan))).observe(document.body, { childList: true, subtree: true }); };
  document.body ? start() : document.addEventListener('DOMContentLoaded', start);
})();
