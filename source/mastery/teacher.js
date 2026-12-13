// ---------- Student: progress code ----------
function encodeProgress(sid) {
  const skills = {};
  for (const id in state.skills) { const p = state.skills[id]; skills[id] = [p.score, p.answered, p.correct, p.seconds]; }
  const obj = { v: 1, sid, t: Date.now(), s: skills, d: state.diag ? state.diag.results : null };
  return 'OM1.' + btoa(unescape(encodeURIComponent(JSON.stringify(obj))));
}
function decodeProgress(code) {
  try {
    code = code.trim(); if (!code.startsWith('OM1.')) return null;
    const o = JSON.parse(decodeURIComponent(escape(atob(code.slice(4)))));
    return o && o.sid ? o : null;
  } catch (e) { return null; }
}
function shareCard() {
  return '<div class="panel" style="margin-top:26px"><h2 style="margin-top:0">' + t('share_title') + '</h2><div>' + t('share_intro') + '</div>' +
    '<div class="ansrow" style="margin-top:14px"><input class="mx-txt" id="sid" placeholder="' + T.en.your_id + '" value="' + esc(state.sid || '') + '"><button class="btn primary" id="mkcode">' + T.en.make_code + '</button></div>' +
    '<div id="codeOut"></div></div>';
}
function bindShare() {
  const b = document.getElementById('mkcode'); if (!b) return;
  b.onclick = () => {
    const sid = document.getElementById('sid').value.trim(); if (!sid) { document.getElementById('sid').focus(); return; }
    state.sid = sid; save();
    const code = encodeProgress(sid);
    document.getElementById('codeOut').innerHTML = '<textarea class="code" id="codeTxt" readonly>' + code + '</textarea><button class="btn ghost" id="cp">' + T.en.copy + '</button>';
    document.getElementById('cp').onclick = () => copyText(code, document.getElementById('cp'), T.en.copied);
  };
}
function copyText(text, btn, done) {
  const ok = () => { const o = btn.textContent; btn.textContent = done || 'Copied!'; setTimeout(() => btn.textContent = o, 1500); };
  try { navigator.clipboard.writeText(text).then(ok, () => { fallbackCopy(text); ok(); }); } catch (e) { fallbackCopy(text); ok(); }
}
function fallbackCopy(text) { const ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); } catch (e) {} ta.remove(); }

// ---------- Teacher dashboard ----------
const TSTORE = 'omegaTeacher.v1';
let ts = { classes: [], cur: null };
try { const s = JSON.parse(localStorage.getItem(TSTORE)); if (s) ts = s; } catch (e) {}
const tsave = () => { try { localStorage.setItem(TSTORE, JSON.stringify(ts)); } catch (e) {} };
// NWEA MAP Growth 2025 mathematics student achievement norms (mean, SD)
const NORMS = {
  6: { fall: [210, 16], winter: [216, 17], spring: [220, 18] }, 7: { fall: [217, 17], winter: [221, 18], spring: [224, 19] },
  8: { fall: [222, 18], winter: [226, 19], spring: [229, 20] }, 9: { fall: [225, 18], winter: [227, 19], spring: [229, 21] },
  10: { fall: [227, 19], winter: [229, 20], spring: [231, 22] }, 11: { fall: [229, 20], winter: [231, 22], spring: [233, 23] },
  12: { fall: [228, 21], winter: [230, 22], spring: [231, 23] } };
const GROUPS = [
  { k: 'Well below', c: '#d64541', min: -Infinity }, { k: 'Below', c: '#f5a623', min: -1 },
  { k: 'On level', c: '#2ea043', min: -0.25 }, { k: 'Above', c: '#00968a', min: 0.75 } ];
const START = {
  8: [['fractions', 'two-step'], ['two-step', 'fractions'], ['two-step', 'pythagoras'], ['pythagoras', 'both-sides']],
  9: [['fractions', 'two-step'], ['both-sides', 'g9-ineq'], ['g9-intercepts', 'g9-pointslope'], ['g9-inverse', 'g9-sequences']],
  10: [['fractions', 'two-step'], ['both-sides', 'slope'], ['slope', 'pythagoras'], ['pythagoras', 'slope']] };
function normCdf(z) { const t = 1 / (1 + 0.2316419 * Math.abs(z)); const d = 0.3989423 * Math.exp(-z * z / 2); const p = d * t * (0.3193815 + t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274)))); return z > 0 ? 1 - p : p; }
function ritInfo(cls, rit) {
  if (rit === '' || rit == null || isNaN(rit)) return null;
  const [m, sd] = NORMS[cls.grade][cls.term];
  const z = (rit - m) / sd;
  let gi = 0; GROUPS.forEach((g, i) => { if (z >= g.min) gi = i; });
  return { diff: Math.round(rit - m), pct: Math.max(1, Math.min(99, Math.round(100 * normCdf(z)))), gi, mean: m };
}
const curClass = () => ts.classes.find(c => c.id === ts.cur);
const shortTitle = id => T.en[skillById(id).titleKey];

function teacher() {
  curView = 'teacher';
  stopTimer(); rerender = teacher; header();
  const cls = curClass();
  let h = '<div class="panel"><button class="backbtn" id="back">← Student view</button><h2 style="margin-top:4px">Teacher dashboard · MAP scores</h2>' +
    '<div class="mx-small">Everything you enter stays in this browser on this device. Nothing is uploaded to any server.</div>' +
    '<div class="ansrow" style="margin-top:16px"><select id="clsSel" class="sel">' + (ts.classes.length ? '' : '<option value="">No classes yet</option>') +
    ts.classes.map(c => '<option value="' + c.id + '"' + (c.id === ts.cur ? ' selected' : '') + '>' + esc(c.name) + '</option>').join('') + '</select>' +
    '<input class="mx-txt" id="newName" placeholder="New class name, e.g. 9B4"><button class="btn primary" id="newCls">Add class</button></div></div>';
  if (cls) h += classView(cls);
  app.innerHTML = h;
  document.getElementById('back').onclick = home;
  document.getElementById('clsSel').onchange = e => { ts.cur = e.target.value; tsave(); teacher(); };
  document.getElementById('newCls').onclick = () => {
    const n = document.getElementById('newName').value.trim(); if (!n) return document.getElementById('newName').focus();
    const g = (n.match(/^(\d{1,2})/) || [])[1];
    const c = { id: 'c' + Date.now(), name: n, grade: NORMS[g] ? +g : 9, term: 'fall', students: [], progress: {} };
    ts.classes.push(c); ts.cur = c.id; tsave(); teacher();
  };
  if (cls) bindClass(cls);
}

function classView(cls) {
  const rows = cls.students.map(s => ({ s, r: ritInfo(cls, s.rit), p: cls.progress[s.sid] }));
  const withRit = rows.filter(x => x.r);
  const avg = withRit.length ? Math.round(withRit.reduce((a, x) => a + Number(x.s.rit), 0) / withRit.length) : '–';
  const below = withRit.filter(x => x.r.gi <= 1).length;
  const [m] = NORMS[cls.grade][cls.term];
  let h = '<div class="panel" style="margin-top:16px"><div class="ansrow">' +
    '<label>Grade <select id="grade" class="sel">' + Object.keys(NORMS).map(g => '<option' + (+g === cls.grade ? ' selected' : '') + '>' + g + '</option>').join('') + '</select></label>' +
    '<label>MAP term <select id="term" class="sel">' + ['fall', 'winter', 'spring'].map(x => '<option' + (x === cls.term ? ' selected' : '') + '>' + x + '</option>').join('') + '</select></label>' +
    '<button class="btn ghost" id="delCls" style="margin-left:auto">Delete class</button></div>' +
    '<div class="kpis"><div><b>' + cls.students.length + '</b>students</div><div><b>' + avg + '</b>class average RIT</div><div><b>' + m + '</b>national average (grade ' + cls.grade + ', ' + cls.term + ')</div><div><b>' + below + '</b>below or well below</div><div><b>' + Object.keys(cls.progress).length + '</b>progress codes received</div></div></div>';

  h += '<div class="panel" style="margin-top:16px"><h3 style="margin-top:0">1. Add MAP scores</h3>' +
    '<div class="tgrid"><div><b>Upload a file</b><div class="mx-small">CSV or Excel export from MAP. I look for columns with the student ID, name and RIT score.</div><input type="file" id="file" accept=".csv,.xlsx,.xls" style="margin-top:10px"></div>' +
    '<div><b>Paste from Excel</b><div class="mx-small">One student per line: ID, name, RIT (tab or comma separated).</div><textarea id="paste" class="code" placeholder="1001&#9;Ali Hassan&#9;214"></textarea><button class="btn ghost" id="pasteBtn">Add pasted rows</button></div>' +
    '<div><b>Type one student</b><div class="ansrow" style="margin-top:8px"><input class="mx-txt" id="mId" placeholder="ID"><input class="mx-txt" id="mName" placeholder="Name"><input class="mx-txt" id="mRit" placeholder="RIT" inputmode="numeric" style="width:90px"><button class="btn ghost" id="mAdd">Add</button></div></div></div>' +
    '<div id="upMsg" class="mx-small" style="margin-top:10px"></div></div>';

  h += '<div class="panel" style="margin-top:16px"><h3 style="margin-top:0">2. Add student progress codes</h3><div class="mx-small">Students make a code on the home page (bottom) and send it to you on Teams. Paste one or many codes here; they are matched by student ID.</div>' +
    '<textarea id="codes" class="code" placeholder="OM1.eyJ2Ijox..."></textarea><button class="btn ghost" id="codesBtn">Add codes</button><div id="codeMsg" class="mx-small" style="margin-top:8px"></div></div>';

  h += '<div class="panel" style="margin-top:16px"><div class="ansrow"><h3 style="margin:0">3. Class overview</h3><button class="btn ghost" id="csv" style="margin-left:auto">Download CSV</button><button class="btn ghost" id="csvCopy">Copy table</button></div>';
  if (!rows.length) h += '<div class="mx-small" style="margin-top:12px">Add students above to see the overview.</div>';
  else {
    h += '<div class="scroll"><table class="tbl"><thead><tr><th>ID</th><th>Name</th><th>RIT</th><th>vs avg</th><th>%ile*</th><th>Group</th><th>Start with</th><th>Mastered</th><th>Questions</th><th></th></tr></thead><tbody>';
    rows.sort((a, b) => (a.s.rit === '' ? 999 : a.s.rit) - (b.s.rit === '' ? 999 : b.s.rit)).forEach(({ s, r, p }) => {
      const g = r ? GROUPS[r.gi] : null;
      const start = r ? START[Math.min(10, Math.max(8, cls.grade))][r.gi].map(shortTitle).join('; ') : '–';
      let mast = '–', qs = '–';
      if (p) { const v = Object.values(p.s); mast = v.filter(x => x[0] >= 80).length + ' / ' + SKILLS.length; qs = v.reduce((a, x) => a + x[1], 0); }
      h += '<tr><td>' + esc(s.sid) + '</td><td>' + esc(s.name) + '</td><td><input class="rit" data-sid="' + esc(s.sid) + '" value="' + esc(s.rit) + '" inputmode="numeric"></td>' +
        '<td>' + (r ? (r.diff > 0 ? '+' : '') + r.diff : '–') + '</td><td>' + (r ? r.pct : '–') + '</td>' +
        '<td>' + (g ? '<span class="lvl" style="background:' + g.c + '">' + g.k + '</span>' : '–') + '</td><td class="mx-small">' + start + '</td><td>' + mast + '</td><td>' + qs + '</td>' +
        '<td><button class="x" data-del="' + esc(s.sid) + '" aria-label="Remove">✕</button></td></tr>';
    });
    h += '</tbody></table></div><div class="mx-small" style="margin-top:8px">*Approximate percentile from NWEA MAP Growth 2025 maths norms for grade ' + cls.grade + ' (' + cls.term + '). Groups: Well below = more than 1 SD under the average, Below = 0.25–1 SD under, On level = within 0.25 SD under to 0.75 SD over, Above = more than 0.75 SD over.</div>';
    // heatmap
    const withP = rows.filter(x => x.p);
    if (withP.length) {
      h += '<h3>Skill heatmap</h3><div class="scroll"><table class="tbl heat"><thead><tr><th>Student</th>' + SKILLS.map(sk => '<th>' + shortTitle(sk.id) + '</th>').join('') + '<th>Diagnostic</th></tr></thead><tbody>';
      withP.forEach(({ s, p }) => {
        h += '<tr><td>' + esc(s.name || s.sid) + '</td>' + SKILLS.map(sk => { let v = p.s[sk.id]; if (v && !v[1]) v = null; const sc = v ? v[0] : 0; return '<td style="background:' + (v ? barColor(sc) : '#f0f2f6') + ';color:' + (v ? '#fff' : '#99a') + '">' + (v ? sc : '–') + '</td>'; }).join('') +
          '<td class="mx-small">' + (p.d ? Object.entries(p.d).map(([k, l]) => shortTitle(k) + ': ' + T.en['lvl' + l]).join('<br>') : '–') + '</td></tr>';
      });
      h += '</tbody></table></div><div class="mx-small">Mastery score per skill (0–100). Codes received: latest per student.</div>';
    }
  }
  return h + '</div>';
}

function addStudents(cls, list) {
  let added = 0, updated = 0;
  list.forEach(({ sid, name, rit }) => {
    sid = String(sid || '').trim(); name = String(name || '').trim();
    if (!sid && !name) return; if (!sid) sid = name;
    const r = rit === '' || rit == null ? '' : Math.round(Number(String(rit).replace(/[^\d.]/g, '')));
    const ex = cls.students.find(s => s.sid === sid);
    if (ex) { if (name) ex.name = name; if (r !== '' && !isNaN(r)) ex.rit = r; updated++; }
    else { cls.students.push({ sid, name, rit: isNaN(r) ? '' : r }); added++; }
  });
  tsave(); return added + ' added, ' + updated + ' updated.';
}

function rowsFromObjects(objs) {
  if (!objs.length) return [];
  const keys = Object.keys(objs[0]);
  const find = re => keys.find(k => re.test(k));
  const idK = find(/student\s*id|^id$|studentid|code/i);
  const ritK = keys.find(k => /rit/i.test(k) && !/(se|error|range|growth|projected|percentile)/i.test(k)) || find(/score/i);
  const fn = find(/first/i), ln = find(/last/i), nm = find(/name/i);
  return objs.map(o => ({ sid: idK ? o[idK] : '', name: fn && ln ? (o[fn] + ' ' + o[ln]).trim() : nm ? o[nm] : '', rit: ritK ? o[ritK] : '' }));
}
function parseCsv(text) {
  const lines = text.split(/\r?\n/).filter(l => l.trim());
  const sep = lines[0].includes('\t') ? '\t' : ',';
  const split = l => { const out = []; let cur = '', q = false; for (const ch of l) { if (ch === '"') q = !q; else if (ch === sep && !q) { out.push(cur); cur = ''; } else cur += ch; } out.push(cur); return out.map(x => x.trim()); };
  const head = split(lines[0]);
  return lines.slice(1).map(l => { const v = split(l); const o = {}; head.forEach((h, i) => o[h] = v[i] ?? ''); return o; });
}

function bindClass(cls) {
  const msg = t => document.getElementById('upMsg').textContent = t;
  document.getElementById('grade').onchange = e => { cls.grade = +e.target.value; tsave(); teacher(); };
  document.getElementById('term').onchange = e => { cls.term = e.target.value; tsave(); teacher(); };
  document.getElementById('delCls').onclick = e => {
    if (!e.target.dataset.armed) { e.target.dataset.armed = 1; e.target.textContent = 'Click again to delete'; return; }
    ts.classes = ts.classes.filter(c => c !== cls); ts.cur = ts.classes[0] ? ts.classes[0].id : null; tsave(); teacher();
  };
  document.getElementById('file').onchange = async e => {
    const f = e.target.files[0]; if (!f) return;
    try {
      let objs;
      if (/\.xlsx?$/i.test(f.name)) {
        if (typeof XLSX === 'undefined') return msg('Excel reader did not load. Save the file as CSV and upload that instead.');
        const wb = XLSX.read(await f.arrayBuffer(), { type: 'array' });
        objs = XLSX.utils.sheet_to_json(wb.Sheets[wb.SheetNames[0]], { defval: '' });
      } else objs = parseCsv(await f.text());
      const rows = rowsFromObjects(objs);
      if (!rows.length) return msg('No rows found in that file.');
      const r = addStudents(cls, rows); teacher(); msg(r);
    } catch (err) { msg('Could not read that file: ' + err.message); }
  };
  document.getElementById('pasteBtn').onclick = () => {
    const lines = document.getElementById('paste').value.split(/\r?\n/).filter(l => l.trim());
    const rows = lines.map(l => { const v = l.split(/\t|,/).map(x => x.trim()); return v.length >= 3 ? { sid: v[0], name: v[1], rit: v[2] } : { sid: v[0], name: v[0], rit: v[1] }; })
      .filter(r => !/rit|score/i.test(r.rit));
    const r = addStudents(cls, rows); teacher(); msg(r);
  };
  document.getElementById('mAdd').onclick = () => {
    const r = addStudents(cls, [{ sid: document.getElementById('mId').value, name: document.getElementById('mName').value, rit: document.getElementById('mRit').value }]);
    teacher(); msg(r);
  };
  document.getElementById('codesBtn').onclick = () => {
    let ok = 0, bad = 0, newS = 0;
    document.getElementById('codes').value.split(/\s+/).filter(Boolean).forEach(c => {
      const p = decodeProgress(c); if (!p) { bad++; return; }
      const prev = cls.progress[p.sid]; if (!prev || prev.t <= p.t) cls.progress[p.sid] = p;
      if (!cls.students.find(s => s.sid === p.sid)) { cls.students.push({ sid: p.sid, name: '', rit: '' }); newS++; }
      ok++;
    });
    tsave(); teacher();
    document.getElementById('codeMsg').textContent = ok + ' code(s) added' + (newS ? ', ' + newS + ' new student(s) created' : '') + (bad ? ', ' + bad + ' not recognised' : '') + '.';
  };
  app.querySelectorAll('input.rit').forEach(i => i.onchange = () => { const s = cls.students.find(x => x.sid === i.dataset.sid); const v = i.value.trim(); s.rit = v === '' ? '' : Math.round(Number(v)); tsave(); teacher(); });
  app.querySelectorAll('[data-del]').forEach(b => b.onclick = () => { cls.students = cls.students.filter(s => s.sid !== b.dataset.del); delete cls.progress[b.dataset.del]; tsave(); teacher(); });
  const csv = () => {
    const head = ['ID', 'Name', 'RIT', 'Diff from national avg', 'Approx percentile', 'Group', 'Start with', ...SKILLS.map(s => shortTitle(s.id)), 'Questions answered'];
    const lines = [head];
    cls.students.forEach(s => {
      const r = ritInfo(cls, s.rit), p = cls.progress[s.sid];
      lines.push([s.sid, s.name, s.rit, r ? r.diff : '', r ? r.pct : '', r ? GROUPS[r.gi].k : '', r ? START[Math.min(10, Math.max(8, cls.grade))][r.gi].map(shortTitle).join('; ') : '',
        ...SKILLS.map(sk => p && p.s[sk.id] ? p.s[sk.id][0] : ''), p ? Object.values(p.s).reduce((a, x) => a + x[1], 0) : '']);
    });
    return lines.map(l => l.map(v => /[",\n]/.test(String(v)) ? '"' + String(v).replace(/"/g, '""') + '"' : v).join(',')).join('\n');
  };
  if (document.getElementById('csv')) document.getElementById('csv').onclick = () => {
    try { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv()], { type: 'text/csv' })); a.download = cls.name.replace(/[^\w-]+/g, '_') + '_omega.csv'; document.body.appendChild(a); a.click(); a.remove(); } catch (e) {}
  };
  document.getElementById('csvCopy').onclick = e => copyText(csv(), e.target, 'Copied! Paste into Excel.');
}
