const app = document.getElementById('mapp');
const STORE = 'omegaMastery.v1';
let state = { lang: 'off', skills: {} };
try { const s = JSON.parse(localStorage.getItem(STORE)); if (s) state = Object.assign(state, s); } catch (e) {}
const save = () => { try { localStorage.setItem(STORE, JSON.stringify(state)); } catch (e) {} };
const prog = id => state.skills[id] || (state.skills[id] = { score: 0, answered: 0, correct: 0, seconds: 0 });
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fill = (str, n) => { if (n === undefined) return str; const o = typeof n === 'object' ? n : { n }; return str.replace(/\{(\w+)\}/g, (m, k) => o[k] === undefined ? m : '<bdi dir="ltr">' + esc(o[k]) + '</bdi>'); };
function t(key, n) {
  let h = '<span class="en">' + fill(T.en[key], n) + '</span>';
  const L = state.lang;
  if (L !== 'off' && T[L] && T[L][key]) h += '<span class="tr" lang="' + L + '" dir="' + (RTL.includes(L) ? 'rtl' : 'ltr') + '">' + fill(T[L][key], n) + '</span>';
  return h;
}
const tx = (s, d) => typeof katex === 'undefined' ? '<code>' + esc(s) + '</code>' : katex.renderToString(s, { throwOnError: false, displayMode: !!d });
const zoneColor = z => ({ z_practising: '#d64541', z_proficient: '#2ea043', z_challenge: '#00968a', z_mastered: '#f5821f' }[z]);
const barColor = s => s >= 100 ? '#f5821f' : s >= 90 ? '#00968a' : s >= 80 ? '#2ea043' : s >= 40 ? '#f5a623' : '#d64541';

const langSel = document.getElementById('lang');
Object.entries(LANGS).forEach(([k, v]) => { const o = document.createElement('option'); o.value = k; o.textContent = v; langSel.appendChild(o); });
langSel.value = state.lang;
langSel.onchange = () => { state.lang = langSel.value; save(); rerender(); };
let rerender = home;

function header() {
  const tg = document.getElementById('tagline'); if (tg) tg.innerHTML = t('tagline');
  document.querySelectorAll('[data-go]').forEach(a => a.setAttribute('aria-current', a.dataset.go === curView ? 'page' : 'false'));
  try { window.scrollTo({ top: 0 }); } catch (e) {}
}

let curView = 'home';
function home() {
  curView = 'home';
  if (location.hash === '#teacher') { try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} }
  rerender = home; stopTimer(); header();
  const groups = [['8', 'grade8'], ['9', 'grade9'], ['calc', 'gradecalc']];
  let h = planCard() + '<div class="feat"><div>♾️ Unlimited questions</div><div>💡 Hints before you answer</div><div>🪜 Step-by-step solutions with your numbers</div><div>🌐 5 languages for ELLs</div><div>📱 Works on any phone</div><div>🆓 Free forever</div></div>';
  for (const [g, key] of groups) {
    h += '<h2>' + t(key) + '</h2><div class="grid">';
    SKILLS.filter(s => s.grade === g).forEach(s => {
      const p = prog(s.id); const z = zoneFor(p.score);
      h += '<button class="skill" data-id="' + s.id + '">' + (s.lesson ? '<div class="mx-small" style="margin-bottom:4px">HMH ' + s.lesson + '</div>' : '') + '<div class="mx-t">' + t(s.titleKey) + '</div><div class="bar"><i style="width:' + p.score + '%;background:' + barColor(p.score) + '"></i></div><div class="meta"><span>' + T.en[z] + '</span><span><b>' + p.score + '</b>/100</span></div></button>';
    });
    h += '</div>';
  }
  h += shareCard();
  h += '<button class="linkbtn" id="reset">' + T.en.reset + '</button>';
  app.innerHTML = h;
  app.querySelectorAll('.skill, .mx-go').forEach(b => b.onclick = () => practice(b.dataset.id));
  const ds = document.getElementById('diagStart'); if (ds) ds.onclick = diagIntro;
  bindShare();
  document.getElementById('reset').onclick = () => { if (confirmReset()) { state.skills = {}; save(); home(); } };
}
function confirmReset() { const el = document.getElementById('reset'); if (el.dataset.armed) return true; el.dataset.armed = 1; el.textContent = 'Click again to confirm reset'; return false; }

let timer = null;
function startTimer(id) { stopTimer(); timer = setInterval(() => { if (document.visibilityState === 'visible') { prog(id).seconds++; if (prog(id).seconds % 10 === 0) save(); const el = document.getElementById('st-time'); if (el) el.textContent = fmtTime(prog(id).seconds); } }, 1000); }
function stopTimer() { if (timer) clearInterval(timer); timer = null; save(); }
const fmtTime = s => Math.floor(s / 60) + ' min ' + (s % 60) + ' s';

let cur = null;
function practice(id) {
  const skill = SKILLS.find(s => s.id === id);
  cur = { skill, q: skill.gen(difficultyFor(prog(id).score)), hints: 0, done: false };
  rerender = () => drawPractice(); startTimer(id); drawPractice();
}
function newQ() { const p = prog(cur.skill.id); cur.q = cur.skill.gen(difficultyFor(p.score)); cur.hints = 0; cur.done = false; drawPractice(); }

function triSvg(tri) {
  const lab = (x, y, anchor, name, v) => '<text x="' + x + '" y="' + y + '" text-anchor="' + anchor + '" font-size="18" font-weight="700" fill="currentColor">' + name + ' = <tspan fill="' + (v === '?' ? 'var(--gold)' : 'var(--accent)') + '">' + v + '</tspan></text>';
  return '<svg viewBox="0 0 300 175" width="300" height="175" aria-hidden="true"><polygon points="90,140 280,140 90,30" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/><rect x="90" y="122" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"/>' +
    lab(80, 92, 'end', 'a', tri.a) + lab(185, 166, 'middle', 'b', tri.b) + lab(195, 74, 'start', 'c', tri.c) + '</svg>';
}


function fracBox(id, small) { return '<span class="fracin' + (small ? ' mx-sm' : '') + '"><input class="mx-num" id="' + id + 'n" inputmode="numeric" autocomplete="off" aria-label="numerator"' + (small ? '' : ' placeholder="' + T.en.numerator + '"') + '><hr><input class="mx-num" id="' + id + 'd" inputmode="numeric" autocomplete="off" aria-label="denominator"' + (small ? ' placeholder="1"' : ' placeholder="' + T.en.denominator + '"') + '></span>'; }
function inputHtml(q, skill) {
  const type = q.type || skill.type;
  if (type === 'int') return '<input class="mx-num" id="a1" inputmode="decimal" autocomplete="off" aria-label="answer">';
  if (type === 'frac') return fracBox('a', false);
  return '<span class="formrow">' + q.form.map((p, i) => {
    if (p.tex) return '<span class="ftex">' + tx(p.tex) + '</span>';
    if (p.sel) return '<select class="sel fsel" id="fs_' + p.sel + '" aria-label="sign"><option value="">?</option>' + p.opts.map(o => '<option value="' + o + '">' + { lt: '<', gt: '>', le: '≤', ge: '≥' }[o] + '</option>').join('') + '</select>';
    if (p.frac) return fracBox('ff_' + p.f, true);
    return '<input class="mx-num fnum" id="ff_' + p.f + '" inputmode="decimal" autocomplete="off" aria-label="' + p.f + '" style="width:' + (p.w || 90) + 'px">';
  }).join('') + '</span>';
}
function readInput(q, skill) {
  const type = q.type || skill.type, v = id => (document.getElementById(id) || {}).value || '';
  if (type === 'int') return { v: v('a1') };
  if (type === 'frac') return { n: v('an'), d: v('ad') };
  const out = {};
  q.form.forEach(p => { if (p.sel) out[p.sel] = v('fs_' + p.sel); else if (p.frac) out[p.f] = { n: v('ff_' + p.f + 'n'), d: v('ff_' + p.f + 'd') }; else if (p.f) out[p.f] = v('ff_' + p.f); });
  return out;
}
function promptHtml(q) { return '<div class="qprompt">' + t(q.prompt) + '</div>' + (q.sub ? '<div class="qprompt" style="margin-top:10px">' + t(q.sub.k, q.sub) + '</div>' : ''); }

function stepHtml(s) { return '<div class="step">' + t(s.k, s.n) + '<div class="mx-m">' + tx(s.m, true) + '</div></div>'; }

function drawPractice() {
  header();
  const { skill, q } = cur; const p = prog(skill.id); const z = zoneFor(p.score);
  const acc = p.answered ? Math.round(100 * p.correct / p.answered) + '%' : '–';
  let input = inputHtml(q, skill);
  let h = '<div class="practice"><div class="panel">' +
    '<button class="backbtn" id="back">← ' + T.en.back + '</button>' +
    '<div class="mx-small">' + t(skill.titleKey) + '</div><hr style="border:0;border-top:1px solid var(--line);margin:12px 0 18px">' +
    promptHtml(q) +
    (q.tri ? '<div style="margin-top:14px">' + triSvg(q.tri) + '</div>' : '') +
    '<div class="qmath">' + tx(q.tex, true) + '</div>' +
    '<div class="ansrow">' + input + '<button class="btn primary" id="submit">' + T.en.submit + '</button><button class="btn ghost" id="hint">💡 ' + T.en.hint + '</button></div>' +
    '<div class="hintbox mx-steps" id="hints"></div>' +
    '<div class="fb" id="fb"></div></div>' +
    '<div class="side"><div class="panel"><div class="mx-small">' + t('score') + '</div><div class="mx-big" id="sc">' + p.score + '</div>' +
    '<div class="bar" style="margin-top:12px"><i style="width:' + p.score + '%;background:' + barColor(p.score) + '"></i></div>' +
    '<span class="zone" style="background:' + zoneColor(z) + '">' + T.en[z] + '</span>' +
    '<div style="margin-top:16px"><div class="mx-stat"><span>' + T.en.answered + '</span><b>' + p.answered + '</b></div><div class="mx-stat"><span>' + T.en.accuracy + '</span><b>' + acc + '</b></div><div class="mx-stat"><span>' + T.en.time + '</span><b id="st-time">' + fmtTime(p.seconds) + '</b></div></div>' +
    '<div class="mx-small" style="margin-top:10px">80 = proficient · 100 = mastered</div></div></div></div>';
  app.innerHTML = h;
  document.getElementById('back').onclick = home;
  document.getElementById('submit').onclick = submit;
  document.getElementById('hint').onclick = showHint;
  app.querySelectorAll('input.mx-num, select.fsel').forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') submit(); }));
  if (q.steps.length < 2) document.getElementById('hint').disabled = true;
  const first = app.querySelector('input.mx-num, select.fsel'); if (first) first.focus();
  for (let i = 0; i < cur.hints; i++) document.getElementById('hints').insertAdjacentHTML('beforeend', stepHtml(q.steps[i]));
}

function showHint() {
  if (cur.done || cur.hints >= cur.q.steps.length - 1) { document.getElementById('hint').disabled = true; return; }
  document.getElementById('hints').insertAdjacentHTML('beforeend', stepHtml(cur.q.steps[cur.hints]));
  cur.hints++;
  const fb = document.getElementById('fb'); fb.className = 'fb info'; fb.innerHTML = t('hint_used');
  if (cur.hints >= cur.q.steps.length - 1) document.getElementById('hint').disabled = true;
}

function submit() {
  if (cur.done) return;
  const { skill, q } = cur; const p = prog(skill.id);
  const r = checkAny(q, skill, readInput(q, skill));
  const fb = document.getElementById('fb');
  if (r === 'invalid') { fb.className = 'fb info'; fb.innerHTML = t('invalid'); return; }
  if (r === 'simplify') { fb.className = 'fb info'; fb.innerHTML = t('simplify'); return; }
  cur.done = true;
  const before = p.score;
  p.answered++; if (r === 'correct') p.correct++;
  p.score = updateScore(p.score, r === 'correct', cur.hints > 0);
  save();
  document.getElementById('submit').disabled = true; document.getElementById('hint').disabled = true;
  const sc = document.getElementById('sc'); sc.textContent = p.score;
  if (r === 'correct') {
    fb.className = 'fb mx-ok'; fb.innerHTML = '<b>' + t('correct') + '</b> <span class="mx-small">(' + before + ' → ' + p.score + ')</span>';
    if (p.score >= 100 && before < 100) return celebrate();
    setTimeout(newQ, 1300);
  } else {
    fb.className = 'fb bad';
    fb.innerHTML = '<b>' + t('wrong') + '</b><div style="margin-top:10px">' + T.en.correct_ans + ': ' + tx(q.ansTex) + '</div>' +
      '<div class="mx-steps"><div style="margin-top:12px;font-weight:700">' + t('worked') + '</div>' + q.steps.map(stepHtml).join('') + '</div>' +
      '<button class="btn primary" style="margin-top:16px" id="nextq">' + T.en.gotit + '</button>';
    document.getElementById('nextq').onclick = newQ;
  }
}

function celebrate() {
  const c = document.getElementById('celebrate');
  document.getElementById('celeTitle').innerHTML = t('mastered');
  const b = document.getElementById('celeBtn'); b.textContent = T.en.keep;
  c.style.display = 'flex';
  b.onclick = () => { c.style.display = 'none'; newQ(); };
}

// ---------- Diagnostic ----------
const DIAG_SETS = { '8': ['fractions', 'two-step', 'pythagoras'], '9': ['two-step', 'both-sides', 'g9-ineq', 'g9-intercepts', 'slope', 'g9-pointslope'], 'calc': ['fractions', 'both-sides', 'slope', 'power-rule'] };
const LVL_COL = ['#d64541', '#f5a623', '#2ea043', '#00968a'];
const skillById = id => SKILLS.find(s => s.id === id);
function planList() {
  const r = state.diag.results;
  return Object.keys(r).filter(id => r[id] < 3).sort((a, b) => r[a] - r[b]);
}
function planCard() {
  if (!state.diag) return '<div class="plan"><h2>' + t('diag_title') + '</h2><div>' + t('diag_intro') + '</div><div class="mx-choices"><button class="btn" id="diagStart">' + T.en.start + ' →</button></div></div>';
  const list = planList();
  let h = '<div class="plan"><h2>' + t('plan') + '</h2>';
  if (!list.length) h += '<div>' + t('all_strong') + '</div>';
  else {
    h += '<div>' + t('plan_intro') + '</div><ol>';
    list.forEach(id => { const p = prog(id); h += '<li>' + T.en[skillById(id).titleKey] + ' <span class="lvl" style="background:' + LVL_COL[state.diag.results[id]] + '">' + T.en['lvl' + state.diag.results[id]] + '</span> · ' + p.score + '/100 <button class="mx-go" data-id="' + id + '">' + T.en.start + '</button></li>'; });
    h += '</ol>';
  }
  return h + '<button class="lnk" id="diagStart">' + T.en.retake + '</button></div>';
}
let dg = null;
function diagIntro() {
  curView = 'level';
  stopTimer(); rerender = diagIntro; header();
  app.innerHTML = '<div class="panel"><button class="backbtn" id="back">← ' + T.en.back + '</button><h2 style="margin-top:4px">' + t('diag_title') + '</h2><div>' + t('diag_intro') + '</div>' +
    '<h3 style="margin-top:22px">' + t('choose') + '</h3><div class="mx-choices">' +
    [['8', 'grade8'], ['9', 'grade9'], ['calc', 'gradecalc']].map(([g, k]) => '<button class="btn primary" data-g="' + g + '">' + T.en[k] + '</button>').join('') + '</div></div>';
  document.getElementById('back').onclick = home;
  app.querySelectorAll('[data-g]').forEach(b => b.onclick = () => {
    const set = DIAG_SETS[b.dataset.g];
    dg = { grade: b.dataset.g, set, i: 0, stage: 0, first: null, results: {}, n: 1, total: set.length * 2 };
    diagNext();
  });
}
function diagNext() {
  const id = dg.set[dg.i]; const skill = skillById(id);
  const diff = dg.stage === 0 ? 2 : (dg.first ? 3 : 1);
  dg.q = skill.gen(diff); dg.skill = skill;
  rerender = diagDraw; diagDraw();
}
function diagDraw() {
  header();
  const { skill, q } = dg;
  const input = inputHtml(q, skill);
  app.innerHTML = '<div class="panel"><div class="mx-small">' + T.en.diag_title + ' · ' + T.en.q_of.replace('{n}', dg.n) + ' / ' + dg.total + '</div>' +
    '<div class="prog"><i style="width:' + Math.round(100 * (dg.n - 1) / dg.total) + '%"></i></div>' +
    promptHtml(q) + (q.tri ? '<div style="margin-top:14px">' + triSvg(q.tri) + '</div>' : '') +
    '<div class="qmath">' + tx(q.tex, true) + '</div>' +
    '<div class="ansrow">' + input + '<button class="btn primary" id="submit">' + T.en.submit + '</button><button class="btn ghost" id="idk">' + T.en.dont_know + '</button></div><div class="fb" id="fb"></div></div>';
  document.getElementById('submit').onclick = () => diagAnswer(false);
  document.getElementById('idk').onclick = () => diagAnswer(true);
  app.querySelectorAll('input.mx-num').forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') diagAnswer(false); }));
  const f = app.querySelector('input.mx-num, select.fsel'); if (f) f.focus();
}
function diagAnswer(idk) {
  const { skill, q } = dg;
  let ok = false;
  if (!idk) {
    const r = checkAny(q, skill, readInput(q, skill));
    if (r === 'invalid') { const fb = document.getElementById('fb'); fb.className = 'fb info'; fb.innerHTML = t('invalid'); return; }
    ok = r === 'correct' || r === 'simplify';
  }
  if (dg.stage === 0) { dg.first = ok; dg.stage = 1; }
  else {
    dg.results[skill.id] = dg.first ? (ok ? 3 : 2) : (ok ? 1 : 0);
    dg.stage = 0; dg.i++;
  }
  dg.n++;
  if (dg.i >= dg.set.length) return diagResults();
  diagNext();
}
function diagResults() {
  state.diag = { grade: dg.grade, date: new Date().toLocaleDateString(), results: dg.results }; save();
  rerender = diagResults; header();
  let h = '<div class="panel"><h2 style="margin-top:0">' + t('results') + '</h2>';
  dg.set.forEach(id => { const l = dg.results[id]; h += '<div class="rrow"><div>' + t(skillById(id).titleKey) + '</div><span class="lvl" style="background:' + LVL_COL[l] + '">' + T.en['lvl' + l] + '</span></div>'; });
  h += '</div><div style="margin-top:18px">' + planCard() + '</div>';
  app.innerHTML = h;
  app.querySelectorAll('.mx-go').forEach(b => b.onclick = () => practice(b.dataset.id));
  document.getElementById('diagStart').onclick = diagIntro;
}

document.querySelectorAll('[data-go]').forEach(a => a.addEventListener('click', e => {
  e.preventDefault(); const g = a.dataset.go;
  if (g === 'teacher') { if (location.hash !== '#teacher') { try { location.hash = 'teacher'; return; } catch (err) {} } teacher(); }
  else if (g === 'level') { try { history.replaceState(null, '', location.pathname); } catch (err) {} diagIntro(); }
  else home();
}));
window.addEventListener('hashchange', () => location.hash === '#teacher' ? teacher() : home());
const mxBoot = () => { if (location.hash === '#teacher') teacher(); else home(); };
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mxBoot); else mxBoot();
