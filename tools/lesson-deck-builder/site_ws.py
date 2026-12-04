"""Make the 4.2 and 4.4 Omega worksheets from the 4.1 worksheet's system."""
import re
SRC = "/home/claude/ais-sat/source/worksheets/g9-algebra-4-1-relations-functions.html"
T = open(SRC).read()

FRAC_CSS = """.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.05;margin:0 .12em;font-size:.95em}
.fr span:first-child{border-bottom:2px solid currentColor;padding:0 .15em}.fr span:last-child{padding:0 .15em}
.vid{margin-top:12px}.vid summary{cursor:pointer;color:var(--green);font-weight:600;min-height:44px;display:flex;align-items:center}
.vid video{width:100%;border-radius:12px;margin-top:6px;background:#000}
"""

def make(cfg):
    s = T
    s = s.replace("<title>4.1 Relations and Functions – Eid Al Etihad</title>", f"<title>{cfg['title']}</title>")
    s = re.sub(r"/\* Same system as 3\.1.*?\*/", cfg["comment"], s, flags=re.S)
    s = s.replace("@media(max-width:760px)", FRAC_CSS + "@media(max-width:760px)", 1)
    a = s.index('<header class="band">'); b = s.index('</div></header>') + len('</div></header>')
    s = s[:a] + cfg["header"] + s[b:]
    s = s.replace("Score 0 / 15", f"Score 0 / {cfg['n']}").replace('id="big">0 / 15', f'id="big">0 / {cfg["n"]}')
    a = s.index('  <section class="part"><h2>Part A'); b = s.index('  <section class="result" id="res">')
    s = s[:a] + cfg["parts_html"] + s[b:]
    s = s.replace("<footer><p>Graphs are drawn on a grid. Prices are for practice only. Write every step in your notebook as well.</p></footer>",
                  f"<footer><p>{cfg['footer']}</p></footer>")
    a = s.index("const FN=['Function','Not a function'];"); b = s.index("];\n\nconst esc=") + 2
    s = s[:a] + "const fr=(a,b)=>`<span class=\"fr\"><span>${a}</span><span>${b}</span></span>`;\n" + cfg["consts"] + "\nconst Q=[\n" + cfg["Q"] + "\n];" + s[b:]
    s = s.replace("const KEY='relfun41-uae'", f"const KEY='{cfg['key']}'")
    s = s.replace("const parts={A:'Domain and range',B:'Mapping diagrams',C:'Tables',D:'Vertical line test',E:'Function notation'};", f"const parts={cfg['parts']};")
    s = s.replace("got>=11?'Nearly there!':got>=5?", "got>=tot-4?'Nearly there!':got>=5?")
    s = s.replace("· 4.1 Relations and Functions ·", f"· {cfg['short']} ·")
    s = s.replace("window.AISWS={id:'g9-algebra-4-1',title:'4.1 Relations and Functions'", f"window.AISWS={{id:'{cfg['id']}',title:'{cfg['short']}'")
    s = s.replace("– 4.1 Relations and Functions (Eid Al Etihad) –", f"– {cfg['short']} –")
    assert "4.1" not in s.split("<script>")[1].replace("4.1)", ""), "leftover 4.1"
    open(cfg["out"], "w").write(s)

def header(kick, h1, lo, std, formula, tipline, keys, video, vlabel, scene_label, scene_svg):
    k = "".join(f"<span>{x}</span>" for x in keys)
    return f"""<header class="band"><div class="wrap hero">
  <div>
    <a class="back" href="../worksheets.html#grade-9">← All worksheets</a>
    <div class="kick">{kick}</div>
    <h1>{h1}</h1>
    <div class="lo"><b>LO:</b> {lo}<br>
      <span class="tip">{std}</span></div>
    <div class="formula">{formula}</div>
    <div class="tip">{tipline}</div>
    <div class="keys" aria-label="Keywords">{k}</div>
    <details class="vid"><summary>▶ Watch the lesson video ({vlabel}) before you start</summary>
      <video controls preload="none" playsinline src="../assets/video/{video}" poster="../assets/video/{video.replace('.mp4','.jpg')}"></video></details>
    <div class="tip calc-tip">Need a calculator? Tap <b>Calculator</b> at the bottom right. <a href="#" data-calc-video>▶ Watch how to use it</a></div>
    <div class="who">
      <div><label for="nm">Your name</label><input id="nm" autocomplete="name" placeholder="First and last name"></div>
      <div><label for="cl">Class</label><input id="cl" placeholder="e.g. 9B4"></div>
    </div>
  </div>
  <div class="scene" aria-label="{scene_label}">
    {scene_svg}
  </div>
</div></header>"""

SKY = """<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe3f5"/><stop offset="1" stop-color="#f6fbfd"/></linearGradient>
        <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#C8102E"/></marker>
        <marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1f6fd1"/></marker></defs>
      <rect width="640" height="400" fill="url(#sk)"/><circle cx="590" cy="58" r="28" fill="#ffd34d"/>
      <g fill="#9fb4c3"><rect x="430" y="250" width="34" height="122"/><rect x="470" y="210" width="28" height="162"/><path d="M512 372V150l12-70 12 70v222z"/><rect x="548" y="230" width="30" height="142"/><rect x="584" y="270" width="40" height="102"/></g>
      <g transform="translate(600 120)"><rect x="-2" y="0" width="4" height="150" fill="#59636b"/><rect x="2" y="0" width="12" height="27" fill="#C8102E"/><rect x="14" y="0" width="34" height="9" fill="#00843D"/><rect x="14" y="9" width="34" height="9" fill="#fff"/><rect x="14" y="18" width="34" height="9" fill="#111"/></g>
      <rect x="0" y="372" width="640" height="28" fill="#e9dcbc"/>"""

def gridsvg(ox, oy, u, nx, ny):
    g = "".join(f'<line x1="{ox+i*u}" y1="{oy-ny*u}" x2="{ox+i*u}" y2="{oy}" stroke="#15191c" stroke-opacity=".12"/>' for i in range(nx + 1))
    g += "".join(f'<line x1="{ox}" y1="{oy-j*u}" x2="{ox+nx*u}" y2="{oy-j*u}" stroke="#15191c" stroke-opacity=".12"/>' for j in range(ny + 1))
    g += f'<rect x="{ox-10}" y="{oy-ny*u-10}" width="{nx*u+20}" height="{ny*u+20}" rx="10" fill="#fff" fill-opacity=".75"/>'
    return g

# ---------------- 4.2 ----------------
ox, oy, u = 70, 330, 40   # origin, unit; grid x 0..7, y 0..7 (y up)
P = lambda x, y: (ox + x * u, oy - y * u)
scene42 = f"""<svg viewBox="0 0 640 400" role="img">{SKY}
      {gridsvg(ox, oy, u, 8, 7)}{''.join(f'<line x1="{ox+i*u}" y1="{oy-7*u}" x2="{ox+i*u}" y2="{oy}" stroke="#15191c" stroke-opacity=".12"/>' for i in range(9))}{''.join(f'<line x1="{ox}" y1="{oy-j*u}" x2="{ox+8*u}" y2="{oy-j*u}" stroke="#15191c" stroke-opacity=".12"/>' for j in range(8))}
      <line x1="{ox}" y1="{oy}" x2="{ox+8*u}" y2="{oy}" stroke="#15191c" stroke-width="2.5"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy-7*u}" stroke="#15191c" stroke-width="2.5"/>
      <line x1="{P(0,1)[0]}" y1="{P(0,1)[1]}" x2="{P(3,7)[0]}" y2="{P(3,7)[1]}" stroke="#00843D" stroke-width="6" stroke-linecap="round"/>
      <path d="M{P(0,1)[0]} {P(0,1)[1]}V{P(0,3)[1]+8}" stroke="#C8102E" stroke-width="5" marker-end="url(#ah)"/>
      <path d="M{P(0,3)[0]} {P(0,3)[1]}H{P(1,3)[0]-8}" stroke="#1f6fd1" stroke-width="5" marker-end="url(#ab)"/>
      <circle cx="{P(0,1)[0]}" cy="{P(0,1)[1]}" r="9" fill="#1f6fd1" stroke="#fff" stroke-width="3"/><circle cx="{P(1,3)[0]}" cy="{P(1,3)[1]}" r="9" fill="#C8102E" stroke="#fff" stroke-width="3"/>
      <g font-family="Lexend,sans-serif" font-weight="700">
        <text x="{P(0,1)[0]+16}" y="{P(0,1)[1]+8}" font-size="17" fill="#1f6fd1">b = 1 (start)</text>
        <text x="{P(0,2)[0]-14}" y="{P(0,2)[1]+6}" font-size="17" fill="#C8102E" text-anchor="end">up 2</text>
        <text x="{P(0.5,3)[0]}" y="{P(0,3)[1]-26}" font-size="17" fill="#1f6fd1" text-anchor="middle">right 1</text>
        <rect x="250" y="26" width="250" height="44" rx="12" fill="#00843D"/><text x="375" y="56" text-anchor="middle" font-size="22" fill="#fff">f(x) = 2x + 1</text>
      </g></svg>"""

Q42 = r""" {p:'A',id:'a1',kind:'pick',opts:LIN,ans:'Linear',t:'Is <b>f(x) = 3x − 4</b> a linear function?',d:{k:'card',rows:[['f(x) = 3x − 4','big'],['Look at the power of x','l'],['x¹ → straight line','sm']]},hint:'Look at x. Does it have a little power like ² on it? Is it at the bottom of a fraction?',steps:['x has power 1 (no x², no x at the bottom)','So the graph is a straight line','f(x) = 3x − 4 is linear ✓']},
 {p:'A',id:'a2',kind:'pick',opts:LIN,ans:'Not linear',t:'Is <b>f(x) = x² + 5</b> a linear function?',d:{k:'card',rows:[['f(x) = x² + 5','big'],['Look at the power of x','l'],['x² makes a curve','sm']]},hint:'x² means x × x. Does a squared x make a straight line or a curve?',steps:['x has a power of 2 (x²)','x² makes a U-shaped curve, not a straight line','So it is NOT linear']},
 {p:'A',id:'a3',kind:'pick',opts:['y = 4x² + 1','y = 7 − 2x','y = √x + 1'],ans:'y = 7 − 2x',t:'Which one is a <b>linear</b> function?',d:{k:'card',rows:[['y = 4x² + 1','l'],['y = 7 − 2x','l'],['y = √x + 1','l']]},hint:'A linear function has x on its own (power 1). No x², no √x.',steps:['y = 4x² + 1 has x² → curve','y = √x + 1 has a square root → curve','y = 7 − 2x = −2x + 7: x has power 1 → linear ✓']},
 {p:'B',id:'b1',t:'f(x) = 5x − 3. What is the <b>slope m</b>?',ans:5,tol:.01,d:{k:'card',rows:[['f(x) = 5x − 3','big'],['m = the number WITH x','l'],['b = the number ALONE','sm']]},hint:'In f(x) = mx + b, the slope is the number in front of x.',steps:['Compare with f(x) = mx + b','The number in front of x is 5','m = 5']},
 {p:'B',id:'b2',t:'f(x) = −2x + 7. What is the <b>y-intercept b</b>?',ans:7,tol:.01,d:{k:'card',rows:[['f(x) = −2x + 7','big'],['b = where the line','l'],['crosses the y-axis','l']]},hint:'b is the number on its own, with no x.',steps:['Compare with f(x) = mx + b','m = −2 and b = 7','The line crosses the y-axis at (0, 7)']},
 {p:'B',id:'b3',kind:'pick',opts:['Ali is right','Ali is wrong: he swapped m and b'],ans:'Ali is wrong: he swapped m and b',t:`Ali says: “In f(x) = ${fr(1,2)}x + 5, the slope is 5 and the y-intercept is ${fr(1,2)}.” Is he right?`,d:{k:'card',rows:[['m = number WITH x','l'],['b = number ALONE','l'],['Which is which?','sm']]},hint:'The slope is the number WITH x. The y-intercept is the number ALONE.',steps:[`The number with x is ${fr(1,2)}, so m = ${fr(1,2)}`,'The number alone is 5, so b = 5','Ali swapped them: he is wrong']},
 {p:'C',id:'c1',t:'Use the graph. What is the <b>slope</b> of the line?',ans:2,tol:.01,d:{k:'plot',x0:-2,x1:5,y0:-2,y1:5,lines:[[[0,-1],[2,3]]],pts:[[0,-1,'(0, −1)'],[2,3,'(2, 3)']],rr:{a:[0,-1],b:[2,3],rise:'rise',run:'run'}},hint:'Count the rise (up) and the run (right) between the two points. Then rise ÷ run.',steps:['Rise = 3 − (−1) = 4 (up 4)','Run = 2 − 0 = 2 (right 2)',`m = ${fr(4,2)} = 2`]},
 {p:'C',id:'c2',kind:'pick',opts:['(4, −1)','(3, −2)','(−4, 5)'],ans:'(4, −1)',t:`Graph f(x) = −${fr(3,4)}x + 2. Start at (0, 2) and use the slope once. Which point do you reach?`,d:{k:'plot',x0:-2,x1:6,y0:-3,y1:4,pts:[[0,2,'(0, 2)']]},hint:`The slope −${fr(3,4)} means go DOWN 3 and RIGHT 4.`,steps:['Start at b: (0, 2)',`Slope −${fr(3,4)}: down 3, right 4`,'0 + 4 = 4 and 2 − 3 = −1, so the point is (4, −1)']},
 {p:'C',id:'c3',kind:'pick',opts:['f(x) = −2x + 3','f(x) = 3x − 2','f(x) = 2x + 3'],ans:'f(x) = −2x + 3',t:'Which equation matches this graph?',d:{k:'plot',x0:-2,x1:4,y0:-3,y1:5,lines:[[[0,3],[1,1]]],pts:[[0,3,'(0, 3)'],[1,1,'(1, 1)']]},hint:'Find b first: where does the line cross the y-axis? Then: is the line uphill or downhill?',steps:['The line crosses the y-axis at 3, so b = 3','From (0, 3) to (1, 1): down 2, right 1, so m = −2','f(x) = −2x + 3 ✓']},
 {p:'D',id:'d1',t:'f(x) = −4x + 9. Find <b>f(2)</b>.',ans:1,tol:.01,d:{k:'card',rows:[['f(x) = −4x + 9','big'],['f(2) = −4(2) + 9','l'],['= ?','l']]},hint:'Put 2 in place of x: −4 × 2 + 9.',steps:['f(2) = −4(2) + 9','= −8 + 9','= 1. So (2, 1) is on the line']},
 {p:'D',id:'d2',t:'f(x) = 3x − 5. Find x when <b>f(x) = 10</b>.',ans:5,tol:.01,d:{k:'card',rows:[['3x − 5 = 10','big'],['add 5, then divide by 3','l'],['x = ?','l']]},hint:'Solve 3x − 5 = 10. Add 5 to both sides first.',steps:['3x − 5 = 10','3x = 15','x = 5. Check: 3(5) − 5 = 10 ✓']},
 {p:'E',id:'e1',t:'💧 A water tank in Al Ain has 400 L. It leaks 20 L every hour: <b>W(x) = 400 − 20x</b>. After how many hours is it <b>empty</b>?',unit:'hours',ans:20,tol:.01,d:{k:'plot',x0:0,x1:24,y0:0,y1:450,gx:2,gy:50,lx:4,ly:100,lines:[[[0,400],[20,0]]],pts:[[0,400,'(0, 400)'],[20,0,'empty']],xl:'hours',yl:'litres'},hint:'Empty means W(x) = 0. Solve 400 − 20x = 0.',steps:['Empty: 400 − 20x = 0','20x = 400','x = 20 hours. Domain: 0 ≤ x ≤ 20']},
 {p:'E',id:'e2',t:'🚕 A Dubai taxi costs AED 12 to start plus AED 2 per km: <b>f(x) = 2x + 12</b>. How much is a <b>9 km</b> ride?',unit:'AED',ans:30,tol:.01,d:{k:'card',rows:[['f(x) = 2x + 12','big'],['m = AED 2 per km · b = AED 12 start','sm'],['f(9) = ?','l']]},hint:'Put 9 in place of x: 2 × 9 + 12.',steps:['f(9) = 2(9) + 12','= 18 + 12','= AED 30']},
 {p:'E',id:'e3',t:'✈️ A plane landing at DXB is at 12,000 m and comes down 600 m each minute: <b>H(t) = 12000 − 600t</b>. The domain is 0 ≤ t ≤ <b>?</b>',unit:'minutes',ans:20,tol:.01,d:{k:'plot',x0:0,x1:24,y0:0,y1:13000,gx:2,gy:1000,lx:4,ly:4000,lines:[[[0,12000],[20,0]]],pts:[[0,12000,'start'],[20,0,'lands']],xl:'minutes',yl:'height (m)'},hint:'The plane lands when H(t) = 0. Solve 12000 − 600t = 0.',steps:['Lands: 12000 − 600t = 0','600t = 12000','t = 20, so the domain is 0 ≤ t ≤ 20 (the range is 0 ≤ H ≤ 12000)']},
 {p:'E',id:'e4',kind:'pick',opts:['Dots only (discrete)','A solid line (continuous)'],ans:'Dots only (discrete)',t:'🎟️ Museum tickets cost AED 25 each: <b>C(n) = 25n</b>, where n is the number of tickets. How should the graph look?',d:{k:'card',rows:[['C(n) = 25n','big'],['n = 0, 1, 2, 3, …','l'],['Can you buy 2.5 tickets?','sm']]},hint:'Can n be a part like 1.5? Whole numbers only means dots.',steps:['You can only buy whole tickets: 0, 1, 2, 3, …','So the domain is whole numbers only','The graph is separate dots: discrete']}"""

parts42 = """  <section class="part"><h2>Part A · Linear or not?</h2>
    <div class="rule"><div><b>Linear</b> a straight line</div><div><b>x¹</b> power 1 ✓</div><div><b>x²</b> curve ✗</div><div><b>x at the bottom</b> curve ✗</div></div>
    <p class="mut">Warm-up. Tap the correct answer.</p><div id="A"></div></section>
  <section class="part"><h2>Part B · Slope m and y-intercept b</h2><p class="mut">In <b>f(x) = mx + b</b>: <b>m</b> is the number WITH x (the slope), <b>b</b> is the number ALONE (the y-intercept, the start).</p><div id="B"></div></section>
  <section class="part"><h2>Part C · Graphs</h2><p class="mut">Slope = <span class="fr"><span>rise</span><span>run</span></span>. Plot b first, then go up (+) or down (−), then right. Type a fraction like 2/3 if you need one.</p><div id="C"></div></section>
  <section class="part"><h2>Part D · Using the function</h2><p class="mut">Put the number in place of x and work it out. Or solve an equation to find x.</p><div id="D"></div></section>
  <section class="part"><h2>Part E · Real life, domain and range</h2><p class="mut">In real life, the <b>domain</b> is only the x-values that make sense (no negative time, stop when it is empty or lands).</p><div id="E"></div></section>

"""

make(dict(
    title="4.2 Linear Functions – Omega Worksheets", out="/home/claude/ais-sat/source/worksheets/g9-algebra-4-2-linear-functions.html",
    comment="/* Same system as 4.1: UAE flag colours, Lexend, stacked question cards with hints and worked steps.\n   Lesson: 4.2 Linear Functions (LO, standards F.IF.C.7a, F.IF.B.5, F.IF.A.2; slope-intercept form, graphing, domain and range) */",
    header=header("Grade 9 Algebra 1 · Module 4", "4.2 Linear Functions", "I can identify a linear function, find its slope and y-intercept, and graph it.",
                  "Standards: F.IF.C.7a, F.IF.B.5, F.IF.A.2 · In simple words: read m and b in f(x) = mx + b and draw the straight line.",
                  "f(x) = mx + b <small>(m = slope, b = y-intercept)</small>", "<b>Graph in 3 steps:</b> ① plot (0, b) ② use the slope: up or down, then right ③ join the dots with a ruler.",
                  ["linear function", "slope m", "y-intercept b", "slope-intercept form", "domain", "range", "discrete", "continuous"],
                  "4-2-linear-functions.mp4", "5 min", "A grid with the line f(x) = 2x + 1. A blue dot marks the start b = 1, a red arrow goes up 2 and a blue arrow goes right 1. A UAE flag flies beside the Dubai skyline.", scene42),
    n=15, parts_html=parts42, footer="Graphs are drawn on a grid. Prices are for practice only. Write every step in your notebook as well.",
    consts="const LIN=['Linear','Not linear'];", Q=Q42, key="linfun42-uae",
    parts="{A:'Linear or not',B:'Slope and y-intercept',C:'Graphs',D:'Using f(x)',E:'Real life'}",
    short="4.2 Linear Functions", id="g9-algebra-4-2"))

# ---------------- 4.4 ----------------
ox, oy, u = 70, 340, 36
P = lambda x, y: (ox + x * u, oy - y * u)
scene44 = f"""<svg viewBox="0 0 640 400" role="img">{SKY}
      {gridsvg(ox, oy, u, 9, 8)}{''.join(f'<line x1="{ox+i*u}" y1="{oy-8*u}" x2="{ox+i*u}" y2="{oy}" stroke="#15191c" stroke-opacity=".12"/>' for i in range(10))}{''.join(f'<line x1="{ox}" y1="{oy-j*u}" x2="{ox+9*u}" y2="{oy-j*u}" stroke="#15191c" stroke-opacity=".12"/>' for j in range(9))}
      <line x1="{ox}" y1="{oy}" x2="{ox+9*u}" y2="{oy}" stroke="#15191c" stroke-width="2.5"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy-8*u}" stroke="#15191c" stroke-width="2.5"/>
      <line x1="{P(0,1)[0]}" y1="{P(0,1)[1]}" x2="{P(8.5,8)[0]}" y2="{P(8.5,8)[1]-0.06*u}" stroke="#00843D" stroke-width="6" stroke-linecap="round" opacity=".9"/>
      <circle cx="{P(3,3.5)[0]}" cy="{P(3,3.5)[1]}" r="10" fill="#E07B00" stroke="#fff" stroke-width="3"/>
      <g font-family="Lexend,sans-serif" font-weight="700">
        <text x="{P(3,3.5)[0]+16}" y="{P(3,3.5)[1]+24}" font-size="17" fill="#E07B00">one point (x₁, y₁)</text>
        <text x="{P(6,6)[0]-150}" y="{P(6,6)[1]-6}" font-size="17" fill="#C8102E">slope m</text>
        <rect x="200" y="22" width="300" height="46" rx="12" fill="#00843D"/><text x="350" y="53" text-anchor="middle" font-size="22" fill="#fff">y − y₁ = m(x − x₁)</text>
      </g></svg>"""

Q44 = r""" {p:'A',id:'a1',t:'y − 4 = 2(x − 3). What is the <b>slope m</b>?',ans:2,tol:.01,d:{k:'card',rows:[['y − 4 = 2(x − 3)','big'],['y − y₁ = m(x − x₁)','l'],['m is in front of the bracket','sm']]},hint:'Compare with y − y₁ = m(x − x₁). The slope is the number in front of the bracket.',steps:['y − y₁ = m(x − x₁)','y − 4 = 2(x − 3)','m = 2']},
 {p:'A',id:'a2',kind:'pick',opts:['(3, 4)','(4, 3)','(−3, −4)'],ans:'(3, 4)',t:'y − 4 = 2(x − 3). Which <b>point</b> is on the line?',d:{k:'card',rows:[['y − 4 = 2(x − 3)','big'],['x₁ is with x, y₁ is with y','l'],['point = (x₁, y₁)','sm']]},hint:'x₁ is the number with x (inside the bracket). y₁ is the number with y. Write (x₁, y₁).',steps:['x − 3 → x₁ = 3','y − 4 → y₁ = 4','The point is (3, 4)']},
 {p:'A',id:'a3',kind:'pick',opts:['(1, −2)','(1, 2)','(−1, 2)'],ans:'(1, −2)',t:'y <b>+</b> 2 = −5(x − 1). Which <b>point</b> is on the line?',d:{k:'card',rows:[['y + 2 = −5(x − 1)','big'],['y + 2 = y − (−2)','l'],['Watch the sign!','sm']]},hint:'The formula has MINUS signs. y + 2 is the same as y − (−2), so y₁ = −2.',steps:['x − 1 → x₁ = 1','y + 2 = y − (−2) → y₁ = −2','The point is (1, −2)']},
 {p:'B',id:'b1',kind:'pick',opts:['y − 12 = 3(x − 2)','y − 2 = 3(x − 12)','y + 12 = 3(x + 2)'],ans:'y − 12 = 3(x − 2)',t:'Which equation has slope <b>3</b> and passes through <b>(2, 12)</b>?',d:{k:'plot',x0:-1,x1:5,y0:0,y1:16,gy:2,ly:4,lines:[[[2,12],[3,15]]],pts:[[2,12,'(2, 12)']]},hint:'x₁ = 2 goes with x, y₁ = 12 goes with y, m = 3 goes in front of the bracket.',steps:['m = 3, x₁ = 2, y₁ = 12','y − y₁ = m(x − x₁)','y − 12 = 3(x − 2)']},
 {p:'B',id:'b2',kind:'pick',opts:['y − 7 = −2(x − 4)','y − 4 = −2(x − 7)','y + 7 = −2(x + 4)'],ans:'y − 7 = −2(x − 4)',t:'Which equation has slope <b>−2</b> and passes through <b>(4, 7)</b>?',d:{k:'card',rows:[['m = −2, point (4, 7)','big'],['y − y₁ = m(x − x₁)','l'],['x₁ = 4, y₁ = 7','sm']]},hint:'Put y₁ = 7 next to y and x₁ = 4 next to x. Keep the minus signs of the formula.',steps:['m = −2, x₁ = 4, y₁ = 7','y − 7 = −2(x − 4)']},
 {p:'B',id:'b3',kind:'pick',opts:['Omar is correct','Wrong: it should be (x − 3)','Wrong: it should be (y + 5)'],ans:'Wrong: it should be (x − 3)',t:'Find the error. Slope −2 through (3, 5). Omar wrote <b>y − 5 = −2(x + 3)</b>.',d:{k:'card',rows:[['Omar: y − 5 = −2(x + 3)','l'],['formula: y − y₁ = m(x − x₁)','l'],['Check the sign in the bracket','sm']]},hint:'The formula is y − y₁ = m(x − x₁). What sign is inside the bracket?',steps:['The formula has x − x₁','x₁ = 3, so the bracket is (x − 3), not (x + 3)','Correct: y − 5 = −2(x − 3)']},
 {p:'C',id:'c1',t:'Write y − 12 = 3(x − 2) as y = 3x + b. What is <b>b</b>?',ans:6,tol:.01,d:{k:'card',rows:[['y − 12 = 3(x − 2)','big'],['y − 12 = 3x − 6','l'],['add 12 to both sides','sm']]},hint:'Open the bracket: 3 × x and 3 × (−2). Then add 12 to both sides.',steps:['y − 12 = 3x − 6 (distribute)','y = 3x − 6 + 12 (add 12)','y = 3x + 6, so b = 6']},
 {p:'C',id:'c2',t:'Write y − 7 = −2(x − 4) as y = −2x + b. What is <b>b</b>?',ans:15,tol:.01,d:{k:'card',rows:[['y − 7 = −2(x − 4)','big'],['y − 7 = −2x + 8','l'],['add 7 to both sides','sm']]},hint:'−2 × (−4) = +8. Then add 7 to both sides.',steps:['y − 7 = −2x + 8 (negative × negative = positive)','y = −2x + 8 + 7','y = −2x + 15, so b = 15']},
 {p:'C',id:'c3',t:`Write y − 1 = ${fr(1,2)}(x − 4) as y = ${fr(1,2)}x + b. What is <b>b</b>?`,ans:-1,tol:.01,d:{k:'card',rows:[['1. Distribute','l'],['2. Add 1 to both sides','l'],['3. Read b','sm']]},hint:`${fr(1,2)} × (−4) = −2. Then add 1 to both sides.`,steps:[`y − 1 = ${fr(1,2)}x − 2`,`y = ${fr(1,2)}x − 2 + 1`,`y = ${fr(1,2)}x − 1, so b = −1`]},
 {p:'D',id:'d1',t:'Find the <b>slope</b> of the line through <b>(2, 9)</b> and <b>(5, 18)</b>.',ans:3,tol:.01,d:{k:'plot',x0:0,x1:6,y0:0,y1:20,gy:2,ly:4,lines:[[[2,9],[5,18]]],pts:[[2,9,'(2, 9)'],[5,18,'(5, 18)']],rr:{a:[2,9],b:[5,18],rise:'rise',run:'run'}},hint:'Slope = change in y ÷ change in x = (18 − 9) ÷ (5 − 2).',steps:[`m = ${fr('18 − 9','5 − 2')}`,`= ${fr(9,3)}`,'= 3']},
 {p:'D',id:'d2',t:'A line passes through <b>(−1, 4)</b> and <b>(3, −4)</b>. Write it as y = −2x + b. What is <b>b</b>?',ans:2,tol:.01,d:{k:'plot',x0:-3,x1:5,y0:-6,y1:6,lx:2,ly:2,lines:[[[-1,4],[3,-4]]],pts:[[-1,4,'(−1, 4)'],[3,-4,'(3, −4)']]},hint:'The slope is −2. Use the point (−1, 4): y − 4 = −2(x + 1). Then simplify.',steps:[`m = ${fr('−4 − 4','3 − (−1)')} = ${fr('−8',4)} = −2`,'y − 4 = −2(x − (−1)) = −2(x + 1)','y − 4 = −2x − 2 → y = −2x + 2, so b = 2']},
 {p:'D',id:'d3',t:'🪣 A tank has <b>70 L after 2 minutes</b> and <b>40 L after 5 minutes</b>. What is the slope (litres per minute)?',unit:'L per min',ans:-10,tol:.01,d:{k:'plot',x0:0,x1:10,y0:0,y1:100,gy:10,ly:20,lines:[[[2,70],[5,40]]],pts:[[2,70,'(2, 70)'],[5,40,'(5, 40)']],rr:{a:[2,70],b:[5,40],rise:'−30',run:'3'},xl:'minutes',yl:'litres'},hint:'Points (2, 70) and (5, 40). Slope = (40 − 70) ÷ (5 − 2).',steps:[`m = ${fr('40 − 70','5 − 2')} = ${fr('−30',3)}`,'= −10','The tank loses 10 litres every minute']},
 {p:'E',id:'e1',t:'💰 Sara saves <b>AED 50 each week</b>. After <b>4 weeks</b> she has <b>AED 350</b>. How much did she have at the <b>start</b>?',unit:'AED',ans:150,tol:.01,d:{k:'plot',x0:0,x1:8,y0:0,y1:600,gy:100,ly:100,lines:[[[4,350],[5,400]]],pts:[[4,350,'(4, 350)']],xl:'weeks',yl:'AED'},hint:'m = 50 and the point is (4, 350). Write y − 350 = 50(x − 4), then find y when x = 0.',steps:['y − 350 = 50(x − 4)','y − 350 = 50x − 200 → y = 50x + 150','At the start (x = 0): AED 150']},
 {p:'E',id:'e2',t:'📚 A bookstore sells <b>14 copies each week</b>. After <b>4 weeks</b> it has <b>64 copies</b> left. How many copies did it have at the <b>start</b>?',unit:'copies',ans:120,tol:.01,d:{k:'card',rows:[['m = −14 (sells each week)','l'],['point (4, 64)','l'],['start: x = 0','sm']]},hint:'The number goes DOWN, so m = −14. Use y − 64 = −14(x − 4).',steps:['y − 64 = −14(x − 4)','y − 64 = −14x + 56','y = −14x + 120: 120 copies at the start']},
 {p:'E',id:'e3',t:'🚗 Hamdan drives to Abu Dhabi. After <b>1 hour</b> he is <b>180 km</b> away; after <b>2 hours</b> he is <b>90 km</b> away. After how many hours does he <b>arrive</b>?',unit:'hours',ans:3,tol:.01,d:{k:'plot',x0:0,x1:4,y0:0,y1:300,gx:.5,gy:30,lx:1,ly:60,lines:[[[1,180],[2,90]]],pts:[[1,180,'(1, 180)'],[2,90,'(2, 90)']],xl:'hours',yl:'km away'},hint:'Slope = (90 − 180) ÷ (2 − 1) = −90. Write the equation, then find x when y = 0.',steps:['m = −90 (90 km closer each hour)','y − 180 = −90(x − 1) → y = −90x + 270','Arrive: 0 = −90x + 270 → x = 3 hours']}"""

parts44 = """  <section class="part"><h2>Part A · Read point-slope form</h2>
    <div class="rule"><div><b>m</b> slope (in front of the bracket)</div><div><b>x₁</b> with x</div><div><b>y₁</b> with y</div><div><b>+</b> means a negative number</div></div>
    <p class="mut">Warm-up. y − y₁ = m(x − x₁). Find the slope and the point.</p><div id="A"></div></section>
  <section class="part"><h2>Part B · Write the equation</h2><p class="mut">Put m in front of the bracket, x₁ next to x, and y₁ next to y. The signs in the formula are always <b>minus</b>.</p><div id="B"></div></section>
  <section class="part"><h2>Part C · Change to y = mx + b</h2><p class="mut">Open the bracket (distribute), then move the number to the right side.</p><div id="C"></div></section>
  <section class="part"><h2>Part D · Two points</h2><p class="mut">Find the slope first: <span class="fr"><span>y₂ − y₁</span><span>x₂ − x₁</span></span>. Then use one of the points.</p><div id="D"></div></section>
  <section class="part"><h2>Part E · Linear models</h2><p class="mut">Clue words <b>per, each, every</b> give the slope. “After 4 weeks, 350” gives a point. The start is when x = 0.</p><div id="E"></div></section>

"""

make(dict(
    title="4.4 Linear Models and Point-Slope Form – Omega Worksheets", out="/home/claude/ais-sat/source/worksheets/g9-algebra-4-4-point-slope-form.html",
    comment="/* Same system as 4.1: UAE flag colours, Lexend, stacked question cards with hints and worked steps.\n   Lesson: 4.4 Linear Models and Point-Slope Form (LO, standards F.LE.A.2, F.BF.A.1a, F.IF.B.4) */",
    header=header("Grade 9 Algebra 1 · Module 4", "4.4 Linear Models and Point-Slope Form", "I can write a linear equation in point-slope form from a slope and a point, or from two points, and use it to model real life.",
                  "Standards: F.LE.A.2, F.BF.A.1a, F.IF.B.4 · In simple words: one slope + one point → the whole line.",
                  "y − y₁ = m(x − x₁) <small>(m = slope, (x₁, y₁) = a point)</small>", "<b>3 steps:</b> ① find m ② find a point ③ substitute, then simplify to y = mx + b.",
                  ["point-slope form", "slope m", "point (x₁, y₁)", "rate of change", "linear model", "per · each · every"],
                  "4-4-point-slope-form.mp4", "5 min", "A grid with a green line. An orange dot marks one point (x1, y1) and the line is labelled slope m. The formula y minus y1 equals m times x minus x1 is at the top. A UAE flag flies beside the Dubai skyline.", scene44),
    n=15, parts_html=parts44, footer="Graphs are drawn on a grid. Prices are for practice only. Write every step in your notebook as well.",
    consts="", Q=Q44, key="ptslope44-uae",
    parts="{A:'Read the form',B:'Write the equation',C:'To y = mx + b',D:'Two points',E:'Linear models'}",
    short="4.4 Linear Models and Point-Slope Form", id="g9-algebra-4-4"))
print("ok")
