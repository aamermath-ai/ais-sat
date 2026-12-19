// ===== MAP Mastery: skill bank for MAP Growth Math 6+ (4 instructional areas × RIT bands) =====
// Our own skills, written to Common Core standards and placed in RIT bands from NWEA's national grade norms.
// No NWEA or IXL items or learning-continuum text are used. Every question is generated with random numbers.
// Each generator returns {prompt, tex, ans, ansTex, steps, type?, form?, sub?, svg?}.

const AREAS = [
  { k: 'oat', name: 'Operations & Algebraic Thinking', short: 'Algebra', icon: '𝑥', color: '#7c5cff' },
  { k: 'num', name: 'Real & Complex Number Systems', short: 'Number', icon: '#', color: '#f5821f' },
  { k: 'geo', name: 'Geometry', short: 'Geometry', icon: '△', color: '#00a3a3' },
  { k: 'stat', name: 'Statistics & Probability', short: 'Data', icon: '▮', color: '#e0457b' },
];
const BANDS = [
  { i: 0, label: 'Below 191', lo: 0, hi: 190, gl: 'Grade 3–4' },
  { i: 1, label: '191–200', lo: 191, hi: 200, gl: 'Grade 4–5' },
  { i: 2, label: '201–210', lo: 201, hi: 210, gl: 'Grade 5–6' },
  { i: 3, label: '211–220', lo: 211, hi: 220, gl: 'Grade 6–7' },
  { i: 4, label: '221–230', lo: 221, hi: 230, gl: 'Grade 7–8' },
  { i: 5, label: '231–240', lo: 231, hi: 240, gl: 'Grade 8 – Algebra 1' },
];
const bandOfRit = r => { r = Number(r); if (!isFinite(r) || r <= 0) return -1; for (let i = BANDS.length - 1; i >= 0; i--) if (r >= BANDS[i].lo) return i; return 0; };

const S = (k, m, n) => (n === undefined ? { k, m } : { k, m, n });
const svgWrap = (w, h, body) => '<svg class="qsvg" viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h + '" role="img" aria-label="diagram">' + body + '</svg>';
const lab = (x, y, s, a, col) => '<text x="' + x + '" y="' + y + '" text-anchor="' + (a || 'middle') + '" font-size="17" font-weight="700" fill="' + (col || 'currentColor') + '">' + s + '</text>';
const dec = v => Math.round(v * 1000) / 1000;

// ---------------- Operations & Algebraic Thinking ----------------
function genMissing(diff) {
  let tex, ans, m;
  if (diff === 1) { const a = rand(3, 30), c = a + rand(5, 40); tex = '\\square + ' + a + ' = ' + c; ans = c - a; m = c + ' - ' + a + ' = ' + ans; }
  else if (diff === 2) { const a = rand(2, 9), x = rand(2, 12); tex = a + ' \\times \\square = ' + a * x; ans = x; m = a * x + ' \\div ' + a + ' = ' + x; }
  else { const a = rand(4, 25), b = rand(5, 40); tex = '\\square - ' + a + ' = ' + b; ans = a + b; m = b + ' + ' + a + ' = ' + ans; }
  return { prompt: 'mp_missing', tex, ans, ansTex: String(ans), type: 'int', steps: [S('ms_undo', m)] };
}
function genPattern(diff) {
  let start, rule, seq = [], ruleTex;
  if (diff === 3 && Math.random() < 0.7) { start = rand(1, 5); const r = rand(2, 3); seq = [start]; for (let i = 1; i < 5; i++) seq.push(seq[i - 1] * r); ruleTex = '\\times ' + r; rule = v => v * r; }
  else { const d = diff === 1 ? rand(2, 9) : sgnRand(3, 15); start = d < 0 ? rand(60, 100) : rand(1, 30); seq = [start]; for (let i = 1; i < 5; i++) seq.push(seq[i - 1] + d); ruleTex = (d > 0 ? '+' : '-') + ' ' + Math.abs(d); rule = v => v + d; }
  const shown = seq.slice(0, 4), ans = rule(shown[3]);
  return { prompt: 'mp_pattern', tex: shown.join(',\\ ') + ',\\ \\square', ans, ansTex: String(ans), type: 'int',
    steps: [S('ms_rule', '\\text{' + shown[0] + '} \\to ' + shown[1] + ':\\quad ' + ruleTex), S('ms_apply', shown[3] + ' \\ ' + ruleTex + ' = ' + ans)] };
}
function genOrder(diff) {
  const a = rand(2, 12), b = rand(2, 9), c = rand(2, 9);
  if (diff === 1) { const v = a + b * c; return { prompt: 'mp_evaluate', tex: a + ' + ' + b + ' \\times ' + c, ans: v, ansTex: String(v), type: 'int', steps: [S('ms_order', a + ' + ' + b * c), S('ms_calc', '= ' + v)] }; }
  if (diff === 2) { const v = (a + b) * c; return { prompt: 'mp_evaluate', tex: '(' + a + ' + ' + b + ') \\times ' + c, ans: v, ansTex: String(v), type: 'int', steps: [S('ms_order', (a + b) + ' \\times ' + c), S('ms_calc', '= ' + v)] }; }
  const d = rand(2, 6), e = d * rand(2, 8), v = a * b - e / d + c;
  return { prompt: 'mp_evaluate', tex: a + ' \\times ' + b + ' - ' + e + ' \\div ' + d + ' + ' + c, ans: v, ansTex: String(v), type: 'int', steps: [S('ms_order', a * b + ' - ' + e / d + ' + ' + c), S('ms_calc', '= ' + v)] };
}
function genRule(diff) {
  const m = rand(2, diff === 1 ? 5 : 9), b = diff === 3 ? sgnRand(2, 15) : rand(1, 12), x = rand(2, diff === 1 ? 10 : 15), mid = m * x, out = mid + b;
  return { prompt: 'mp_rule', tex: x + '\\ \\xrightarrow{\\ \\times ' + m + '\\ }\\ \\square\\ \\xrightarrow{\\ ' + (b >= 0 ? '+' : '-') + ' ' + Math.abs(b) + '\\ }\\ ?', ans: out, ansTex: String(out), type: 'int',
    steps: [S('ms_rule_step', x + ' \\times ' + m + ' = ' + mid), S('ms_rule_step', mid + ' ' + (b >= 0 ? '+' : '-') + ' ' + Math.abs(b) + ' = ' + out)] };
}
function genEvaluate(diff) {
  const x = diff === 1 ? rand(2, 9) : nz(-6, 9), a = rand(2, 9), b = diff === 1 ? rand(1, 15) : nz(-15, 15);
  if (diff === 3) { const v = a * x * x + b; return { prompt: 'mp_evalx', sub: null, tex: term(a, 'x^2') + ' ' + pm(b) + ',\\qquad x = ' + x, ans: v, ansTex: String(v), type: 'int',
    steps: [S('ms_sub_val', a + '(' + x + ')^2 ' + pm(b)), S('ms_calc', a + '(' + x * x + ') ' + pm(b) + ' = ' + v)] }; }
  const v = a * x + b;
  return { prompt: 'mp_evalx', tex: term(a) + ' ' + pm(b) + ',\\qquad x = ' + x, ans: v, ansTex: String(v), type: 'int',
    steps: [S('ms_sub_val', a + '(' + x + ') ' + pm(b)), S('ms_calc', a * x + ' ' + pm(b) + ' = ' + v)] };
}
function genOneStep(diff) {
  const k = diff === 1 ? pick(['add', 'mul']) : pick(['add', 'sub', 'mul', 'div']);
  const x = diff === 3 ? nz(-15, 15) : rand(2, 15), a = rand(2, diff === 1 ? 9 : 12);
  let tex, m;
  if (k === 'add') { tex = 'x + ' + a + ' = ' + (x + a); m = 'x = ' + (x + a) + ' - ' + a + ' = ' + x; }
  else if (k === 'sub') { tex = 'x - ' + a + ' = ' + (x - a); m = 'x = ' + (x - a) + ' + ' + a + ' = ' + x; }
  else if (k === 'mul') { tex = a + 'x = ' + a * x; m = 'x = \\frac{' + a * x + '}{' + a + '} = ' + x; }
  else { tex = '\\frac{x}{' + a + '} = ' + x; m = 'x = ' + x + ' \\times ' + a + ' = ' + x * a; return { prompt: 'p_solve', tex, ans: x * a, ansTex: 'x = ' + x * a, type: 'int', steps: [S('ms_undo', m)] }; }
  return { prompt: 'p_solve', tex, ans: x, ansTex: 'x = ' + x, type: 'int', steps: [S('ms_undo', m)] };
}
function genCombine(diff) {
  const a = diff === 1 ? rand(1, 7) : nz(-8, 9), c = diff === 1 ? rand(1, 7) : nz(-8, 9), b = diff === 1 ? rand(1, 12) : nz(-12, 12), d = nz(-12, 12);
  const p = a + c, q = b + d;
  const tex = term(a) + ' ' + pm(b) + ' ' + pmTerm(c) + ' ' + pm(d);
  return { prompt: 'mp_simplify', tex, ans: { p, q }, ansTex: lineTex('', F(p), F(q)).replace(/^ = /, ''), type: 'form', form: [{ f: 'p' }, { tex: 'x\\ +' }, { f: 'q' }],
    steps: [S('ms_like', '(' + term(a) + ' ' + pmTerm(c) + ') + (' + b + ' ' + pm(d) + ')'), S('ms_calc', p + 'x ' + pm(q))] };
}
function genDistribute(diff) {
  const a = diff === 3 ? sgnRand(2, 7) : rand(2, 7), b = rand(1, diff === 1 ? 5 : 9), c = diff === 1 ? rand(1, 9) : nz(-9, 9);
  const p = a * b, q = a * c;
  return { prompt: 'mp_expand', tex: a + '(' + term(b) + ' ' + pm(c) + ')', ans: { p, q }, ansTex: p + 'x ' + pm(q), type: 'form', form: [{ f: 'p' }, { tex: 'x\\ +' }, { f: 'q' }],
    steps: [S('ms_dist', a + '\\cdot ' + term(b) + ' + ' + a + '\\cdot ' + par(c)), S('ms_calc', p + 'x ' + pm(q))] };
}

// ---------------- Real & Complex Number Systems ----------------
function genTimes(diff) {
  const a = diff === 1 ? rand(2, 9) : rand(12, diff === 2 ? 49 : 99), b = rand(diff === 1 ? 2 : 3, 9), v = a * b;
  if (diff === 1) return { prompt: 'mp_evaluate', tex: a + ' \\times ' + b, ans: v, ansTex: String(v), type: 'int', steps: [S('ms_calc', a + ' \\times ' + b + ' = ' + v)] };
  const t = Math.floor(a / 10) * 10, o = a % 10;
  return { prompt: 'mp_evaluate', tex: a + ' \\times ' + b, ans: v, ansTex: String(v), type: 'int', steps: [S('ms_split', a + ' \\times ' + b + ' = ' + t + '\\times ' + b + ' + ' + o + '\\times ' + b), S('ms_calc', t * b + ' + ' + o * b + ' = ' + v)] };
}
function genPlace(diff) {
  const len = diff === 1 ? 3 : diff === 2 ? 5 : 6;
  let digits = []; for (let i = 0; i < len; i++) digits.push(i === 0 ? rand(1, 9) : rand(0, 9));
  let pos = rand(0, len - 1); while (digits[pos] === 0) pos = rand(0, len - 1);
  const place = Math.pow(10, len - 1 - pos), val = digits[pos] * place;
  const tex = digits.map((d, i) => (i === pos ? '\\textcolor{#f5821f}{\\boldsymbol{' + d + '}}' : String(d)) + ((len - 1 - i) % 3 === 0 && i < len - 1 ? '{,}' : '')).join('');
  return { prompt: 'mp_place', tex, ans: val, ansTex: String(val), type: 'int', steps: [S('ms_place', digits[pos] + ' \\times ' + place + ' = ' + val)] };
}
function genDecimal(diff) {
  const dp = diff === 1 ? 1 : 2, sc = Math.pow(10, dp);
  let a = rand(10, diff === 3 ? 999 : 300), b = rand(5, 200), op = diff === 1 ? '+' : pick(['+', '-']);
  if (op === '-' && b > a) [a, b] = [b, a];
  const A = a / sc, B = (diff === 3 ? rand(1, 99) / 10 : b / sc), v = dec(op === '+' ? A + B : A - B);
  return { prompt: 'mp_evaluate', tex: A.toFixed(dp) + ' ' + op + ' ' + (diff === 3 ? B.toFixed(1) : B.toFixed(dp)), ans: v, ansTex: String(v), type: 'dec',
    steps: [S('ms_line_up', A.toFixed(dp) + ' ' + op + ' ' + (diff === 3 ? B.toFixed(1) : B.toFixed(dp)) + ' = ' + v)] };
}
function genFracDiv(diff) {
  let a = rand(1, 7), b = rand(2, 9), c = rand(1, 7), d = rand(2, 9);
  if (diff === 1) { a = 1; c = 1; }
  if (a >= b && diff < 3) a = b - 1 || 1;
  const n = a * d, m = b * c, f = simp(n, m);
  return { prompt: 'mp_divide', tex: '\\frac{' + a + '}{' + b + '} \\div \\frac{' + c + '}{' + d + '}', ans: f, ansTex: fracTex(n, m), type: 'frac',
    steps: [S('ms_kcf', '\\frac{' + a + '}{' + b + '} \\times \\frac{' + d + '}{' + c + '}'), S('ms_mulfrac', '\\frac{' + n + '}{' + m + '}' + (f.d !== m || f.n !== n ? ' = ' + fracTex(n, m) : ''))] };
}
function genUnitRate(diff) {
  const units = pick([['kg', 'AED'], ['L', 'AED'], ['h', 'km'], ['min', 'pages'], ['packs', 'AED']]);
  const n = rand(2, diff === 1 ? 6 : 12), per = diff === 1 ? rand(2, 12) : diff === 2 ? rand(3, 40) / 2 : rand(11, 99) / 4, total = dec(n * per);
  return { prompt: 'mp_rate', tex: n + '\\ \\text{' + units[0] + '}\\ \\longrightarrow\\ ' + total + '\\ \\text{' + units[1] + '}\\qquad 1\\ \\text{' + units[0] + '}\\ \\longrightarrow\\ ?', ans: dec(per), ansTex: dec(per) + '\\ \\text{' + units[1] + '}', type: 'dec',
    steps: [S('ms_rate', total + ' \\div ' + n + ' = ' + dec(per))] };
}
function genPercent(diff) {
  const p = diff === 1 ? pick([10, 25, 50, 20]) : diff === 2 ? pick([5, 15, 30, 40, 75]) : pick([12, 35, 45, 60, 85, 120]);
  const base = diff === 1 ? rand(2, 20) * 20 : rand(2, 30) * 20, v = dec(p * base / 100);
  return { prompt: 'mp_percent', tex: p + '\\%\\ \\text{of}\\ ' + base, ans: v, ansTex: String(v), type: 'dec',
    steps: [S('ms_pct', '\\frac{' + p + '}{100} \\times ' + base + ' = ' + v)] };
}
function genIntegers(diff) {
  const a = nz(-15, 15), b = nz(-15, 15), op = diff === 1 ? pick(['+', '-']) : diff === 2 ? pick(['+', '-', '\\times']) : pick(['\\times', '\\div', '-']);
  let v, tex;
  if (op === '\\div') { const q = nz(-9, 9), d = nz(-9, 9); tex = par(q * d) + ' \\div ' + par(d); v = q; }
  else { tex = par(a) + ' ' + op + ' ' + par(b); v = op === '+' ? a + b : op === '-' ? a - b : a * b; }
  return { prompt: 'mp_evaluate', tex, ans: v, ansTex: String(v), type: 'int', steps: [S('ms_signs', tex + ' = ' + v)] };
}
function genProportion(diff) {
  const a = rand(2, 9), b = rand(2, 12), k = rand(2, diff === 1 ? 4 : 9);
  const flip = diff === 3 && Math.random() < 0.5;
  const tex = flip ? '\\frac{' + a + '}{' + b + '} = \\frac{' + a * k + '}{x}' : '\\frac{' + a + '}{' + b + '} = \\frac{x}{' + b * k + '}';
  const ans = flip ? b * k : a * k;
  const m = flip ? a + 'x = ' + b + ' \\times ' + a * k + '\\ \\Rightarrow\\ x = ' + ans : b + 'x = ' + a + ' \\times ' + b * k + '\\ \\Rightarrow\\ x = ' + ans;
  return { prompt: 'p_solve', tex, ans, ansTex: 'x = ' + ans, type: 'int', steps: [S('ms_cross', m)] };
}
function genExponents(diff) {
  const a = rand(2, 9), b = rand(2, 9), k = diff === 1 ? 'mul' : pick(['mul', 'div', 'pow']);
  if (k === 'mul') return { prompt: 'mp_exponent', tex: 'x^{' + a + '} \\cdot x^{' + b + '} = x^{\\square}', ans: a + b, ansTex: 'x^{' + (a + b) + '}', type: 'int', steps: [S('ms_exp_mul', a + ' + ' + b + ' = ' + (a + b))] };
  if (k === 'pow') { const c = rand(2, 4); return { prompt: 'mp_exponent', tex: '\\left(x^{' + a + '}\\right)^{' + c + '} = x^{\\square}', ans: a * c, ansTex: 'x^{' + a * c + '}', type: 'int', steps: [S('ms_exp_pow', a + ' \\times ' + c + ' = ' + a * c)] }; }
  const hi = a + b;
  return { prompt: 'mp_exponent', tex: '\\frac{x^{' + hi + '}}{x^{' + b + '}} = x^{\\square}', ans: a, ansTex: 'x^{' + a + '}', type: 'int', steps: [S('ms_exp_div', hi + ' - ' + b + ' = ' + a)] };
}
function genSqrt(diff) {
  if (diff === 3 && Math.random() < 0.5) { const r = rand(2, 6); return { prompt: 'mp_evaluate', tex: '\\sqrt[3]{' + r * r * r + '}', ans: r, ansTex: String(r), type: 'int', steps: [S('ms_cube', r + '\\times ' + r + '\\times ' + r + ' = ' + r * r * r)] }; }
  const r = diff === 1 ? rand(2, 10) : rand(6, 15);
  if (diff === 3) { const s = rand(2, 6), v = r + s; return { prompt: 'mp_evaluate', tex: '\\sqrt{' + r * r + '} + \\sqrt{' + s * s + '}', ans: v, ansTex: String(v), type: 'int', steps: [S('ms_root', r + ' \\times ' + r + ' = ' + r * r + ',\\quad ' + s + '\\times ' + s + ' = ' + s * s), S('ms_calc', r + ' + ' + s + ' = ' + v)] }; }
  return { prompt: 'mp_evaluate', tex: '\\sqrt{' + r * r + '}', ans: r, ansTex: String(r), type: 'int', steps: [S('ms_root', r + ' \\times ' + r + ' = ' + r * r)] };
}
function genSci(diff) {
  const m = rand(11, 99), a = m / 10;
  const n = diff === 1 ? rand(3, 5) : diff === 2 ? rand(4, 8) : -rand(2, 5);
  const val = n > 0 ? String(m) + '0'.repeat(n - 1) : '0.' + '0'.repeat(-n - 1) + String(m);
  const shown = n > 0 ? val.replace(/\B(?=(\d{3})+(?!\d))/g, '{,}') : val;
  return { prompt: 'mp_sci', tex: shown, ans: { a, n }, ansTex: a + ' \\times 10^{' + n + '}', type: 'form', form: [{ f: 'a', w: 90 }, { tex: '\\times\\ 10^{\\,}' }, { f: 'n', w: 70 }],
    steps: [S('ms_sci', shown + ' = ' + a + ' \\times 10^{' + n + '}')] };
}

// ---------------- Geometry ----------------
function rectSvg(l, w) {
  const W = Math.min(220, 40 + l * 12), H = Math.min(130, 30 + w * 10);
  return svgWrap(300, 190, '<rect x="' + (150 - W / 2) + '" y="' + (95 - H / 2) + '" width="' + W + '" height="' + H + '" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3" rx="2"/>' +
    lab(150, 95 - H / 2 - 10, l + ' cm') + lab(150 + W / 2 + 10, 101, w + ' cm', 'start'));
}
function genRect(diff) {
  const l = rand(3, diff === 1 ? 10 : 15), w = rand(2, Math.max(3, l - 1)), area = diff === 1 ? true : Math.random() < 0.5;
  if (diff === 3 && Math.random() < 0.5) { const A = l * w; return { prompt: 'mp_rect_side', sub: null, tex: '\\text{Area} = ' + A + '\\ \\text{cm}^2,\\quad \\text{length} = ' + l + '\\ \\text{cm},\\quad \\text{width} = \\ ?', ans: w, ansTex: w + '\\ \\text{cm}', type: 'int', svg: rectSvg(l, '?'), steps: [S('ms_area_rect', A + ' \\div ' + l + ' = ' + w)] }; }
  if (area) return { prompt: 'mp_rect_area', tex: l + '\\ \\text{cm} \\times ' + w + '\\ \\text{cm}', ans: l * w, ansTex: l * w + '\\ \\text{cm}^2', type: 'int', svg: rectSvg(l, w), steps: [S('ms_area_rect', l + ' \\times ' + w + ' = ' + l * w)] };
  return { prompt: 'mp_rect_per', tex: l + '\\ \\text{cm},\\ ' + w + '\\ \\text{cm}', ans: 2 * (l + w), ansTex: 2 * (l + w) + '\\ \\text{cm}', type: 'int', svg: rectSvg(l, w), steps: [S('ms_per_rect', l + ' + ' + w + ' + ' + l + ' + ' + w + ' = ' + 2 * (l + w))] };
}
function lineAngleSvg(a) {
  const r = a * Math.PI / 180, x = 150 + 110 * Math.cos(Math.PI - r), y = 150 - 110 * Math.sin(Math.PI - r);
  return svgWrap(300, 175, '<line x1="20" y1="150" x2="280" y2="150" stroke="currentColor" stroke-width="3"/><line x1="150" y1="150" x2="' + x.toFixed(1) + '" y2="' + y.toFixed(1) + '" stroke="currentColor" stroke-width="3"/>' +
    lab(95, 140, a + '°', 'middle', 'var(--accent)') + lab(205, 140, 'x', 'middle', 'var(--gold)'));
}
function genLineAngle(diff) {
  const a = diff === 1 ? rand(3, 15) * 10 : rand(25, 155);
  return { prompt: 'mp_angle_x', tex: a + '^\\circ + x = 180^\\circ', ans: 180 - a, ansTex: 'x = ' + (180 - a) + '^\\circ', type: 'int', svg: lineAngleSvg(a), steps: [S('ms_straight', 'x = 180 - ' + a + ' = ' + (180 - a))] };
}
function genTriangle(diff) {
  const a = rand(25, 90), b = rand(20, 150 - a), c = 180 - a - b;
  const pts = '40,160 260,160 120,30';
  return { prompt: 'mp_angle_x', tex: a + '^\\circ,\\quad ' + b + '^\\circ,\\quad x', ans: c, ansTex: 'x = ' + c + '^\\circ', type: 'int',
    svg: svgWrap(300, 185, '<polygon points="' + pts + '" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/>' + lab(70, 150, a + '°', 'middle', 'var(--accent)') + lab(228, 150, b + '°', 'middle', 'var(--accent)') + lab(122, 62, 'x', 'middle', 'var(--gold)')),
    steps: [S('ms_tri180', 'x = 180 - ' + a + ' - ' + b + ' = ' + c)] };
}
function boxSvg(l, w, h) {
  return svgWrap(300, 190, '<path d="M60 70h140v90H60z" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/><path d="M60 70l50-40h140l-50 40M200 160l50-40V30" fill="none" stroke="currentColor" stroke-width="3"/>' +
    lab(130, 182, l) + lab(238, 156, w, 'start') + lab(48, 120, h, 'end'));
}
function genBox(diff) {
  const l = rand(2, diff === 1 ? 6 : 12), w = rand(2, diff === 1 ? 5 : 9), h = rand(2, diff === 1 ? 5 : 10), v = l * w * h;
  return { prompt: 'mp_volume', tex: l + ' \\times ' + w + ' \\times ' + h + '\\ \\ (\\text{cm})', ans: v, ansTex: v + '\\ \\text{cm}^3', type: 'int', svg: boxSvg(l, w, h), steps: [S('ms_vol_box', l + ' \\times ' + w + ' \\times ' + h + ' = ' + v)] };
}
function genAreaTri(diff) {
  const par_ = diff === 1 ? Math.random() < 0.5 : diff === 2 ? Math.random() < 0.3 : false;
  let b = rand(3, 16), h = rand(2, 12); if (!par_ && (b * h) % 2) b++;
  const v = par_ ? b * h : b * h / 2;
  const shape = par_ ? '<polygon points="70,150 250,150 220,50 40,50" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/><line x1="70" y1="50" x2="70" y2="150" stroke="var(--gold)" stroke-dasharray="5 4" stroke-width="2"/>'
    : '<polygon points="40,150 260,150 140,40" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/><line x1="140" y1="40" x2="140" y2="150" stroke="var(--gold)" stroke-dasharray="5 4" stroke-width="2"/>';
  return { prompt: par_ ? 'mp_area_par' : 'mp_area_tri', tex: 'b = ' + b + ',\\quad h = ' + h + '\\ \\ (\\text{cm})', ans: v, ansTex: v + '\\ \\text{cm}^2', type: 'int',
    svg: svgWrap(300, 180, shape + lab(150, 174, 'b = ' + b) + lab(par_ ? 78 : 148, 108, 'h = ' + h, 'start', 'var(--gold)')),
    steps: [par_ ? S('ms_area_par', b + ' \\times ' + h + ' = ' + v) : S('ms_area_tri', '\\frac{1}{2} \\times ' + b + ' \\times ' + h + ' = ' + v)] };
}
function genCoord(diff) {
  const horiz = Math.random() < 0.5, k = nz(-6, 6);
  let p = diff === 1 ? rand(0, 8) : nz(-9, 9), q = diff === 1 ? rand(0, 8) : nz(-9, 9); while (q === p) q = nz(-9, 9);
  const A = horiz ? [p, k] : [k, p], B = horiz ? [q, k] : [k, q], v = Math.abs(p - q);
  return { prompt: 'mp_dist', tex: 'A(' + A[0] + ',\\ ' + A[1] + ')\\qquad B(' + B[0] + ',\\ ' + B[1] + ')', ans: v, ansTex: String(v), type: 'int', steps: [S('ms_coord', '|' + p + ' - ' + par(q) + '| = ' + v)] };
}
function genCircle(diff) {
  const r = rand(2, diff === 1 ? 6 : 12), useD = diff === 3 && Math.random() < 0.6, area = diff === 1 ? false : Math.random() < 0.5;
  const given = useD ? 'd = ' + 2 * r : 'r = ' + r, k = area ? r * r : 2 * r;
  const svg = svgWrap(300, 190, '<circle cx="150" cy="95" r="75" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/>' + (useD ? '<line x1="75" y1="95" x2="225" y2="95" stroke="var(--gold)" stroke-width="3"/>' : '<line x1="150" y1="95" x2="225" y2="95" stroke="var(--gold)" stroke-width="3"/>') + lab(useD ? 150 : 188, 86, given, 'middle', 'var(--gold)'));
  return { prompt: area ? 'mp_circle_area' : 'mp_circle_c', tex: given + '\\ \\text{cm}', ans: { k }, ansTex: k + '\\pi', type: 'form', form: [{ f: 'k' }, { tex: '\\pi' }], svg,
    steps: (useD ? [S('ms_radius', 'r = ' + 2 * r + ' \\div 2 = ' + r)] : []).concat([area ? S('ms_carea', '\\pi r^2 = \\pi \\times ' + r + '^2 = ' + k + '\\pi') : S('ms_circ', '2\\pi r = 2 \\times \\pi \\times ' + r + ' = ' + k + '\\pi')]) };
}
function genSurface(diff) {
  const l = rand(2, diff === 1 ? 5 : 10), w = rand(2, diff === 1 ? 5 : 8), h = rand(2, diff === 1 ? 5 : 9), v = 2 * (l * w + l * h + w * h);
  return { prompt: 'mp_surface', tex: l + ' \\times ' + w + ' \\times ' + h + '\\ \\ (\\text{cm})', ans: v, ansTex: v + '\\ \\text{cm}^2', type: 'int', svg: boxSvg(l, w, h),
    steps: [S('ms_sa', '2(' + l + '\\cdot ' + w + ' + ' + l + '\\cdot ' + h + ' + ' + w + '\\cdot ' + h + ') = 2(' + (l * w + l * h + w * h) + ') = ' + v)] };
}
function genAngleRel(diff) {
  const k = diff === 1 ? pick(['vert', 'supp']) : pick(['vert', 'supp', 'comp']);
  const a = k === 'comp' ? rand(12, 78) : rand(25, 155), v = k === 'vert' ? a : k === 'supp' ? 180 - a : 90 - a;
  return { prompt: 'mp_angle_rel', sub: { k: 'mq_' + k, a }, tex: a + '^\\circ,\\quad x = \\ ?', ans: v, ansTex: 'x = ' + v + '^\\circ', type: 'int',
    steps: [k === 'vert' ? S('ms_vert', 'x = ' + a) : k === 'supp' ? S('ms_straight', 'x = 180 - ' + a + ' = ' + v) : S('ms_comp', 'x = 90 - ' + a + ' = ' + v)] };
}
function genCylinder(diff) {
  const r = rand(2, diff === 1 ? 5 : 8), h = rand(2, 12) * (diff === 3 ? 3 : 1), cone = diff === 3 && Math.random() < 0.6;
  const k = cone ? r * r * h / 3 : r * r * h;
  const svg = svgWrap(300, 200, cone
    ? '<path d="M150 25L80 165M150 25L220 165" stroke="currentColor" stroke-width="3" fill="none"/><ellipse cx="150" cy="165" rx="70" ry="18" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/><line x1="150" y1="25" x2="150" y2="165" stroke="var(--gold)" stroke-dasharray="5 4" stroke-width="2"/><line x1="150" y1="165" x2="220" y2="165" stroke="var(--gold)" stroke-width="2"/>' + lab(158, 100, 'h = ' + h, 'start', 'var(--gold)') + lab(186, 190, 'r = ' + r)
    : '<ellipse cx="150" cy="40" rx="70" ry="18" fill="var(--accent-soft)" stroke="currentColor" stroke-width="3"/><path d="M80 40v120M220 40v120" stroke="currentColor" stroke-width="3"/><path d="M80 160a70 18 0 0 0 140 0" fill="none" stroke="currentColor" stroke-width="3"/><line x1="150" y1="40" x2="220" y2="40" stroke="var(--gold)" stroke-width="2"/>' + lab(186, 32, 'r = ' + r) + lab(228, 104, 'h = ' + h, 'start', 'var(--gold)'));
  return { prompt: cone ? 'mp_cone' : 'mp_cyl', tex: 'r = ' + r + ',\\quad h = ' + h + '\\ \\ (\\text{cm})', ans: { k }, ansTex: k + '\\pi\\ \\text{cm}^3', type: 'form', form: [{ f: 'k' }, { tex: '\\pi' }], svg,
    steps: [cone ? S('ms_cone', '\\frac{1}{3}\\pi r^2 h = \\frac{1}{3}\\pi \\times ' + r * r + ' \\times ' + h + ' = ' + k + '\\pi') : S('ms_cyl', '\\pi r^2 h = \\pi \\times ' + r * r + ' \\times ' + h + ' = ' + k + '\\pi')] };
}
function genTransform(diff) {
  const x = nz(-8, 8), y = nz(-8, 8);
  const rules = diff === 1 ? ['tr'] : diff === 2 ? ['tr', 'rx', 'ry'] : ['rx', 'ry', 'r180', 'tr'];
  const k = pick(rules); let rule, X, Y;
  if (k === 'tr') { const a = nz(-6, 6), b = nz(-6, 6); rule = '(x,\\,y) \\to (x ' + pm(a) + ',\\ y ' + pm(b) + ')'; X = x + a; Y = y + b; }
  else if (k === 'rx') { rule = '(x,\\,y) \\to (x,\\ -y)'; X = x; Y = -y; }
  else if (k === 'ry') { rule = '(x,\\,y) \\to (-x,\\ y)'; X = -x; Y = y; }
  else { rule = '(x,\\,y) \\to (-x,\\ -y)'; X = -x; Y = -y; }
  return { prompt: 'mp_transform', tex: '(' + x + ',\\ ' + y + ')\\qquad ' + rule, ans: { x: X, y: Y }, ansTex: '(' + X + ',\\ ' + Y + ')', type: 'form',
    form: [{ tex: '(' }, { f: 'x', w: 80 }, { tex: ',' }, { f: 'y', w: 80 }, { tex: ')' }], steps: [S('ms_rule_apply', '(' + x + ',\\ ' + y + ') \\to (' + X + ',\\ ' + Y + ')')] };
}

// ---------------- Statistics & Probability ----------------
const FRUIT = ['🍎', '🍌', '🍇', '🍊', '🍓'];
function barSvg(vals, labels) {
  const max = Math.max(...vals), top = Math.ceil(max / 2) * 2 + 2, H = 150, bw = 40, gap = (240 - vals.length * bw) / (vals.length + 1);
  let g = '';
  for (let t = 0; t <= top; t += top > 12 ? 4 : 2) { const y = 170 - H * t / top; g += '<line x1="40" x2="290" y1="' + y + '" y2="' + y + '" stroke="var(--line)" stroke-width="1"/><text x="34" y="' + (y + 5) + '" text-anchor="end" font-size="13" fill="currentColor">' + t + '</text>'; }
  vals.forEach((v, i) => { const x = 50 + gap + i * (bw + gap), h = H * v / top; g += '<rect x="' + x + '" y="' + (170 - h) + '" width="' + bw + '" height="' + h + '" rx="4" fill="var(--accent)"/><text x="' + (x + bw / 2) + '" y="196" text-anchor="middle" font-size="22">' + labels[i] + '</text>'; });
  return svgWrap(300, 205, g);
}
function genBar(diff) {
  const n = 4, vals = [], labels = FRUIT.slice(0, n); for (let i = 0; i < n; i++) vals.push(rand(1, diff === 1 ? 10 : 16));
  const i = rand(0, n - 1); let j = rand(0, n - 1); while (j === i) j = rand(0, n - 1);
  if (diff === 1) return { prompt: 'mp_bar', sub: { k: 'mq_bar_val', a: labels[i] }, tex: '', ans: vals[i], ansTex: String(vals[i]), type: 'int', svg: barSvg(vals, labels), steps: [S('ms_read_bar', labels[i] + ' = ' + vals[i])] };
  return { prompt: 'mp_bar', sub: { k: 'mq_bar_sum', a: labels[i], b: labels[j] }, tex: '', ans: vals[i] + vals[j], ansTex: String(vals[i] + vals[j]), type: 'int', svg: barSvg(vals, labels), steps: [S('ms_read_bar', vals[i] + ' + ' + vals[j] + ' = ' + (vals[i] + vals[j]))] };
}
function genBarDiff(diff) {
  const n = diff === 1 ? 4 : 5, vals = [], labels = FRUIT.slice(0, n); for (let i = 0; i < n; i++) vals.push(rand(2, 18));
  let i = rand(0, n - 1), j = rand(0, n - 1); while (j === i || vals[j] === vals[i]) { j = rand(0, n - 1); if (j !== i && vals[j] === vals[i]) vals[j]++; }
  if (vals[i] < vals[j]) [i, j] = [j, i];
  return { prompt: 'mp_bar', sub: { k: 'mq_bar_more', a: labels[i], b: labels[j] }, tex: '', ans: vals[i] - vals[j], ansTex: String(vals[i] - vals[j]), type: 'int', svg: barSvg(vals, labels), steps: [S('ms_read_bar', vals[i] + ' - ' + vals[j] + ' = ' + (vals[i] - vals[j]))] };
}
function listTex(a) { return a.join(',\\ '); }
function genMode(diff) {
  const m = rand(1, 12), len = diff === 1 ? 6 : 9, a = [m, m, m];
  while (a.length < len) { const v = rand(1, 15); if (v !== m && a.filter(x => x === v).length < 2) a.push(v); }
  a.sort(() => Math.random() - 0.5);
  return { prompt: 'mp_mode', tex: listTex(a), ans: m, ansTex: String(m), type: 'int', steps: [S('ms_mode', m + ':\\ 3 \\times')] };
}
function genRange(diff) {
  const len = diff === 1 ? 5 : 7, a = []; for (let i = 0; i < len; i++) a.push(diff === 3 ? nz(-12, 30) : rand(2, 60));
  const mx = Math.max(...a), mn = Math.min(...a);
  return { prompt: 'mp_range', tex: listTex(a), ans: mx - mn, ansTex: String(mx - mn), type: 'int', steps: [S('ms_range', mx + ' - ' + par(mn) + ' = ' + (mx - mn))] };
}
function genMean(diff) {
  const n = diff === 1 ? 4 : rand(5, 6), mean = rand(4, diff === 3 ? 60 : 25), a = [];
  for (let i = 0; i < n - 1; i++) a.push(mean + rand(-5, 5));
  a.push(mean * n - a.reduce((s, v) => s + v, 0));
  if (a[n - 1] < 0) return genMean(diff);
  a.sort(() => Math.random() - 0.5);
  const sum = mean * n;
  return { prompt: 'mp_mean', tex: listTex(a), ans: mean, ansTex: String(mean), type: 'int', steps: [S('ms_sum', a.join(' + ') + ' = ' + sum), S('ms_divn', '\\frac{' + sum + '}{' + n + '} = ' + mean, n)] };
}
function genMedian(diff) {
  const n = diff === 3 ? 6 : diff === 2 ? 7 : 5, a = []; for (let i = 0; i < n; i++) a.push(rand(1, 40));
  const s = a.slice().sort((x, y) => x - y);
  const med = n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
  const steps = [S('ms_sort', listTex(s))];
  if (n % 2 === 0) steps.push(S('ms_mid2', '\\frac{' + s[n / 2 - 1] + ' + ' + s[n / 2] + '}{2} = ' + med));
  else steps.push(S('ms_middle', String(med)));
  return { prompt: 'mp_median', tex: listTex(a), ans: med, ansTex: String(med), type: 'dec', steps };
}
function genIQR(diff) {
  const n = diff === 1 ? 7 : 11, a = []; for (let i = 0; i < n; i++) a.push(rand(2, 50));
  const s = a.slice().sort((x, y) => x - y), h = (n - 1) / 2;
  const lower = s.slice(0, h), upper = s.slice(h + 1);
  const med = v => v.length % 2 ? v[(v.length - 1) / 2] : (v[v.length / 2 - 1] + v[v.length / 2]) / 2;
  const q1 = med(lower), q3 = med(upper), v = dec(q3 - q1);
  return { prompt: 'mp_iqr', tex: listTex(diff === 1 ? s : a), ans: v, ansTex: String(v), type: 'dec',
    steps: [S('ms_sort', listTex(s)), S('ms_q', 'Q_1 = ' + q1 + ',\\quad Q_3 = ' + q3), S('ms_iqr', q3 + ' - ' + q1 + ' = ' + v)] };
}
function genMAD(diff) {
  const n = diff === 1 ? 4 : 5, mean = rand(5, 20), a = [];
  for (let i = 0; i < n - 1; i++) a.push(mean + rand(-6, 6));
  const last = mean * n - a.reduce((s, v) => s + v, 0); if (last < 0) return genMAD(diff); a.push(last);
  const devs = a.map(v => Math.abs(v - mean)), mad = dec(devs.reduce((s, v) => s + v, 0) / n);
  return { prompt: 'mp_mad', tex: listTex(a), ans: mad, ansTex: String(mad), type: 'dec',
    steps: [S('ms_divn', '\\bar{x} = \\frac{' + mean * n + '}{' + n + '} = ' + mean, n), S('ms_dev', devs.join(',\\ ')), S('ms_mad', '\\frac{' + devs.reduce((s, v) => s + v, 0) + '}{' + n + '} = ' + mad)] };
}
const DOT = { r: '🔴', b: '🔵', g: '🟢', y: '🟡' };
function genProb(diff) {
  const keys = diff === 1 ? ['r', 'b'] : ['r', 'b', 'g', 'y'].slice(0, rand(3, 4)), cnt = {}; keys.forEach(k => cnt[k] = rand(1, diff === 1 ? 5 : 7));
  const tot = keys.reduce((s, k) => s + cnt[k], 0), want = pick(keys);
  const notC = diff === 3 && Math.random() < 0.5;
  const fav = notC ? tot - cnt[want] : cnt[want], f = simp(fav, tot);
  const bag = '<div class="bag">' + keys.map(k => DOT[k].repeat(cnt[k])).join('') + '</div>';
  return { prompt: 'mp_prob', sub: { k: notC ? 'mq_prob_not' : 'mq_prob', a: DOT[want] }, html: bag, tex: '', ans: f, ansTex: fracTex(fav, tot), type: 'frac',
    steps: [S('ms_fav', '\\text{' + fav + '}'), S('ms_total_out', String(tot)), S('ms_prob', '\\frac{' + fav + '}{' + tot + '}' + (f.d !== tot ? ' = ' + fracTex(fav, tot) : ''))] };
}
function genCompound(diff) {
  const k = diff === 1 ? 'one' : pick(['even', 'less', 'one']);
  const side = pick(['H', 'T']);
  let fav, cond;
  if (k === 'one') { const v = rand(1, 6); fav = 1; cond = 'n = ' + v; }
  else if (k === 'even') { fav = 3; cond = 'n\\ \\text{even}'; }
  else { const v = rand(2, 6); fav = v - 1; cond = 'n < ' + v; }
  const tot = 12, f = simp(fav, tot);
  return { prompt: 'mp_compound', tex: 'P(' + side + '\\ \\text{and}\\ ' + cond + ')', ans: f, ansTex: fracTex(fav, tot), type: 'frac',
    steps: [S('ms_indep', '\\frac{1}{2} \\times \\frac{' + fav + '}{6} = \\frac{' + fav + '}{12}' + (f.d !== 12 ? ' = ' + fracTex(fav, tot) : ''))] };
}
function genPredict(diff) {
  const m = diff === 1 ? rand(2, 6) : pick([1.5, 2.5, 3.5, 0.5, 4]) * (diff === 3 && Math.random() < 0.4 ? -1 : 1), b = rand(2, 30), x = rand(2, 12), v = dec(m * x + b);
  return { prompt: 'mp_predict', tex: 'y = ' + m + 'x + ' + b + ',\\qquad x = ' + x, ans: v, ansTex: 'y = ' + v, type: 'dec', steps: [S('ms_sub_val', 'y = ' + m + '(' + x + ') + ' + b), S('ms_calc', '= ' + v)] };
}

// ---------------- The MAP skill map ----------------
// area, band (0 = below 191 … 5 = 231–240), std = Common Core standard, pre = prerequisite skill ids
const MAP_SKILLS = [
  { id: 'oat-missing', area: 'oat', band: 0, std: '3.OA.A.4', gen: genMissing, titleKey: 'm_missing' },
  { id: 'oat-pattern', area: 'oat', band: 0, std: '4.OA.C.5', gen: genPattern, titleKey: 'm_pattern' },
  { id: 'oat-order', area: 'oat', band: 1, std: '5.OA.A.1', gen: genOrder, titleKey: 'm_order', pre: ['num-times'] },
  { id: 'oat-rule', area: 'oat', band: 1, std: '5.OA.B.3', gen: genRule, titleKey: 'm_rule', pre: ['oat-pattern'] },
  { id: 'oat-evaluate', area: 'oat', band: 2, std: '6.EE.A.2c', gen: genEvaluate, titleKey: 'm_evaluate', pre: ['oat-order'] },
  { id: 'oat-onestep', area: 'oat', band: 2, std: '6.EE.B.7', gen: genOneStep, titleKey: 'm_onestep', pre: ['oat-missing'] },
  { id: 'oat-combine', area: 'oat', band: 3, std: '7.EE.A.1', gen: genCombine, titleKey: 'm_combine', pre: ['oat-evaluate'] },
  { id: 'oat-distribute', area: 'oat', band: 3, std: '6.EE.A.3', gen: genDistribute, titleKey: 'm_distribute', pre: ['oat-evaluate'] },
  { ref: 'two-step', area: 'oat', band: 4, std: '7.EE.B.4a', pre: ['oat-onestep'] },
  { ref: 'g9-ineq', area: 'oat', band: 4, std: '7.EE.B.4b', pre: ['two-step'] },
  { ref: 'both-sides', area: 'oat', band: 5, std: '8.EE.C.7', pre: ['two-step', 'oat-combine'] },
  { ref: 'slope', area: 'oat', band: 5, std: '8.EE.B.6', pre: ['num-fracdiv'] },
  { ref: 'g9-sequences', area: 'oat', band: 5, std: 'F-BF.A.2', pre: ['oat-pattern'] },
  { ref: 'g9-intercepts', area: 'oat', band: 5, std: 'A-CED.A.2', pre: ['oat-onestep'] },

  { id: 'num-times', area: 'num', band: 0, std: '4.NBT.B.5', gen: genTimes, titleKey: 'm_times' },
  { id: 'num-place', area: 'num', band: 0, std: '4.NBT.A.2', gen: genPlace, titleKey: 'm_place' },
  { ref: 'fractions', area: 'num', band: 1, std: '5.NF.A.1' },
  { id: 'num-decimal', area: 'num', band: 1, std: '5.NBT.B.7', gen: genDecimal, titleKey: 'm_decimal', pre: ['num-place'] },
  { id: 'num-fracdiv', area: 'num', band: 2, std: '6.NS.A.1', gen: genFracDiv, titleKey: 'm_fracdiv', pre: ['fractions'] },
  { id: 'num-unitrate', area: 'num', band: 2, std: '6.RP.A.2', gen: genUnitRate, titleKey: 'm_unitrate', pre: ['num-decimal'] },
  { id: 'num-percent', area: 'num', band: 3, std: '6.RP.A.3c', gen: genPercent, titleKey: 'm_percent', pre: ['num-unitrate'] },
  { id: 'num-integers', area: 'num', band: 3, std: '7.NS.A.1', gen: genIntegers, titleKey: 'm_integers' },
  { id: 'num-proportion', area: 'num', band: 4, std: '7.RP.A.2', gen: genProportion, titleKey: 'm_proportion', pre: ['num-unitrate'] },
  { id: 'num-exponents', area: 'num', band: 4, std: '8.EE.A.1', gen: genExponents, titleKey: 'm_exponents', pre: ['num-integers'] },
  { id: 'num-sqrt', area: 'num', band: 5, std: '8.EE.A.2', gen: genSqrt, titleKey: 'm_sqrt', pre: ['num-exponents'] },
  { id: 'num-sci', area: 'num', band: 5, std: '8.EE.A.3', gen: genSci, titleKey: 'm_sci', pre: ['num-exponents'] },

  { id: 'geo-rect', area: 'geo', band: 0, std: '3.MD.C.7', gen: genRect, titleKey: 'm_rect' },
  { id: 'geo-line', area: 'geo', band: 0, std: '4.MD.C.7', gen: genLineAngle, titleKey: 'm_line' },
  { id: 'geo-triangle', area: 'geo', band: 1, std: '8.G.A.5', gen: genTriangle, titleKey: 'm_triangle', pre: ['geo-line'] },
  { id: 'geo-box', area: 'geo', band: 1, std: '5.MD.C.5', gen: genBox, titleKey: 'm_box', pre: ['geo-rect'] },
  { id: 'geo-areatri', area: 'geo', band: 2, std: '6.G.A.1', gen: genAreaTri, titleKey: 'm_areatri', pre: ['geo-rect'] },
  { id: 'geo-coord', area: 'geo', band: 2, std: '6.NS.C.8', gen: genCoord, titleKey: 'm_coord', pre: ['num-integers'] },
  { id: 'geo-circle', area: 'geo', band: 3, std: '7.G.B.4', gen: genCircle, titleKey: 'm_circle' },
  { id: 'geo-surface', area: 'geo', band: 3, std: '6.G.A.4', gen: genSurface, titleKey: 'm_surface', pre: ['geo-box'] },
  { ref: 'pythagoras', area: 'geo', band: 4, std: '8.G.B.7', pre: ['num-sqrt'] },
  { id: 'geo-anglerel', area: 'geo', band: 4, std: '7.G.B.5', gen: genAngleRel, titleKey: 'm_anglerel', pre: ['geo-line'] },
  { id: 'geo-cylinder', area: 'geo', band: 5, std: '8.G.C.9', gen: genCylinder, titleKey: 'm_cylinder', pre: ['geo-circle'] },
  { id: 'geo-transform', area: 'geo', band: 5, std: '8.G.A.3', gen: genTransform, titleKey: 'm_transform', pre: ['geo-coord'] },

  { id: 'stat-bar', area: 'stat', band: 0, std: '3.MD.B.3', gen: genBar, titleKey: 'm_bar' },
  { id: 'stat-mode', area: 'stat', band: 0, std: '6.SP.B.5c', gen: genMode, titleKey: 'm_mode' },
  { id: 'stat-bardiff', area: 'stat', band: 1, std: '3.MD.B.3', gen: genBarDiff, titleKey: 'm_bardiff', pre: ['stat-bar'] },
  { id: 'stat-range', area: 'stat', band: 1, std: '6.SP.A.3', gen: genRange, titleKey: 'm_range' },
  { id: 'stat-mean', area: 'stat', band: 2, std: '6.SP.B.5c', gen: genMean, titleKey: 'm_mean', pre: ['oat-order'] },
  { id: 'stat-median', area: 'stat', band: 2, std: '6.SP.B.5c', gen: genMedian, titleKey: 'm_median', pre: ['stat-range'] },
  { id: 'stat-iqr', area: 'stat', band: 3, std: '6.SP.B.5c', gen: genIQR, titleKey: 'm_iqr', pre: ['stat-median'] },
  { id: 'stat-mad', area: 'stat', band: 3, std: '6.SP.B.5c', gen: genMAD, titleKey: 'm_mad', pre: ['stat-mean'] },
  { id: 'stat-prob', area: 'stat', band: 4, std: '7.SP.C.5', gen: genProb, titleKey: 'm_prob', pre: ['fractions'] },
  { id: 'stat-compound', area: 'stat', band: 4, std: '7.SP.C.8', gen: genCompound, titleKey: 'm_compound', pre: ['stat-prob'] },
  { ref: 'g9-twoway', area: 'stat', band: 5, std: '8.SP.A.4', pre: ['stat-prob'] },
  { id: 'stat-predict', area: 'stat', band: 5, std: '8.SP.A.3', gen: genPredict, titleKey: 'm_predict', pre: ['oat-evaluate'] },
];
// join MAP skills with the course skills already in engine.js (they keep their HMH lesson tags)
for (const m of MAP_SKILLS) {
  if (m.ref) { const s = SKILLS.find(x => x.id === m.ref); Object.assign(s, { area: m.area, band: m.band, std: m.std, pre: m.pre || [], map: true }); }
  else { SKILLS.push({ id: m.id, grade: 'map', area: m.area, band: m.band, std: m.std, pre: m.pre || [], titleKey: m.titleKey, gen: m.gen, type: 'auto', map: true }); }
}
// area codes for the course skills that are not in a band (stay in "Course skills")
const AREA_KEY = { 'Operations & Algebraic Thinking': 'oat', 'Real & Complex Number Systems': 'num', 'Geometry': 'geo', 'Statistics & Probability': 'stat' };
SKILLS.forEach(s => { if (!s.map && s.area && AREA_KEY[s.area]) s.areaK = AREA_KEY[s.area]; if (s.map) s.areaK = s.area; });
const mapSkills = (area, band) => SKILLS.filter(s => s.map && s.areaK === area && (band === undefined || s.band === band));

// answer checking for the new 'dec' type (and the generator's own type when skill.type is 'auto')
function checkMap(q, skill, input) {
  const type = q.type || skill.type;
  if (type === 'dec') {
    const s = cleanNum(input.v);
    if (!/^-?\d*\.?\d+$/.test(s)) return 'invalid';
    return Math.abs(Number(s) - q.ans) < 1e-6 ? 'correct' : 'wrong';
  }
  return checkAny(q, Object.assign({}, skill, { type }), input);
}
if (typeof module !== 'undefined') Object.assign(module.exports, { AREAS, BANDS, MAP_SKILLS, bandOfRit, mapSkills, checkMap });
