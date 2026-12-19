// ===== MAP Mastery: student model (pure logic, no DOM) =====
// Bayesian Knowledge Tracing per skill, levels = RIT bands per MAP area, spaced review, interleaved rounds, XP.
const MM = {
  STORE: 'mapMastery.v1',
  BKT: { S: 0.1, T: 0.12, G: { int: 0.12, dec: 0.12, frac: 0.08, form: 0.06 } },
  MIN_N: 4,                      // a skill needs at least 4 answers before it can count as proficient
  PROF: 0.85, MAST: 0.95, FAMILIAR: 0.6,
  ROUND: 10, TEST_N: 10, TEST_PASS: 8,
  REVIEW_GAPS: [1, 3, 6],        // sessions until the next review
  RAPID_SEC: 4,                  // an answer faster than this is a "rapid guess" (no XP)
};
const today_ = () => { const t = new Date(); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); };
const isoWeek_ = d => { const t = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate())); const day = t.getUTCDay() || 7; t.setUTCDate(t.getUTCDate() + 4 - day); const y = new Date(Date.UTC(t.getUTCFullYear(), 0, 1)); return t.getUTCFullYear() + '-W' + String(Math.ceil(((t - y) / 864e5 + 1) / 7)).padStart(2, '0'); };

function newState() {
  return { v: 1, lang: 'off', sound: true, voice: true, me: null, sk: {}, lvl: {}, placed: {}, xp: 0, wk: {}, sess: { n: 0, day: '' },
    tests: [], queue: [], rounds: 0, q: 0, c: 0, sec: 0, best: 0, lastArea: '' };
}
function loadState() {
  let s = null; try { s = JSON.parse(localStorage.getItem(MM.STORE)); } catch (e) {}
  if (!s) {
    s = newState();
    try { // bring over scores from the earlier Omega Mastery (0–100 score → probability)
      const old = JSON.parse(localStorage.getItem('omegaMastery.v1'));
      if (old && old.skills) for (const id in old.skills) { const o = old.skills[id]; if (SKILLS.find(x => x.id === id)) s.sk[id] = { p: Math.min(0.97, (o.score || 0) / 100 * 0.97), n: o.answered || 0, c: o.correct || 0, h: 0, sec: o.seconds || 0, run: 0, rv: 0, due: 0, m: 0 }; }
      if (old && old.lang) s.lang = old.lang;
    } catch (e) {}
  }
  return Object.assign(newState(), s);
}
function saveState(s) { try { localStorage.setItem(MM.STORE, JSON.stringify(s)); } catch (e) {} }

// ---- per-skill knowledge ----
function areaBand(s, area) { return s.lvl[area] === undefined ? -1 : s.lvl[area]; }
function prior(s, skill) {
  if (!skill.map) return 0.1;
  const b = areaBand(s, skill.areaK); if (b < 0) return 0.2;
  const d = skill.band - b;
  return d <= -2 ? 0.85 : d === -1 ? 0.7 : d === 0 ? 0.3 : d === 1 ? 0.12 : 0.05;
}
function sk(s, id) {
  if (!s.sk[id]) { const skill = SKILLS.find(x => x.id === id); s.sk[id] = { p: prior(s, skill), n: 0, c: 0, h: 0, sec: 0, run: 0, wr: 0, rv: 0, due: 0, m: 0 }; }
  return s.sk[id];
}
function bktUpdate(p, correct, type, hint) {
  const { S, T } = MM.BKT, G = MM.BKT.G[type] || 0.08;
  if (hint) return correct ? Math.min(0.99, p + (1 - p) * T * 0.6) : p;   // a hinted answer is weak evidence: only learning, no proof
  const post = correct ? p * (1 - S) / (p * (1 - S) + (1 - p) * G) : p * S / (p * S + (1 - p) * (1 - G));
  return Math.min(0.995, post + (1 - post) * T);
}
const isProf = k => !!k && (k.m || (k.p >= MM.PROF && k.n >= MM.MIN_N));
const levelOf = k => k.m ? 'mast' : isProf(k) ? 'prof' : k.p >= MM.FAMILIAR ? 'fam' : k.n ? 'start' : 'none';
const shownP = k => isProf(k) ? k.p : Math.min(k.p, 0.84);
const score100 = k => Math.round(shownP(k) * 100);
function diffFor(k, review) { if (review) return k.p > 0.9 ? 3 : 2; return k.p < 0.45 ? 1 : k.p < 0.8 ? 2 : 3; }

// ---- levels (one RIT band per area) ----
function placeFromRit(s, rit) {
  AREAS.forEach(A => {
    const r = rit && (rit[A.k] || rit.all); const b = bandOfRit(r);
    if (b >= 0 && !s.placed[A.k]) { s.lvl[A.k] = Math.min(5, b); s.placed[A.k] = 'map'; }
  });
}
function bandSkills(area, band) { return mapSkills(area, band); }
function bandStatus(s, area, band) {
  const list = bandSkills(area, band), prof = list.filter(x => isProf(sk(s, x.id))).length;
  return { list, prof, need: Math.ceil(list.length * 0.8), ready: list.length > 0 && prof >= Math.ceil(list.length * 0.8) };
}
function areaProgress(s, area) {   // 0–100 across bands 0..5 for the progress ring
  const b = areaBand(s, area); if (b < 0) return 0;
  if (b >= BANDS.length) return 100;
  const st = bandStatus(s, area, b);
  return Math.round(100 * (b + st.prof / Math.max(1, st.list.length)) / BANDS.length);
}
function testReady(s, area) { const b = areaBand(s, area); return b >= 0 && b < BANDS.length && bandStatus(s, area, b).ready; }

// ---- sessions, weeks, XP ----
function touchSession(s) {
  const d = today_();
  if (s.sess.day !== d) { s.sess.n++; s.sess.day = d; }
  const w = isoWeek_(new Date()); s.wk[w] = (s.wk[w] || 0);
}
function weekStreak(s) {
  let n = 0; const d = new Date();
  for (let i = 0; i < 60; i++) { const w = isoWeek_(new Date(d.getTime() - i * 7 * 864e5)); if (s.wk[w] > 0) n++; else if (i > 0) break; }
  return n;
}

// ---- choosing what comes next (the "For You" feed, built for learning) ----
function prereqGap(s, skill) {
  for (const id of skill.pre || []) { const p = SKILLS.find(x => x.id === id); if (p && sk(s, id).p < MM.FAMILIAR) return p; }
  return null;
}
function learnSkill(s, area, prevId) {
  const b = areaBand(s, area); if (b < 0 || b >= BANDS.length) return null;
  const list = bandSkills(area, b);
  const prev = list.find(x => x.id === prevId);
  if (prev && !isProf(sk(s, prev.id)) && sk(s, prev.id).wr < 3) return prev;          // stay on a skill until it clicks
  const open = list.filter(x => !isProf(sk(s, x.id))).sort((a, b2) => sk(s, a.id).p - sk(s, b2.id).p);
  if (open.length) {
    const target = open[0], gap = sk(s, target.id).wr >= 3 ? prereqGap(s, target) : null;   // stuck three times: go back to the prerequisite
    return gap || target;
  }
  return pick(list);   // all proficient: keep them warm until the level test
}
function reviewSkill(s, avoid) {
  const due = SKILLS.filter(x => s.sk[x.id] && isProf(s.sk[x.id]) && x.id !== avoid && s.sk[x.id].due <= s.sess.n)
    .sort((a, b) => s.sk[a.id].due - s.sk[b.id].due);
  if (due.length) return due[0];
  const lower = SKILLS.filter(x => x.map && x.id !== avoid && areaBand(s, x.areaK) > x.band && s.sk[x.id]);
  return lower.length ? pick(lower) : null;
}
function pickAreas(s) {
  const ks = AREAS.map(A => A.k).filter(k => areaBand(s, k) >= 0 && areaBand(s, k) < BANDS.length);
  if (!ks.length) return [];
  // weakest area first (lowest level, then least progress), but not the same main area two rounds in a row when there is a choice
  ks.sort((a, b) => (areaBand(s, a) - areaBand(s, b)) || (areaProgress(s, a) - areaProgress(s, b)));
  let main = ks[0]; if (main === s.lastArea && ks.length > 1 && Math.random() < 0.6) main = ks[1];
  const second = ks.filter(k => k !== main); return [main, second.length ? pick(second) : main];
}
function planRound(s, forced) {
  const [A, B] = forced ? [forced, forced] : pickAreas(s);
  s.lastArea = A;
  // interleaved order: mostly the main area, two from a second area, two comeback (review) questions
  return { slots: ['A', 'A', 'R', 'A', 'B', 'A', 'R', 'A', 'B', 'A'].map(x => x === 'A' ? A : x === 'B' ? B : 'R'), A, B, cur: {} };
}
function nextCard(s, round, i) {
  const slot = round.slots[i];
  if (slot === 'R') { const r = reviewSkill(s, round.lastId); if (r) return { skill: r, review: true }; }
  const area = slot === 'R' ? round.A : slot;
  const skill = learnSkill(s, area, round.cur[area]);
  if (!skill) return null;
  round.cur[area] = skill.id;
  return { skill, review: false, lesson: sk(s, skill.id).n === 0 };
}

// ---- recording an answer ----
function recordAnswer(s, skill, q, res) {   // res: {correct, hint, sec, review, skipped}
  touchSession(s);
  const k = sk(s, skill.id), type = q.type || skill.type, before = levelOf(k), wasProf = isProf(k);
  const rapid = !res.correct && !res.skipped && res.sec < MM.RAPID_SEC;
  k.n++; k.sec += Math.min(300, res.sec); if (res.correct) k.c++; if (res.hint) k.h++;
  if (!rapid) k.p = bktUpdate(k.p, res.correct && !res.skipped, type, res.hint);
  if (res.correct) { k.run++; k.wr = 0; } else { k.run = 0; k.wr++; }
  if (res.review) {
    if (res.correct && !res.hint) { k.rv = Math.min(3, k.rv + 1); k.due = s.sess.n + MM.REVIEW_GAPS[Math.min(k.rv, 3) - 1]; if (k.p >= MM.MAST) k.m = 1; }
    else { k.rv = 0; k.m = 0; k.p = Math.min(k.p, 0.8); k.due = s.sess.n + 1; }
  } else if (!wasProf && isProf(k)) { k.due = s.sess.n + 1; }
  // XP: rewards learning, not speed or volume
  let xp = 0;
  if (res.correct && !rapid) { xp = res.hint ? 5 : 10; xp += Math.min(10, 2 * Math.max(0, k.run - 1)); if (res.review) xp += 5; }
  const after = levelOf(k);
  if (after !== before && (after === 'prof' || after === 'mast')) xp += after === 'mast' ? 100 : 50;
  s.xp += xp; s.q++; if (res.correct) s.c++; s.sec += Math.min(300, res.sec);
  return { xp, rapid, before, after };
}
function finishRound(s, rec) {
  touchSession(s);
  s.rounds++; const w = isoWeek_(new Date()); s.wk[w] = (s.wk[w] || 0) + 1;
  s.queue.push(rec); if (s.queue.length > 400) s.queue = s.queue.slice(-400);
}

// ---- level test ----
function buildTest(s, area) {
  const b = areaBand(s, area), list = bandSkills(area, b), qs = [];
  for (let i = 0; i < MM.TEST_N; i++) { const skill = list[i % list.length]; qs.push({ skill, q: skill.gen(i < 4 ? 2 : 3) }); }
  return { area, band: b, qs: qs.sort(() => Math.random() - 0.5), i: 0, right: 0, res: {} };
}
function finishTest(s, T_) {
  const pass = T_.right >= MM.TEST_PASS;
  Object.keys(T_.res).forEach(id => { const r = T_.res[id], k = sk(s, id);
    if (pass && r.w === 0) { k.p = Math.max(k.p, MM.MAST); k.m = 1; k.rv = Math.max(k.rv, 1); k.due = s.sess.n + 3; }
    if (r.w > 0) { k.p = Math.min(k.p, 0.7); k.m = 0; } });
  s.tests.push({ area: T_.area, band: T_.band, score: T_.right, of: T_.qs.length, pass, at: new Date().toISOString() });
  if (pass) { s.lvl[T_.area] = T_.band + 1; s.xp += 300; }
  return pass;
}

// ---- placement (when there is no MAP score) ----
function buildPlacement(area) { return { area, b: 2, best: -1, n: 0, max: 5 }; }
function placementNext(P) { const list = mapSkills(P.area, P.b); const skill = pick(list); return { skill, q: skill.gen(2) }; }
function placementAnswer(s, P, correct) {
  P.n++;
  if (correct) { P.best = Math.max(P.best, P.b); P.b = Math.min(5, P.b + 1); } else P.b = Math.max(0, P.b - 1);
  if (P.n >= P.max) { s.lvl[P.area] = Math.max(0, P.best === -1 ? 0 : Math.min(5, P.best)); s.placed[P.area] = 'check'; return true; }
  return false;
}

// ---- compact state for the school server (and back) ----
function packState(s) {
  const k = {}; for (const id in s.sk) { const x = s.sk[id]; k[id] = [Math.round(shownP(x) * 100), x.n, x.c, x.m ? 1 : 0, x.rv || 0, x.sec || 0]; }
  return { v: 1, lvl: s.lvl, placed: s.placed, xp: s.xp, q: s.q, c: s.c, sec: s.sec, rounds: s.rounds, wk: s.wk, tests: s.tests.slice(-30), sk: k };
}
function unpackState(s, o) {
  if (!o || o.v !== 1) return;
  ['lvl', 'placed', 'xp', 'q', 'c', 'sec', 'rounds', 'wk', 'tests'].forEach(f => { if (o[f] !== undefined) s[f] = o[f]; });
  for (const id in o.sk || {}) { const a = o.sk[id]; if (!SKILLS.find(x => x.id === id)) continue;
    const cur = s.sk[id]; if (cur && cur.n > a[1]) continue;   // this device knows more about this skill
    s.sk[id] = { p: a[0] / 100, n: a[1], c: a[2], m: a[3], rv: a[4], sec: a[5], h: 0, run: 0, wr: 0, due: 0 }; }
}
function summary(s) {
  const all = Object.values(s.sk);
  return { prof: all.filter(isProf).length, mast: all.filter(x => x.m).length, q: s.q, c: s.c, sec: s.sec, xp: s.xp, rounds: s.rounds, streak: weekStreak(s) };
}
if (typeof module !== 'undefined') Object.assign(module.exports, { MM, newState, bktUpdate, recordAnswer, planRound, nextCard, buildTest, finishTest, packState, unpackState, placeFromRit, testReady, areaProgress, sk, levelOf });
