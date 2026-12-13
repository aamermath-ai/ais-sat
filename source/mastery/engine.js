// Omega Mastery — question engine (pure logic, no DOM)
const rand = (a, b) => Math.floor(Math.random() * (b - a + 1)) + a;
const pick = arr => arr[Math.floor(Math.random() * arr.length)];
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
const lcm = (a, b) => Math.abs(a * b) / gcd(a, b);
const nz = (a, b) => { let v = 0; while (v === 0) v = rand(a, b); return v; };
const sgnRand = (a, b) => rand(a, b) * (Math.random() < 0.5 ? -1 : 1);

function simp(n, d) { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return { n: n / g, d: d / g }; }
function fracTex(n, d) {
  const f = simp(n, d);
  if (f.d === 1) return String(f.n);
  return (f.n < 0 ? '-' : '') + '\\frac{' + Math.abs(f.n) + '}{' + f.d + '}';
}
function rawFrac(n, d) { return (n < 0 ? '-' : '') + '\\frac{' + Math.abs(n) + '}{' + d + '}'; }
function term(a, v = 'x') { return a === 1 ? v : a === -1 ? '-' + v : a + v; }
function pm(b) { return b >= 0 ? '+ ' + b : '- ' + (-b); }
function pmTerm(a, v = 'x') { const s = a >= 0 ? '+ ' : '- '; const m = Math.abs(a); return s + (m === 1 ? v : m + v); }
function par(n) { return n < 0 ? '(' + n + ')' : String(n); }

function polyTex(terms) { // terms: [{c,p}] descending
  let out = '';
  terms.forEach((t, i) => {
    if (t.c === 0) return;
    const m = Math.abs(t.c);
    let body = t.p === 0 ? String(m) : (m === 1 ? '' : m) + (t.p === 1 ? 'x' : 'x^{' + t.p + '}');
    if (out === '') out = (t.c < 0 ? '-' : '') + body;
    else out += (t.c < 0 ? ' - ' : ' + ') + body;
  });
  return out || '0';
}

const SKILLS = [
  { id: 'two-step', grade: '8', titleKey: 's1', gen: genTwoStep, type: 'int' },
  { id: 'fractions', grade: '8', titleKey: 's4', gen: genFractions, type: 'frac' },
  { id: 'pythagoras', grade: '8', titleKey: 's5', gen: genPyth, type: 'int' },
  { id: 'both-sides', grade: '9', titleKey: 's2', gen: genBothSides, type: 'int' },
  { id: 'slope', grade: '9', titleKey: 's3', gen: genSlope, type: 'frac' },
  { id: 'power-rule', grade: 'calc', titleKey: 's6', gen: genPower, type: 'int' },
];

function genTwoStep(diff) {
  let a, x, b;
  if (diff === 1) { a = rand(2, 5); x = rand(1, 10); b = rand(1, 15); }
  else if (diff === 2) { a = rand(2, 9); x = nz(-10, 10); b = nz(-20, 20); }
  else { a = sgnRand(2, 12); x = nz(-12, 12); b = nz(-30, 30); }
  const c = a * x + b;
  const steps = [];
  steps.push(b > 0 ? { k: 'st_sub', n: b, m: term(a) + ' = ' + c + ' - ' + b + ' = ' + (c - b) }
                   : { k: 'st_add', n: -b, m: term(a) + ' = ' + c + ' + ' + (-b) + ' = ' + (c - b) });
  steps.push({ k: 'st_div', n: par(a), m: 'x = \\frac{' + (c - b) + '}{' + a + '} = ' + x });
  return { prompt: 'p_solve', tex: term(a) + ' ' + pm(b) + ' = ' + c, ans: x, ansTex: 'x = ' + x, steps };
}

function genBothSides(diff) {
  let a, c, b, x;
  if (diff === 1) { c = rand(1, 5); a = c + rand(1, 4); x = rand(1, 10); b = rand(0, 12); }
  else if (diff === 2) { a = rand(2, 9); c = rand(1, 9); while (c === a) c = rand(1, 9); x = nz(-10, 10); b = nz(-15, 15); }
  else { a = sgnRand(1, 10); c = sgnRand(1, 10); while (c === a) c = sgnRand(1, 10); x = nz(-12, 12); b = nz(-25, 25); }
  const d = a * x + b - c * x;
  const k = a - c;
  const left = term(a) + (b === 0 ? '' : ' ' + pm(b));
  const right = term(c) + ' ' + pm(d);
  const steps = [];
  steps.push(c > 0 ? { k: 'st_subx', n: c, m: term(k) + (b === 0 ? '' : ' ' + pm(b)) + ' = ' + d }
                   : { k: 'st_addx', n: -c, m: term(k) + (b === 0 ? '' : ' ' + pm(b)) + ' = ' + d });
  if (b !== 0) steps.push(b > 0 ? { k: 'st_sub', n: b, m: term(k) + ' = ' + (d - b) } : { k: 'st_add', n: -b, m: term(k) + ' = ' + (d - b) });
  if (k !== 1) steps.push({ k: 'st_div', n: par(k), m: 'x = \\frac{' + (d - b) + '}{' + k + '} = ' + x });
  return { prompt: 'p_solve', tex: left + ' = ' + right, ans: x, ansTex: 'x = ' + x, steps };
}

function genSlope(diff) {
  let x1 = rand(-9, 9), y1 = rand(-9, 9), dx, dy;
  if (diff === 1) { dx = rand(1, 5); dy = dx * rand(1, 4); x1 = rand(0, 6); y1 = rand(0, 6); }
  else if (diff === 2) { dx = rand(2, 8); dy = rand(1, 9); }
  else { dx = sgnRand(1, 9); dy = sgnRand(1, 12); }
  const x2 = x1 + dx, y2 = y1 + dy;
  const f = simp(dy, dx);
  const steps = [
    { k: 'st_slope', m: 'm = \\frac{y_2 - y_1}{x_2 - x_1}' },
    { k: 'st_substitute', m: 'm = \\frac{' + y2 + ' - ' + par(y1) + '}{' + x2 + ' - ' + par(x1) + '}' },
    { k: 'st_simplify', m: 'm = ' + rawFrac(dy * Math.sign(dx), Math.abs(dx)) + (f.d !== Math.abs(dx) || f.d === 1 ? ' = ' + fracTex(dy, dx) : '') },
  ];
  return { prompt: 'p_slope', tex: '(' + x1 + ',\\ ' + y1 + ')\\qquad(' + x2 + ',\\ ' + y2 + ')', ans: f, ansTex: 'm = ' + fracTex(dy, dx), steps };
}

function genFractions(diff) {
  let a, b, c, d, op = '+';
  if (diff === 1) { b = rand(3, 12); a = rand(1, b - 1); c = rand(1, b - 1); d = b; }
  else if (diff === 2) { b = rand(2, 10); d = rand(2, 10); while (d === b) d = rand(2, 10); a = rand(1, b - 1); c = rand(1, d - 1); }
  else { b = rand(2, 12); d = rand(2, 12); while (d === b) d = rand(2, 12); a = rand(1, 2 * b - 1); c = rand(1, 2 * d - 1); op = pick(['+', '-']); if (gcd(a, b) !== 1) a = 1; if (gcd(c, d) !== 1) c = 1; }
  const L = lcm(b, d);
  const s = op === '+' ? 1 : -1;
  const num = a * (L / b) + s * c * (L / d);
  const steps = [];
  if (b === d) {
    steps.push({ k: 'st_combine', m: '\\frac{' + a + ' ' + op + ' ' + c + '}{' + b + '} = ' + rawFrac(num, b) });
  } else {
    steps.push({ k: 'st_lcd', n: L, m: '\\text{LCD} = ' + L });
    steps.push({ k: 'st_rewrite', n: L, m: '\\frac{' + a * (L / b) + '}{' + L + '} ' + op + ' \\frac{' + c * (L / d) + '}{' + L + '}' });
    steps.push({ k: 'st_combine', m: '\\frac{' + a * (L / b) + ' ' + op + ' ' + c * (L / d) + '}{' + L + '} = ' + rawFrac(num, L) });
  }
  const den = b === d ? b : L;
  const f = simp(num, den);
  if (f.d !== den) steps.push({ k: 'st_simplify', m: rawFrac(num, den) + ' = ' + fracTex(num, den) });
  return { prompt: 'p_frac', tex: '\\frac{' + a + '}{' + b + '} ' + op + ' \\frac{' + c + '}{' + d + '}', ans: f, ansTex: fracTex(num, den), steps };
}

function genPyth(diff) {
  const triples = [[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25], [20, 21, 29], [9, 40, 41]];
  let [a, b, c] = diff === 1 ? pick(triples.slice(0, 2)) : pick(triples);
  const k = diff === 1 ? rand(1, 2) : rand(1, 3);
  a *= k; b *= k; c *= k;
  if (Math.random() < 0.5) [a, b] = [b, a];
  const findLeg = diff === 3 || (diff === 2 && Math.random() < 0.4);
  if (!findLeg) {
    return { prompt: 'p_hyp', tex: 'a = ' + a + ',\\quad b = ' + b + ',\\quad c = \\ ?', ans: c, ansTex: 'c = ' + c, tri: { a, b, c: '?' },
      steps: [{ k: 'st_pyth', m: 'a^2 + b^2 = c^2' },
              { k: 'st_square', m: a + '^2 + ' + b + '^2 = ' + a * a + ' + ' + b * b + ' = ' + c * c },
              { k: 'st_sqrt', m: 'c = \\sqrt{' + c * c + '} = ' + c }] };
  }
  return { prompt: 'p_leg', tex: 'a = ' + a + ',\\quad b = \\ ?,\\quad c = ' + c, ans: b, ansTex: 'b = ' + b, tri: { a, b: '?', c },
    steps: [{ k: 'st_pyth', m: 'a^2 + b^2 = c^2' },
            { k: 'st_rearr', m: 'b^2 = c^2 - a^2' },
            { k: 'st_square', m: 'b^2 = ' + c + '^2 - ' + a + '^2 = ' + c * c + ' - ' + a * a + ' = ' + b * b },
            { k: 'st_sqrt', m: 'b = \\sqrt{' + b * b + '} = ' + b }] };
}

function genPower(diff) {
  let terms;
  if (diff === 1) terms = [{ c: rand(1, 6), p: rand(2, 4) }];
  else if (diff === 2) { const p1 = rand(3, 4); terms = [{ c: rand(1, 5), p: p1 }, { c: nz(-6, 6), p: rand(1, p1 - 1) }]; }
  else { const p1 = rand(3, 4), p2 = rand(2, p1 - 1); terms = [{ c: sgnRand(1, 5), p: p1 }, { c: nz(-6, 6), p: p2 }, { c: nz(-9, 9), p: 1 }, { c: nz(-9, 9), p: 0 }]; }
  const k = diff === 1 ? rand(1, 3) : diff === 2 ? nz(-3, 3) : nz(-2, 2);
  const dTerms = terms.filter(t => t.p > 0).map(t => ({ c: t.c * t.p, p: t.p - 1 }));
  const val = dTerms.reduce((s, t) => s + t.c * Math.pow(k, t.p), 0);
  let sub = '';
  dTerms.forEach((t, i) => {
    const m = Math.abs(t.c);
    const body = t.p === 0 ? String(m) : t.p === 1 ? m + '(' + k + ')' : m + '(' + k + ')^{' + t.p + '}';
    sub += i === 0 ? (t.c < 0 ? '-' : '') + body : (t.c < 0 ? ' - ' : ' + ') + body;
  });
  return { prompt: 'p_deriv', tex: 'f(x) = ' + polyTex(terms) + '\\qquad f\'(' + k + ') = \\ ?', ans: val, ansTex: "f'(" + k + ') = ' + val,
    steps: [{ k: 'st_power', m: "f'(x) = " + polyTex(dTerms) },
            { k: 'st_eval', n: k, m: "f'(" + k + ') = ' + sub + ' = ' + val }] };
}

// --- Mastery score (our own model) ---
function difficultyFor(score) { return score < 40 ? 1 : score < 80 ? 2 : 3; }
function zoneFor(score) { return score >= 100 ? 'z_mastered' : score >= 90 ? 'z_challenge' : score >= 80 ? 'z_proficient' : 'z_practising'; }
function updateScore(score, correct, usedHint) {
  if (correct) {
    let g = score < 50 ? 10 : score < 80 ? 7 : score < 90 ? 5 : 3;
    if (usedHint) g = Math.ceil(g / 2);
    return Math.min(100, score + g);
  }
  const l = score < 50 ? 4 : score < 80 ? 6 : score < 90 ? 8 : 12;
  return Math.max(0, score - l);
}

// --- Answer checking ---
function cleanNum(s) { return String(s || '').trim().replace(/[−–]/g, '-').replace(/\s+/g, ''); }
function checkAnswer(q, type, input) {
  if (type === 'int') {
    const s = cleanNum(input.v);
    if (!/^-?\d+(\.\d+)?$/.test(s)) return 'invalid';
    return Number(s) === q.ans ? 'correct' : 'wrong';
  }
  const ns = cleanNum(input.n), ds = cleanNum(input.d) || '1';
  if (!/^-?\d+$/.test(ns) || !/^-?\d+$/.test(ds) || Number(ds) === 0) return 'invalid';
  let n = Number(ns), d = Number(ds);
  if (n * q.ans.d !== q.ans.n * d) return 'wrong';
  if (d < 0) { n = -n; d = -d; }
  return gcd(n, d) === 1 ? 'correct' : 'simplify';
}

if (typeof module !== 'undefined') module.exports = { SKILLS, updateScore, difficultyFor, zoneFor, checkAnswer, simp, gcd };

// ===== Grade 9 Semester 1 skills =====
function lineTex(lhs, m, k, v = 'x') { // m,k: {n,d}
  let s = lhs + ' = ';
  const mt = m.n === 0 ? '' : (m.d === 1 && Math.abs(m.n) === 1 ? (m.n < 0 ? '-' : '') + v : fracTex(m.n, m.d) + v);
  if (mt) s += mt;
  if (k.n !== 0) s += mt ? (k.n < 0 ? ' - ' : ' + ') + fracTex(Math.abs(k.n), k.d) : fracTex(k.n, k.d);
  if (!mt && k.n === 0) s += '0';
  return s;
}
const F = n => ({ n, d: 1 });
const SIGNS = { lt: '<', gt: '>', le: '\\le', ge: '\\ge' };
const FLIP = { lt: 'gt', gt: 'lt', le: 'ge', ge: 'le' };

function genRadicals(diff) {
  const sqfree = [2, 3, 5, 6, 7, 10, 11];
  const rootTex = (n, b) => n === 2 ? '\\sqrt{' + b + '}' : '\\sqrt[' + n + ']{' + b + '}';
  if (diff === 2 || (diff === 3 && Math.random() < 0.4)) {
    const a = diff === 2 ? rand(2, 5) : rand(3, 9), b = pick(sqfree), N = a * a * b;
    return { prompt: 'p_simprad', tex: '\\sqrt{' + N + '}', ansTex: a + '\\sqrt{' + b + '}',
      form: [{ f: 'a', w: 70 }, { tex: '\\sqrt{\\phantom{0}}' }, { f: 'b', w: 70 }], ans: { a, b },
      check: v => v.a === a && v.b === b ? 'correct' : (v.a * v.a * v.b === N ? 'simplify' : 'wrong'),
      steps: [{ k: 'st_factor_sq', m: '\\sqrt{' + N + '} = \\sqrt{' + a * a + '\\cdot ' + b + '}' }, { k: 'st_split', m: '\\sqrt{' + a * a + '}\\cdot\\sqrt{' + b + '} = ' + a + '\\sqrt{' + b + '}' }] };
  }
  const n = pick([2, 3]);
  const r = n === 2 ? rand(2, diff === 1 ? 9 : 6) : rand(2, diff === 1 ? 5 : 4);
  const base = Math.pow(r, n);
  if (diff === 1) return { prompt: 'p_eval', tex: base + '^{\\frac{1}{' + n + '}}', ans: r, ansTex: String(r), type: 'int',
    steps: [{ k: 'st_root', m: base + '^{\\frac{1}{' + n + '}} = ' + rootTex(n, base) + ' = ' + r }] };
  const m = n === 2 ? rand(2, 3) : 2, val = Math.pow(r, m);
  return { prompt: 'p_eval', tex: base + '^{\\frac{' + m + '}{' + n + '}}', ans: val, ansTex: String(val), type: 'int',
    steps: [{ k: 'st_root', m: rootTex(n, base) + ' = ' + r }, { k: 'st_powr', m: r + '^{' + m + '} = ' + val }] };
}

function genLiteral(diff) {
  let a, b, c;
  if (diff === 1) { b = 1; a = nz(-6, 6); c = nz(-12, 12); }
  else if (diff === 2) { b = rand(2, 5); a = b * nz(-4, 4); c = b * nz(-6, 6); }
  else { b = sgnRand(2, 6); a = nz(-9, 9); c = nz(-12, 12); while (a % b === 0 && c % b === 0) c = nz(-12, 12); }
  const m = simp(-a, b), k = simp(c, b);
  const steps = [{ k: 'st_isolate_y', m: term(b, 'y') + ' = ' + term(-a) + ' ' + pm(c) }];
  if (b !== 1) steps.push({ k: 'st_divide_y', m: lineTex('y', m, k) });
  return { prompt: 'p_ymxb', tex: term(a) + ' ' + pmTerm(b, 'y') + ' = ' + c, ansTex: lineTex('y', m, k),
    form: [{ tex: 'y =' }, { f: 'm', frac: true }, { tex: 'x\\ +' }, { f: 'k', frac: true }], ans: { m, k }, steps };
}

function genIneq(diff) {
  const a = diff === 3 ? -rand(2, 7) : rand(2, diff === 1 ? 6 : 9);
  const x0 = diff === 1 ? rand(1, 10) : nz(-10, 10);
  const b = diff === 1 ? rand(1, 15) : nz(-20, 20);
  const c = a * x0 + b, op = pick(['lt', 'gt', 'le', 'ge']);
  const res = a < 0 ? FLIP[op] : op;
  const steps = [b > 0 ? { k: 'st_sub', n: b, m: term(a) + ' ' + SIGNS[op] + ' ' + (c - b) } : { k: 'st_add', n: -b, m: term(a) + ' ' + SIGNS[op] + ' ' + (c - b) },
    { k: 'st_div', n: par(a), m: 'x ' + SIGNS[res] + ' ' + x0 }];
  if (a < 0) steps.push({ k: 'st_flip', m: SIGNS[op] + '\\ \\longrightarrow\\ ' + SIGNS[res] });
  return { prompt: 'p_ineq', tex: term(a) + ' ' + pm(b) + ' ' + SIGNS[op] + ' ' + c, ansTex: 'x ' + SIGNS[res] + ' ' + x0,
    form: [{ tex: 'x' }, { sel: 's', opts: ['lt', 'gt', 'le', 'ge'] }, { f: 'v' }], ans: { s: res, v: x0 }, steps };
}

function genCompound(diff) {
  const a = diff === 3 ? -rand(2, 5) : rand(diff === 1 ? 1 : 2, 5);
  const x1 = nz(-8, 4), x2 = x1 + rand(2, 8), b = nz(-12, 12);
  const op = diff === 1 ? 'lt' : pick(['lt', 'le']), o = SIGNS[op];
  let L = a * x1 + b, U = a * x2 + b; if (a < 0) [L, U] = [U, L];
  const mid = term(a) + ' ' + pm(b);
  const steps = [b > 0 ? { k: 'st_sub3', n: b, m: (L - b) + ' ' + o + ' ' + term(a) + ' ' + o + ' ' + (U - b) } : { k: 'st_add3', n: -b, m: (L - b) + ' ' + o + ' ' + term(a) + ' ' + o + ' ' + (U - b) }];
  if (a !== 1) {
    if (a < 0) { steps.push({ k: 'st_div3', n: par(a), m: x2 + ' ' + SIGNS[FLIP[op]] + ' x ' + SIGNS[FLIP[op]] + ' ' + x1 }); steps.push({ k: 'st_flip', m: x1 + ' ' + o + ' x ' + o + ' ' + x2 }); }
    else steps.push({ k: 'st_div3', n: a, m: x1 + ' ' + o + ' x ' + o + ' ' + x2 });
  }
  return { prompt: 'p_comp', tex: L + ' ' + o + ' ' + mid + ' ' + o + ' ' + U, ansTex: x1 + ' ' + o + ' x ' + o + ' ' + x2,
    form: [{ f: 'lo' }, { tex: o + '\\ x\\ ' + o }, { f: 'hi' }], ans: { lo: x1, hi: x2 }, steps };
}

function genIntercepts(diff) {
  let A, B, C;
  do {
    A = diff === 1 ? rand(1, 6) : nz(-8, 8); B = diff === 1 ? rand(1, 6) : nz(-8, 8);
    C = lcm(A, B) * (diff === 1 ? rand(1, 3) : nz(-3, 3));
  } while (Math.abs(C) > 72 || A === B);
  const xi = C / A, yi = C / B;
  return { prompt: 'p_intercepts', tex: term(A) + ' ' + pmTerm(B, 'y') + ' = ' + C, ansTex: '(' + xi + ',\\ 0),\\ (0,\\ ' + yi + ')',
    form: [{ tex: 'x\\text{-int}:\\ (' }, { f: 'x' }, { tex: ',\\ 0)\\qquad y\\text{-int}:\\ (0,\\ ' }, { f: 'y' }, { tex: ')' }], ans: { x: xi, y: yi },
    steps: [{ k: 'st_xint', m: term(A) + ' = ' + C + '\\ \\Rightarrow\\ x = ' + xi }, { k: 'st_yint', m: term(B, 'y') + ' = ' + C + '\\ \\Rightarrow\\ y = ' + yi }] };
}

function genPointSlope(diff) {
  const m = nz(-5, 5), x1 = diff === 1 ? rand(0, 6) : nz(-8, 8), y1 = diff === 1 ? rand(0, 9) : nz(-10, 10);
  const k = y1 - m * x1;
  const ps = 'y ' + (y1 < 0 ? '+ ' + (-y1) : '- ' + y1) + ' = ' + m + '(x ' + (x1 < 0 ? '+ ' + (-x1) : '- ' + x1) + ')';
  const steps = [{ k: 'st_ps', m: ps }, { k: 'st_expand', m: lineTex('y', F(m), F(k)) }];
  let tex, prompt = 'p_line_pt';
  if (diff === 3) {
    const dx = nz(-4, 4), x2 = x1 + dx, y2 = y1 + m * dx;
    tex = '(' + x1 + ',\\ ' + y1 + ')\\qquad(' + x2 + ',\\ ' + y2 + ')'; prompt = 'p_line_2pt';
    steps.unshift({ k: 'st_slope', m: 'm = \\frac{' + y2 + ' - ' + par(y1) + '}{' + x2 + ' - ' + par(x1) + '} = ' + m });
  } else tex = 'm = ' + m + ',\\qquad (' + x1 + ',\\ ' + y1 + ')';
  return { prompt, tex, ansTex: lineTex('y', F(m), F(k)), form: [{ tex: 'y =' }, { f: 'm' }, { tex: 'x\\ +' }, { f: 'k' }], ans: { m, k }, steps };
}

function genInverse(diff) {
  let a, b;
  if (diff === 1) { a = 1; b = nz(-12, 12); }
  else if (diff === 2) { a = rand(2, 6); b = a * nz(-5, 5); }
  else { a = sgnRand(2, 7); b = nz(-12, 12); }
  const m = simp(1, a), k = simp(-b, a);
  const steps = [{ k: 'st_swap', m: 'x = ' + term(a, 'y') + ' ' + pm(b) }, { k: 'st_solve_y', m: a === 1 ? lineTex('y', m, k) : term(a, 'y') + ' = x ' + pm(-b) + '\\ \\Rightarrow\\ ' + lineTex('y', m, k) }];
  return { prompt: 'p_inverse', tex: lineTex('f(x)', F(a), F(b)), ansTex: lineTex('f^{-1}(x)', m, k),
    form: [{ tex: 'f^{-1}(x) =' }, { f: 'm', frac: true }, { tex: 'x\\ +' }, { f: 'k', frac: true }], ans: { m, k }, steps };
}

function genSeq(diff) {
  const a1 = nz(-10, 20), d = nz(-6, 9), tm = i => a1 + (i - 1) * d;
  const shown = [1, 2, 3, 4].map(tm).join(',\\ ') + ',\\ \\ldots';
  const s1 = { k: 'st_diff', m: 'd = ' + tm(2) + ' - ' + par(a1) + ' = ' + d };
  if (diff === 1) return { prompt: 'p_next', tex: shown, ans: tm(5), ansTex: String(tm(5)), type: 'int', steps: [s1, { k: 'st_addd', m: tm(4) + ' ' + pm(d) + ' = ' + tm(5) }] };
  if (diff === 2) { const n = rand(10, 30); return { prompt: 'p_nth', tex: shown + '\\qquad a_{' + n + '} = \\ ?', ans: tm(n), ansTex: 'a_{' + n + '} = ' + tm(n), type: 'int',
    steps: [s1, { k: 'st_formula', m: 'a_{' + n + '} = ' + a1 + ' + (' + n + ' - 1)(' + d + ') = ' + tm(n) }] }; }
  const c = a1 - d;
  return { prompt: 'p_explicit', tex: shown, ansTex: lineTex('a_n', F(d), F(c), 'n'), form: [{ tex: 'a_n =' }, { f: 'd' }, { tex: 'n\\ +' }, { f: 'c' }], ans: { d, c },
    steps: [s1, { k: 'st_formula', m: 'a_n = ' + a1 + ' + (n - 1)(' + d + ') = ' + lineTex('', F(d), F(c), 'n').replace(/^ = /, '') }] };
}

function gen2Way(diff) {
  const rows = ['Boys', 'Girls'], cols = ['Sport', 'Music'];
  const v = [[rand(4, 20), rand(4, 20)], [rand(4, 20), rand(4, 20)]];
  const rt = [v[0][0] + v[0][1], v[1][0] + v[1][1]], ct = [v[0][0] + v[1][0], v[0][1] + v[1][1]], N = rt[0] + rt[1];
  const tex = '\\begin{array}{l|c|c|c} & \\text{Sport} & \\text{Music} & \\text{Total}\\\\ \\hline \\text{Boys} & ' + v[0][0] + ' & ' + v[0][1] + ' & ' + rt[0] + '\\\\ \\text{Girls} & ' + v[1][0] + ' & ' + v[1][1] + ' & ' + rt[1] + '\\\\ \\hline \\text{Total} & ' + ct[0] + ' & ' + ct[1] + ' & ' + N + '\\end{array}';
  const r = rand(0, 1), c = rand(0, 1);
  let part, total, sub;
  if (diff === 1) { part = v[r][c]; total = N; sub = { k: 'q_joint', r: rows[r].toLowerCase(), c: cols[c].toLowerCase() }; }
  else if (diff === 2) { part = ct[c]; total = N; sub = { k: 'q_marg', c: cols[c].toLowerCase() }; }
  else { part = v[r][c]; total = rt[r]; sub = { k: 'q_cond', r: rows[r].toLowerCase(), c: cols[c].toLowerCase() }; }
  const f = simp(part, total);
  return { prompt: 'p_2way', sub, tex, ans: f, ansTex: fracTex(part, total), type: 'frac',
    steps: [{ k: 'st_part', m: '\\text{part} = ' + part }, { k: 'st_total', m: '\\text{total} = ' + total }, { k: 'st_divide', m: '\\frac{' + part + '}{' + total + '}' + (f.d !== total ? ' = ' + fracTex(part, total) : '') }] };
}

// form answers: values object from inputs
function checkForm(q, vals) {
  for (const p of q.form) {
    if (p.sel) { if (!vals[p.sel]) return 'invalid'; continue; }
    if (!p.f) continue;
    const v = vals[p.f];
    if (p.frac) { if (!/^-?\d+$/.test(cleanNum(v.n)) || !/^-?\d+$/.test(cleanNum(v.d) || '1') || Number(cleanNum(v.d) || '1') === 0) return 'invalid'; }
    else if (!/^-?\d+(\.\d+)?$/.test(cleanNum(v))) return 'invalid';
  }
  const num = {}; let simplifyNeeded = false;
  for (const p of q.form) {
    if (p.sel) num[p.sel] = vals[p.sel];
    else if (p.f && p.frac) { let n = Number(cleanNum(vals[p.f].n)), d = Number(cleanNum(vals[p.f].d) || '1'); if (d < 0) { n = -n; d = -d; } num[p.f] = { n, d }; }
    else if (p.f) num[p.f] = Number(cleanNum(vals[p.f]));
  }
  if (q.check) return q.check(num);
  for (const p of q.form) {
    if (p.sel) { if (num[p.sel] !== q.ans[p.sel]) return 'wrong'; }
    else if (p.f && p.frac) { const a = q.ans[p.f], g = num[p.f]; if (g.n * a.d !== a.n * g.d) return 'wrong'; if (gcd(g.n, g.d) !== 1) simplifyNeeded = true; }
    else if (p.f) { if (num[p.f] !== q.ans[p.f]) return 'wrong'; }
  }
  return simplifyNeeded ? 'simplify' : 'correct';
}

// Skill catalogue additions (lesson = HMH lesson, area = MAP Growth Math 6+ instructional area)
const AREA = { oat: 'Operations & Algebraic Thinking', num: 'Real & Complex Number Systems', geo: 'Geometry', stat: 'Statistics & Probability' };
Object.assign(SKILLS.find(s => s.id === 'both-sides'), { lesson: '2.2', area: AREA.oat });
Object.assign(SKILLS.find(s => s.id === 'slope'), { lesson: '3.2', area: AREA.oat });
Object.assign(SKILLS.find(s => s.id === 'two-step'), { area: AREA.oat });
Object.assign(SKILLS.find(s => s.id === 'fractions'), { area: AREA.num });
Object.assign(SKILLS.find(s => s.id === 'pythagoras'), { area: AREA.geo });
Object.assign(SKILLS.find(s => s.id === 'power-rule'), { area: AREA.oat });
SKILLS.splice(SKILLS.findIndex(s => s.id === 'power-rule'), 0,
  { id: 'g9-radicals', grade: '9', lesson: '1.2', area: AREA.num, titleKey: 't_rad', gen: genRadicals, type: 'form' },
  { id: 'g9-literal', grade: '9', lesson: '2.3', area: AREA.oat, titleKey: 't_lit', gen: genLiteral, type: 'form' },
  { id: 'g9-ineq', grade: '9', lesson: '2.4', area: AREA.oat, titleKey: 't_ineq', gen: genIneq, type: 'form' },
  { id: 'g9-compound', grade: '9', lesson: '2.5', area: AREA.oat, titleKey: 't_comp', gen: genCompound, type: 'form' },
  { id: 'g9-intercepts', grade: '9', lesson: '3.1', area: AREA.oat, titleKey: 't_int', gen: genIntercepts, type: 'form' },
  { id: 'g9-pointslope', grade: '9', lesson: '4.4', area: AREA.oat, titleKey: 't_ps', gen: genPointSlope, type: 'form' },
  { id: 'g9-inverse', grade: '9', lesson: '5.4', area: AREA.oat, titleKey: 't_inv', gen: genInverse, type: 'form' },
  { id: 'g9-sequences', grade: '9', lesson: '7.1–7.2', area: AREA.oat, titleKey: 't_seq', gen: genSeq, type: 'form' },
  { id: 'g9-twoway', grade: '9', lesson: '21.1', area: AREA.stat, titleKey: 't_2way', gen: gen2Way, type: 'frac' });
// keep grade 9 ordered by HMH lesson
{ const g9 = SKILLS.filter(s => s.grade === '9').sort((a, b) => parseFloat(a.lesson) - parseFloat(b.lesson)); const rest = SKILLS.filter(s => s.grade !== '9'); SKILLS.length = 0; SKILLS.push(...rest.filter(s => s.grade === '8'), ...g9, ...rest.filter(s => s.grade !== '8')); }

function checkAny(q, skill, input) {
  const type = q.type || skill.type;
  if (type === 'form') return checkForm(q, input);
  return checkAnswer(q, type, input);
}
if (typeof module !== 'undefined') Object.assign(module.exports, { SKILLS, checkAny, checkForm });
