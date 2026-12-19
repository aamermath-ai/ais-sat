// ===== MAP Mastery: teacher dashboard (classes on the school server, live view, progress, parent reports, roster) =====
// NWEA MAP Growth 2025 mathematics student achievement norms (mean, SD), from the 2025 MAP Growth Norms Technical Manual
const NORMS = {
  6: { fall: [210, 16], winter: [216, 17], spring: [220, 18] }, 7: { fall: [217, 17], winter: [221, 18], spring: [224, 19] },
  8: { fall: [222, 18], winter: [226, 19], spring: [229, 20] }, 9: { fall: [225, 18], winter: [227, 19], spring: [229, 21] },
  10: { fall: [227, 19], winter: [229, 20], spring: [231, 22] }, 11: { fall: [229, 20], winter: [231, 22], spring: [233, 23] },
  12: { fall: [228, 21], winter: [230, 22], spring: [231, 23] } };
const GROWTH = { 6: 10, 7: 7, 8: 7, 9: 4, 10: 3, 11: 2, 12: 1 };   // typical fall-to-spring growth (same source)
const GROUPS = [{ k: 'Well below', c: '#d64541', min: -Infinity }, { k: 'Below', c: '#f5a623', min: -1 }, { k: 'On level', c: '#2ea043', min: -0.25 }, { k: 'Above', c: '#00968a', min: 0.75 }];
function normCdf(z) { const t_ = 1 / (1 + 0.2316419 * Math.abs(z)); const d = 0.3989423 * Math.exp(-z * z / 2); const p = d * t_ * (0.3193815 + t_ * (-0.3565638 + t_ * (1.781478 + t_ * (-1.821256 + t_ * 1.330274)))); return z > 0 ? 1 - p : p; }
function ritInfo(grade, term, rit) {
  rit = Number(rit); if (!rit || !NORMS[grade] || !NORMS[grade][term]) return null;
  const [m, sd] = NORMS[grade][term], z = (rit - m) / sd; let gi = 0; GROUPS.forEach((g, i) => { if (z >= g.min) gi = i; });
  return { diff: Math.round(rit - m), pct: Math.max(1, Math.min(99, Math.round(100 * normCdf(z)))), gi, mean: m };
}
let TS = null; try { TS = JSON.parse(localStorage.getItem('ais-teacher') || 'null'); } catch (e) { TS = null; }
let TD = { classes: null, cur: null, data: null, tab: 'live', timer: 0, rep: '' };
const tapi = body => api(Object.assign({ s: TS && TS.s }, body));
const minutes = s => Math.round((s || 0) / 60);
const pct = (c, n) => n ? Math.round(100 * c / n) + '%' : '–';
const ago = iso => { const d = (Date.now() - Date.parse(iso)) / 1000; if (!isFinite(d)) return '–'; if (d < 90) return 'now'; if (d < 3600) return Math.round(d / 60) + ' min ago'; if (d < 86400) return Math.round(d / 3600) + ' h ago'; return Math.round(d / 86400) + ' d ago'; };
const dayOf = iso => String(iso || '').slice(0, 10);
const lvlTxt = st => AREAS.map(A => { const b = st && st.lvl ? st.lvl[A.k] : undefined; return b === undefined ? '–' : b >= BANDS.length ? '★' : 'L' + (b + 1); });
function qrSvg(text) {
  const q = qrcode(0, 'M'); q.addData(text); q.make(); const n = q.getModuleCount(), m = 2; let d = '';
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) d += 'M' + (c + m) + ' ' + (r + m) + 'h1v1h-1z';
  return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + (n + 2 * m) + ' ' + (n + 2 * m) + '" shape-rendering="crispEdges" role="img" aria-label="QR code"><rect width="100%" height="100%" fill="#fff"/><path d="' + d + '" fill="#0f1420"/></svg>';
}
const joinUrl = code => location.href.split('#')[0].split('?')[0] + '#c=' + code;

function teacher() {
  curView = 'teacher'; header(); rerender = teacher; hush(); clearInterval(TD.timer);
  try { TS = JSON.parse(localStorage.getItem('ais-teacher') || 'null'); } catch (e) { TS = null; }
  if (!TS || !TS.s) {
    app.innerHTML = '<div class="panel"><h2 style="margin-top:0">Teacher dashboard</h2><p>Log in with your Omega teacher account (the same login as the worksheet dashboard). Then come back to this page.</p>' +
      '<div class="mx-choices"><a class="btn primary" href="teacher.html">Log in on the teacher page →</a><button class="btn ghost" id="tRe">I have logged in: reload</button></div>' +
      '<p class="mx-small" style="margin-top:14px">New to Omega? Press Sign up on the teacher page. An owner approves new teachers.</p></div>';
    document.getElementById('tRe').onclick = teacher; return;
  }
  if (TD.cur && TD.data) return classView();
  loadClasses();
}
async function loadClasses() {
  app.innerHTML = '<div class="panel">Loading your MAP classes…</div>';
  let r; try { r = await tapi({ a: 'map-classes' }); } catch (e) { r = { ok: false, error: 'Could not reach the school server.' }; }
  if (!r.ok) return teacherError(r);
  TD.classes = r.classes; classList();
}
function teacherError(r) {
  if (r.error === 'session') { try { localStorage.removeItem('ais-teacher'); } catch (e) {} TS = null; return teacher(); }
  app.innerHTML = '<div class="panel"><h2 style="margin-top:0">Teacher dashboard</h2><div class="fb bad" style="display:block">' + esc(r.error || 'The school server needs the latest Code.gs. Paste source/analytics/Code.gs into Apps Script and deploy a new version (see HANDOVER.md, "MAP Mastery").') + '</div><button class="btn ghost" id="tBack" style="margin-top:12px">Try again</button></div>';
  document.getElementById('tBack').onclick = () => { TD.cur = null; TD.data = null; teacher(); };
}
function classList() {
  rerender = classList; TD.cur = null; TD.data = null; clearInterval(TD.timer);
  let h = '<div class="panel"><div class="ansrow"><div><h2 style="margin:0">MAP Mastery classes</h2><div class="mx-small">Signed in as ' + esc(TS.email || '') + '. Records are saved in the school Google Sheet.</div></div><button class="btn primary" id="newCls" style="margin-left:auto">+ New MAP class</button></div></div>';
  if (!TD.classes.length) h += '<div class="panel"><b>No MAP classes yet.</b><p>Create a class, paste your MAP scores, and print the PIN cards. Students join with the class code or QR code.</p></div>';
  h += '<div class="grid">' + TD.classes.map(c => '<button class="skill" data-code="' + c.code + '"><div class="mx-small">Grade ' + esc(c.grade) + ' · MAP ' + esc(c.term) + (c.status !== 'open' ? ' · closed' : '') + '</div><div class="mx-t" style="font-size:1.3rem">' + esc(c.name) + '</div><div class="meta"><span>' + c.students + ' students</span><span class="codechip">' + c.code + '</span></div></button>').join('') + '</div>';
  app.innerHTML = h;
  document.getElementById('newCls').onclick = () => rosterEditor(null);
  app.querySelectorAll('[data-code]').forEach(b => b.onclick = () => openClass(b.dataset.code));
}
async function openClass(code) {
  app.innerHTML = '<div class="panel">Loading class…</div>';
  let r; try { r = await tapi({ a: 'map-data', code }); } catch (e) { r = { ok: false, error: 'Could not reach the school server.' }; }
  if (!r.ok) return teacherError(r);
  TD.cur = code; TD.data = r; classView();
}
async function refreshLive() {
  if (!TD.data || curView !== 'teacher' || TD.tab !== 'live' || document.visibilityState !== 'visible') return;
  try {
    const r = await tapi({ a: 'map-data', code: TD.cur, since: TD.data.now });
    if (r && r.ok) { TD.data.students = r.students; TD.data.rounds = r.rounds.concat(TD.data.rounds); TD.data.now = r.now; if (TD.tab === 'live') paintTab(); }
  } catch (e) {}
}

// ---------- class view ----------
function classView() {
  curView = 'teacher'; rerender = classView; clearInterval(TD.timer);
  const d = TD.data, c = d.cls;
  let h = '<div class="panel cls-head"><button class="backbtn" id="tAll">← All classes</button><div class="ansrow"><div><h2 style="margin:0">' + esc(c.name) + '</h2><div class="mx-small">Grade ' + esc(c.grade) + ' · MAP ' + esc(c.term) + ' scores · ' + d.students.length + ' students · ' + (c.status === 'open' ? 'open' : 'closed') + '</div></div>' +
    '<div class="joinmini"><div class="qrmini">' + qrSvg(joinUrl(c.code)) + '</div><div><div class="mx-small">Class code</div><div class="codebig">' + c.code + '</div><button class="btn ghost" id="tBoard">Show on the board</button></div></div></div>' +
    '<div class="tabs" role="tablist">' + [['live', 'Live lesson'], ['progress', 'Progress'], ['reports', 'Parent reports'], ['roster', 'Roster & PINs']].map(([k, l]) => '<button role="tab" data-tab="' + k + '" aria-selected="' + (TD.tab === k) + '">' + l + '</button>').join('') + '</div></div><div id="tPane"></div>';
  app.innerHTML = h;
  document.getElementById('tAll').onclick = () => { TD.cur = null; TD.data = null; loadClasses(); };
  document.getElementById('tBoard').onclick = board;
  app.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { TD.tab = b.dataset.tab; app.querySelectorAll('[data-tab]').forEach(x => x.setAttribute('aria-selected', x === b)); paintTab(); });
  paintTab();
  TD.timer = setInterval(refreshLive, 20000);
}
function paintTab() {
  const p = document.getElementById('tPane'); if (!p) return;
  p.innerHTML = TD.tab === 'live' ? liveTab() : TD.tab === 'progress' ? progressTab() : TD.tab === 'reports' ? reportsTab() : rosterTab();
  bindTab(p);
}
function itemsOf(r) { return String(r.items || '').split(';').filter(String).map(x => { const a = x.split(':'); return { id: a[0], d: +a[1], ok: a[2] === '1', h: a[3] === '1', sec: +a[4], rv: a[5] === '1' }; }); }

// ---- live lesson ----
function liveTab() {
  const d = TD.data, today = dayOf(new Date().toISOString()), todayR = d.rounds.filter(r => r.date === today || dayOf(r.at) === today);
  const by = {}; d.students.forEach(s => by[s.sid] = { s, n: 0, c: 0, rapid: 0, last: '', area: '', wrong: {} });
  todayR.forEach(r => { const b = by[r.sid]; if (!b) return; b.n += r.n; b.c += r.c; b.rapid += r.rapid; if (!b.last || r.at > b.last) { b.last = r.at; b.area = r.area; }
    itemsOf(r).forEach(it => { if (!it.ok) b.wrong[it.id] = (b.wrong[it.id] || 0) + 1; }); });
  const rows = Object.values(by).sort((a, b) => (b.last || '').localeCompare(a.last || ''));
  const active = rows.filter(x => x.last && Date.now() - Date.parse(x.last) < 15 * 60000).length;
  const tq = rows.reduce((a, x) => a + x.n, 0), tc = rows.reduce((a, x) => a + x.c, 0);
  // small groups: skills that two or more students got wrong at least twice today
  const groups = {}; rows.forEach(x => Object.keys(x.wrong).forEach(id => { if (x.wrong[id] >= 2) (groups[id] = groups[id] || []).push(first(x.s.name)); }));
  const gl = Object.keys(groups).filter(id => groups[id].length >= 2).sort((a, b) => groups[b].length - groups[a].length);
  let h = '<div class="kpis"><div><b>' + active + '</b>active in the last 15 min</div><div><b>' + tq + '</b>questions today</div><div><b>' + pct(tc, tq) + '</b>class accuracy today</div><div><b>' + todayR.filter(r => r.test && /pass/.test(r.test) && !/not/.test(r.test)).length + '</b>level tests passed today</div></div>';
  h += '<div class="panel" style="margin-top:14px"><h3 style="margin-top:0">Pull a small group</h3>' + (gl.length ? gl.slice(0, 6).map(id => '<div class="rrow"><div><b>' + esc(en(skillById(id) ? skillById(id).titleKey : id)) + '</b><div class="mx-small">' + groups[id].map(esc).join(', ') + '</div></div><span class="lvl" style="background:#d64541">' + groups[id].length + ' students</span></div>').join('') : '<div class="mx-small">No skill has two or more students stuck yet today.</div>') + '</div>';
  h += '<div class="panel scroll" style="margin-top:14px"><div class="ansrow"><h3 style="margin:0">Students today</h3><span class="mx-small" style="margin-left:auto">Refreshes every 20 seconds</span></div><table class="tbl"><thead><tr><th></th><th>Student</th><th>Questions</th><th>Accuracy</th><th>Working on</th><th>Fast guesses</th><th>Levels (Alg · Num · Geo · Data)</th><th>Last seen</th></tr></thead><tbody>' +
    rows.map(x => { const on = x.last && Date.now() - Date.parse(x.last) < 15 * 60000, lv = lvlTxt(x.s.state);
      return '<tr><td><span class="dot' + (on ? ' on' : '') + '"></span></td><td>' + esc(x.s.name) + '</td><td>' + x.n + '</td><td>' + pct(x.c, x.n) + '</td><td>' + (x.area ? (areaOf(x.area) || { short: x.area }).short : '–') + '</td><td>' + (x.rapid >= 3 ? '<span class="lvl" style="background:#f5a623">' + x.rapid + '</span>' : x.rapid || '–') + '</td><td>' + lv.join(' · ') + '</td><td>' + (x.s.updated ? ago(x.s.updated) : 'never') + '</td></tr>'; }).join('') + '</tbody></table></div>';
  return h;
}

// ---- progress ----
function progressRows() {
  const d = TD.data, c = d.cls;
  return d.students.map(s => { const st = s.state || {}, info = ritInfo(c.grade, c.term, s.rit.all);
    return { s, st, info, lv: lvlTxt(st), rounds: d.rounds.filter(r => r.sid === s.sid) }; }).sort((a, b) => (Number(a.s.rit.all) || 999) - (Number(b.s.rit.all) || 999));
}
function progressTab() {
  const c = TD.data.cls, rows = progressRows(), withMap = rows.filter(x => x.info), avg = withMap.length ? Math.round(withMap.reduce((a, x) => a + Number(x.s.rit.all), 0) / withMap.length) : '–';
  const norm = NORMS[c.grade] && NORMS[c.grade][c.term] ? NORMS[c.grade][c.term][0] : '–';
  let h = '<div class="kpis"><div><b>' + avg + '</b>class average RIT</div><div><b>' + norm + '</b>national average (grade ' + esc(c.grade) + ', ' + esc(c.term) + ')</div><div><b>' + rows.reduce((a, x) => a + (x.s.prof || 0), 0) + '</b>skills proficient (class)</div><div><b>' + rows.reduce((a, x) => a + (x.s.q || 0), 0) + '</b>questions answered</div><div><b>' + minutes(rows.reduce((a, x) => a + (x.s.sec || 0), 0)) + '</b>minutes of practice</div></div>';
  h += '<div class="panel scroll" style="margin-top:14px"><div class="ansrow"><h3 style="margin:0">Class progress</h3><button class="btn ghost" id="tCsv" style="margin-left:auto">Download CSV</button></div><table class="tbl"><thead><tr><th>Student</th><th>RIT</th><th>vs national</th><th>Group</th><th>Alg</th><th>Num</th><th>Geo</th><th>Data</th><th>Proficient</th><th>Mastered</th><th>Questions</th><th>Accuracy</th><th>Minutes</th><th>Level tests</th><th>Last active</th></tr></thead><tbody>' +
    rows.map(x => { const g = x.info ? GROUPS[x.info.gi] : null, tests = (x.st.tests || []).filter(t_ => t_.pass).length;
      return '<tr><td><button class="lnkb" data-rep="' + x.s.sid + '">' + esc(x.s.name) + '</button></td><td>' + (x.s.rit.all || '–') + '</td><td>' + (x.info ? (x.info.diff > 0 ? '+' : '') + x.info.diff + ' (' + x.info.pct + 'th %ile)' : '–') + '</td><td>' + (g ? '<span class="lvl" style="background:' + g.c + '">' + g.k + '</span>' : '–') + '</td>' +
        x.lv.map((l, i) => '<td><span class="lvchip" style="--cc:' + AREAS[i].color + '">' + l + '</span></td>').join('') + '<td>' + (x.s.prof || 0) + '</td><td>' + (x.s.mast || 0) + '</td><td>' + (x.s.q || 0) + '</td><td>' + pct(x.s.c, x.s.q) + '</td><td>' + minutes(x.s.sec) + '</td><td>' + tests + '</td><td>' + (x.s.updated ? ago(x.s.updated) : 'never') + '</td></tr>'; }).join('') + '</tbody></table><div class="mx-small">*Percentiles are approximate, from the NWEA 2025 national norms for this grade and MAP term. L1–L6 = RIT levels from below 191 to 231–240; ★ = all six passed.</div></div>';
  return h;
}
function csvDownload() {
  const rows = progressRows(), c = TD.data.cls;
  const head = ['Student', 'RIT overall', 'RIT Algebra (OAT)', 'RIT Number', 'RIT Geometry', 'RIT Statistics', 'Level Algebra', 'Level Number', 'Level Geometry', 'Level Data', 'Skills proficient', 'Skills mastered', 'Questions', 'Correct', 'Accuracy %', 'Minutes', 'Rounds', 'Level tests passed', 'XP', 'Last active'];
  const lines = [head].concat(rows.map(x => [x.s.name, x.s.rit.all, x.s.rit.oat, x.s.rit.num, x.s.rit.geo, x.s.rit.stat].concat(x.lv).concat([x.s.prof, x.s.mast, x.s.q, x.s.c, x.s.q ? Math.round(100 * x.s.c / x.s.q) : '', minutes(x.s.sec), x.s.rounds, (x.st.tests || []).filter(t_ => t_.pass).length, x.s.xp, x.s.updated ? x.s.updated.slice(0, 16).replace('T', ' ') : ''])));
  const csv = lines.map(l => l.map(v => { v = v === undefined || v === null ? '' : String(v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }).join(',')).join('\n');
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + csv], { type: 'text/csv' })); a.download = 'MAP Mastery ' + c.name + ' ' + today_() + '.csv'; a.click();
}

// ---- parent reports (printable evidence) ----
function reportsTab() {
  const rows = progressRows();
  return '<div class="panel noprint"><div class="ansrow"><label>Student <select class="sel" id="repSel"><option value="">Choose a student</option><option value="*">All students (one page each)</option>' + rows.map(x => '<option value="' + x.s.sid + '"' + (TD.rep === x.s.sid ? ' selected' : '') + '>' + esc(x.s.name) + '</option>').join('') + '</select></label><button class="btn primary" id="repPrint" style="margin-left:auto">Print / Save as PDF</button></div>' +
    '<div class="mx-small" style="margin-top:8px">Each report shows the student\'s MAP scores, current levels, skills mastered, every round with its date, and level tests. Type a comment in the dashed box before printing.</div></div><div id="repOut">' + (TD.rep ? reportHtml(TD.rep) : '') + '</div>';
}
function weekBars(rounds) {
  const wk = {}; rounds.forEach(r => { const k = isoWeek_(new Date(r.date + 'T12:00:00')); wk[k] = wk[k] || { n: 0, c: 0 }; wk[k].n += r.n; wk[k].c += r.c; });
  const keys = Object.keys(wk).sort().slice(-10); if (!keys.length) return '<div class="mx-small">No practice yet.</div>';
  const max = Math.max(...keys.map(k => wk[k].n)), W = 56;
  return '<svg class="wkbars" viewBox="0 0 ' + Math.max(420, keys.length * W + 40) + ' 170" role="img" aria-label="Questions per week">' + keys.map((k, i) => { const h = Math.round(110 * wk[k].n / max), x = 30 + i * W;
    return '<rect x="' + x + '" y="' + (130 - h) + '" width="36" height="' + h + '" rx="4" fill="#7c5cff"/><rect x="' + x + '" y="' + (130 - Math.round(110 * wk[k].c / max)) + '" width="36" height="' + Math.round(110 * wk[k].c / max) + '" rx="4" fill="#2ea043"/><text x="' + (x + 18) + '" y="' + (124 - h) + '" text-anchor="middle" font-size="12" fill="currentColor">' + wk[k].n + '</text><text x="' + (x + 18) + '" y="150" text-anchor="middle" font-size="11" fill="currentColor">' + k.slice(5) + '</text>'; }).join('') +
    '<text x="30" y="166" font-size="11" fill="currentColor">Purple: questions answered · Green: correct</text></svg>';
}
function reportHtml(sid) {
  if (sid === '*') return progressRows().map(x => reportHtml(x.s.sid)).join('');
  const d = TD.data, c = d.cls, s = d.students.find(x => x.sid === sid); if (!s) return '';
  const st = s.state || {}, info = ritInfo(c.grade, c.term, s.rit.all), rounds = d.rounds.filter(r => r.sid === sid).sort((a, b) => a.at.localeCompare(b.at));
  const mastered = Object.keys(st.sk || {}).filter(id => st.sk[id][3] && skillById(id)), prof = Object.keys(st.sk || {}).filter(id => st.sk[id][0] >= 85 && !st.sk[id][3] && skillById(id));
  const days = [...new Set(rounds.map(r => r.date))], firstD = rounds.length ? rounds[0].date : '–', lastD = rounds.length ? rounds[rounds.length - 1].date : '–';
  const growth = GROWTH[c.grade] || 0, target = s.rit.all && growth ? Number(s.rit.all) + growth : '';
  let h = '<article class="report"><header class="rep-h"><div><div class="rep-k">MAP Mastery · Progress report</div><h2>' + esc(s.name) + '</h2><div>' + esc(c.name) + ' · Grade ' + esc(c.grade) + ' · Teacher: ' + esc(c.teacher) + '</div></div><div class="rep-d">Printed ' + new Date().toLocaleDateString() + '<br>Practice from ' + firstD + ' to ' + lastD + '</div></header>';
  h += '<section><h3>MAP Growth scores (' + esc(c.term) + ')</h3><table class="tbl"><thead><tr><th>Overall RIT</th>' + AREAS.map(A => '<th>' + A.name + '</th>').join('') + '<th>National average (grade ' + esc(c.grade) + ')</th><th>Next MAP target*</th></tr></thead><tbody><tr><td><b>' + (s.rit.all || '–') + '</b>' + (info ? ' <span class="mx-small">(' + info.pct + 'th percentile)</span>' : '') + '</td>' + AREAS.map(A => '<td>' + (s.rit[A.k] || '–') + '</td>').join('') + '<td>' + (info ? info.mean : '–') + '</td><td>' + (target || '–') + '</td></tr></tbody></table></section>';
  h += '<section><h3>Current level in each MAP area</h3><div class="rep-lv">' + AREAS.map(A => { const b = st.lvl ? st.lvl[A.k] : undefined; return '<div style="--ac:' + A.color + '"><b>' + A.name + '</b><span>' + (b === undefined ? 'Not placed yet' : b >= BANDS.length ? 'All 6 levels passed' : 'Level ' + (b + 1) + ' of 6 · RIT ' + BANDS[b].label) + '</span></div>'; }).join('') + '</div></section>';
  h += '<section class="rep-2"><div><h3>Practice</h3><table class="tbl"><tbody><tr><td>Days practised</td><td><b>' + days.length + '</b></td></tr><tr><td>Rounds completed</td><td><b>' + rounds.length + '</b></td></tr><tr><td>Questions answered</td><td><b>' + (s.q || 0) + '</b></td></tr><tr><td>Accuracy</td><td><b>' + pct(s.c, s.q) + '</b></td></tr><tr><td>Time practising</td><td><b>' + minutes(s.sec) + ' min</b></td></tr><tr><td>Skills proficient / mastered</td><td><b>' + (s.prof || 0) + ' / ' + (s.mast || 0) + '</b></td></tr></tbody></table></div><div><h3>Questions per week</h3>' + weekBars(rounds) + '</div></section>';
  h += '<section><h3>Skills mastered</h3>' + (mastered.length ? '<ul class="rep-sk">' + mastered.map(id => { const k = skillById(id); return '<li>' + esc(en(k.titleKey)) + (k.std ? ' <span class="mx-small">' + k.std + '</span>' : '') + '</li>'; }).join('') + '</ul>' : '<div class="mx-small">None yet.</div>') +
    (prof.length ? '<h3>Skills proficient (to be confirmed by review)</h3><ul class="rep-sk">' + prof.map(id => '<li>' + esc(en(skillById(id).titleKey)) + '</li>').join('') + '</ul>' : '') + '</section>';
  const tests = (st.tests || []);
  if (tests.length) h += '<section><h3>Level tests</h3><table class="tbl"><thead><tr><th>Date</th><th>Area</th><th>Level</th><th>Score</th><th>Result</th></tr></thead><tbody>' + tests.map(t_ => '<tr><td>' + dayOf(t_.at) + '</td><td>' + (areaOf(t_.area) || { name: t_.area }).name + '</td><td>' + (t_.band + 1) + ' (RIT ' + (BANDS[t_.band] || { label: '' }).label + ')</td><td>' + t_.score + ' / ' + t_.of + '</td><td>' + (t_.pass ? 'Passed' : 'Not yet') + '</td></tr>').join('') + '</tbody></table></section>';
  h += '<section><h3>Record of every round</h3><table class="tbl rep-rounds"><thead><tr><th>Date and time</th><th>Activity</th><th>Area</th><th>Questions</th><th>Correct</th><th>Minutes</th></tr></thead><tbody>' +
    (rounds.length ? rounds.slice().reverse().map(r => '<tr><td>' + r.at.slice(0, 16).replace('T', ' ') + '</td><td>' + ({ feed: 'Feed round', skill: 'Skill practice', test: 'Level test', place: 'Warm-up' }[r.mode] || r.mode) + '</td><td>' + ((areaOf(r.area) || {}).short || '–') + '</td><td>' + r.n + '</td><td>' + r.c + '</td><td>' + Math.max(1, minutes(r.sec)) + '</td></tr>').join('') : '<tr><td colspan="6">No rounds yet.</td></tr>') + '</tbody></table></section>';
  h += '<section><h3>Teacher comment</h3><div class="rep-cm" contenteditable="true" aria-label="Teacher comment"></div></section><footer class="mx-small">*Target = current RIT + typical fall-to-spring growth for grade ' + esc(c.grade) + ' (NWEA 2025 norms). Skill levels are practice levels in MAP Mastery, not official NWEA scores. MAP Growth is a trademark of NWEA (HMH), which is not affiliated with this site.</footer></article>';
  return h;
}

// ---- roster & PINs ----
function rosterTab() {
  const d = TD.data;
  return '<div class="panel"><div class="ansrow"><h3 style="margin:0">Roster and PIN cards</h3><button class="btn ghost" id="tEdit" style="margin-left:auto">Add students / update MAP scores</button><button class="btn primary" id="tCards">Print PIN cards</button></div>' +
    '<table class="tbl"><thead><tr><th>Student</th><th>PIN</th><th>RIT</th>' + AREAS.map(A => '<th>' + A.short + '</th>').join('') + '<th></th></tr></thead><tbody>' +
    d.students.map(s => '<tr><td>' + esc(s.name) + '</td><td class="pinc">' + esc(s.pin) + '</td><td>' + (s.rit.all || '–') + '</td>' + AREAS.map(A => '<td>' + (s.rit[A.k] || '–') + '</td>').join('') + '<td><button class="x" data-rm="' + s.sid + '" title="Remove from class">✕</button></td></tr>').join('') + '</tbody></table>' +
    '<div class="ansrow" style="margin-top:14px"><button class="btn ghost" id="tClose">' + (d.cls.status === 'open' ? 'Close class (students can no longer sign in)' : 'Reopen class') + '</button></div></div>';
}
function pinCards() {
  const d = TD.data, url = joinUrl(d.cls.code), qr = qrSvg(url);
  const w = window.open('', '_blank'); if (!w) return alert('Allow pop-ups to print the PIN cards.');
  w.document.write('<!doctype html><title>PIN cards ' + esc(d.cls.name) + '</title><style>body{font-family:system-ui,sans-serif;margin:12mm}.g{display:grid;grid-template-columns:1fr 1fr;gap:6mm}.c{border:1.5px dashed #999;border-radius:10px;padding:10px 12px;display:flex;gap:12px;align-items:center;break-inside:avoid}.c svg{width:26mm;height:26mm}.n{font-weight:800;font-size:17px}.k{font:800 22px ui-monospace,monospace;letter-spacing:.15em}.s{font-size:12px;color:#555}</style>' +
    '<div class="g">' + d.students.map(s => '<div class="c">' + qr + '<div><div class="s">MAP Mastery · ' + esc(d.cls.name) + '</div><div class="n">' + esc(s.name) + '</div><div class="s">Class code</div><div class="k">' + d.cls.code + '</div><div class="s">Your PIN</div><div class="k">' + esc(s.pin) + '</div></div></div>').join('') + '</div><script>print()<\/script>');
  w.document.close();
}
function board() {
  const c = TD.data.cls, el = document.createElement('div'); el.className = 'boardview';
  el.innerHTML = '<button class="f-x" aria-label="Close">×</button><div class="bv-in"><div class="bv-qr">' + qrSvg(joinUrl(c.code)) + '</div><div><div class="bv-k">Scan, or open the MAP Mastery page and type</div><div class="bv-code">' + c.code + '</div><div class="bv-k">' + esc(c.name) + ' · pick your name · type your PIN</div></div></div>';
  document.body.appendChild(el); const close = () => { el.remove(); document.removeEventListener('keydown', esc_); }, esc_ = e => { if (e.key === 'Escape') close(); }; el.querySelector('.f-x').onclick = close; document.addEventListener('keydown', esc_);
}

// roster editor: paste from Excel or upload the MAP export
function parseRoster(text) {
  const lines = String(text || '').split(/\r?\n/).filter(l => l.trim()); if (!lines.length) return [];
  const sep = lines[0].includes('\t') ? '\t' : lines[0].includes(';') ? ';' : ',';
  const split = l => { const out = []; let cur = '', q = false; for (const ch of l) { if (ch === '"') q = !q; else if (ch === sep && !q) { out.push(cur); cur = ''; } else cur += ch; } out.push(cur); return out.map(x => x.trim()); };
  const head = split(lines[0]).map(h => h.toLowerCase());
  const hasHead = head.some(h => /name|student|rit|score|algebra|geometry/.test(h));
  const col = re => head.findIndex(h => re.test(h));
  let ix = { name: 0, rit: 1, oat: 2, num: 3, geo: 4, stat: 5, fn: -1, ln: -1 };
  if (hasHead) {
    ix = { name: col(/student.*name|^name$|full name/), fn: col(/first/), ln: col(/last/),
      rit: col(/^(rit|overall|math rit|test rit|rit score)|test ?ritscore|overall rit/), oat: col(/algebra|operations/), num: col(/number|real/), geo: col(/geometry/), stat: col(/statistic|probability|data/) };
    if (ix.rit < 0) ix.rit = head.findIndex(h => /rit/.test(h) && !/(se|error|range|growth|projected|percentile|goal)/.test(h));
    if (ix.name < 0 && ix.fn < 0) ix.name = col(/name|student/);
  }
  return lines.slice(hasHead ? 1 : 0).map(l => { const v = split(l), g = i => i >= 0 ? v[i] || '' : '';
    const name = ix.fn >= 0 && ix.ln >= 0 ? (g(ix.fn) + ' ' + g(ix.ln)).trim() : g(ix.name);
    const n = x => { const m = String(x || '').match(/\d{3}/); return m ? Number(m[0]) : ''; };
    return { name, rit: n(g(ix.rit)), oat: n(g(ix.oat)), num: n(g(ix.num)), geo: n(g(ix.geo)), stat: n(g(ix.stat)) }; }).filter(x => x.name && x.name.length >= 2);
}
function rosterEditor(cls) {
  curView = 'teacher'; rerender = () => rosterEditor(cls); clearInterval(TD.timer);
  const c = cls || { name: '', grade: '9', term: 'winter' };
  let parsed = [];
  app.innerHTML = '<div class="panel"><button class="backbtn" id="rBack">← Back</button><h2 style="margin-top:0">' + (cls ? 'Update ' + esc(c.name) : 'New MAP class') + '</h2>' +
    '<div class="ansrow"><label>Class name <input class="mx-txt" id="rName" value="' + esc(c.name) + '" placeholder="e.g. 9B4" maxlength="24"></label><label>Grade <select class="sel" id="rGrade">' + ['6', '7', '8', '9', '10', '11', '12'].map(g => '<option' + (String(c.grade) === g ? ' selected' : '') + '>' + g + '</option>').join('') + '</select></label><label>MAP term of these scores <select class="sel" id="rTerm">' + ['fall', 'winter', 'spring'].map(x => '<option' + (c.term === x ? ' selected' : '') + '>' + x + '</option>').join('') + '</select></label></div>' +
    '<h3>Students and MAP scores</h3><div class="mx-small">Paste from Excel (one student per row): <b>Name, Overall RIT, Algebra (OAT), Number, Geometry, Statistics</b>. A header row from the MAP export is fine: the columns are found by name. Scores can be blank; students without scores take a 5-question warm-up per area. ' + (cls ? 'Existing students keep their PINs; matching names update their scores.' : '') + '</div>' +
    '<textarea class="code" id="rPaste" placeholder="Ali Hassan&#9;205&#9;208&#9;199&#9;210&#9;203"></textarea><div class="ansrow"><input type="file" id="rFile" accept=".csv,.xlsx,.xls"><span class="mx-small">or upload the MAP export (CSV or Excel)</span></div>' +
    '<div id="rPrev"></div><div class="ansrow" style="margin-top:14px"><button class="btn primary" id="rSave">Save class</button><span class="mx-small" id="rMsg"></span></div></div>';
  const prev = () => { parsed = parseRoster(document.getElementById('rPaste').value);
    document.getElementById('rPrev').innerHTML = parsed.length ? '<div class="scroll"><table class="tbl"><thead><tr><th>Name</th><th>RIT</th>' + AREAS.map(A => '<th>' + A.short + '</th>').join('') + '</tr></thead><tbody>' + parsed.map(p => '<tr><td>' + esc(p.name) + '</td><td>' + (p.rit || '–') + '</td><td>' + (p.oat || '–') + '</td><td>' + (p.num || '–') + '</td><td>' + (p.geo || '–') + '</td><td>' + (p.stat || '–') + '</td></tr>').join('') + '</tbody></table></div><div class="mx-small">' + parsed.length + ' students found.</div>' : ''; };
  document.getElementById('rPaste').oninput = prev;
  document.getElementById('rBack').onclick = () => cls ? classView() : (TD.classes ? classList() : loadClasses());
  document.getElementById('rFile').onchange = async e => {
    const f = e.target.files[0]; if (!f) return;
    try {
      let text;
      if (/\.xlsx?$/i.test(f.name)) { if (typeof XLSX === 'undefined') return alert('The Excel reader did not load. Save the file as CSV and upload that.'); const wb = XLSX.read(await f.arrayBuffer(), { type: 'array' }); text = XLSX.utils.sheet_to_csv(wb.Sheets[wb.SheetNames[0]]); }
      else text = await f.text();
      document.getElementById('rPaste').value = text; prev();
    } catch (err) { alert('Could not read that file.'); }
  };
  document.getElementById('rSave').onclick = async () => {
    const msg = document.getElementById('rMsg'), name = document.getElementById('rName').value.trim();
    if (!name) { msg.textContent = 'Type the class name.'; return; }
    if (!cls && !parsed.length) { msg.textContent = 'Paste at least one student.'; return; }
    msg.textContent = 'Saving…';
    let r; try { r = await tapi({ a: 'map-save', code: cls ? cls.code : '', name, grade: document.getElementById('rGrade').value, term: document.getElementById('rTerm').value, students: parsed }); } catch (e) { r = { ok: false, error: 'Could not reach the school server.' }; }
    if (!r.ok) { msg.textContent = r.error || 'Could not save. The school server may need the latest Code.gs.'; return; }
    TD.cur = r.cls.code; TD.data = r; TD.tab = 'roster'; TD.classes = null; classView();
  };
}
function bindTab(p) {
  const on = (id, f) => { const el = p.querySelector('#' + id); if (el) el.onclick = f; };
  on('tCsv', csvDownload);
  on('tCards', pinCards);
  on('tEdit', () => rosterEditor(TD.data.cls));
  on('repPrint', () => window.print());
  on('tClose', async () => { const r = await tapi({ a: TD.data.cls.status === 'open' ? 'map-close' : 'map-reopen', code: TD.cur }); if (r.ok) { TD.data = r; classView(); } });
  const rs = p.querySelector('#repSel'); if (rs) rs.onchange = () => { TD.rep = rs.value; document.getElementById('repOut').innerHTML = TD.rep ? reportHtml(TD.rep) : ''; };
  p.querySelectorAll('[data-rep]').forEach(b => b.onclick = () => { TD.rep = b.dataset.rep; TD.tab = 'reports'; app.querySelectorAll('[data-tab]').forEach(x => x.setAttribute('aria-selected', x.dataset.tab === 'reports')); paintTab(); });
  p.querySelectorAll('[data-rm]').forEach(b => b.onclick = async () => {
    if (!b.dataset.armed) { b.dataset.armed = 1; b.textContent = 'Remove?'; return; }
    const r = await tapi({ a: 'map-save', code: TD.cur, name: TD.data.cls.name, grade: TD.data.cls.grade, term: TD.data.cls.term, students: [], remove: [b.dataset.rm] });
    if (r.ok) { TD.data = r; paintTab(); }
  });
}
