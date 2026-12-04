from ws_core import *
L, T = "4.4", "Linear Models and Point-Slope Form"
RC, CC, EC = "#C00000", "#7030A0", "#2E75B6"
FORM = 'y − <span class="b">y<sub>1</sub></span> = <span class="m">m</span>(x − <span class="o">x<sub>1</sub></span>)'

def reteach(K):
    a = lambda s: s if K else ""
    P = []
    rope = """<svg width="640" height="80" viewBox="0 0 640 80" font-family="Inter,Arial">
<path d="M20,40 C120,30 220,50 320,40 S520,30 620,40" stroke="#A0522D" stroke-width="9" fill="none" stroke-linecap="round"/>""" + "".join(
        f'<circle cx="{x}" cy="{40 + (3 if i % 2 else -3)}" r="11" fill="#6B3A1E"/>' for i, x in enumerate([130, 230, 330, 430, 530])) + """
<text x="320" y="75" font-size="14" font-weight="700" text-anchor="middle">5 knots → 200 inches long</text>
<text x="320" y="16" font-size="14" font-weight="700" fill="#C2185B" text-anchor="middle">each new knot → 3 inches shorter</text></svg>"""
    inner = f"""
<h2>① Learn it</h2>
<div class="row">
<div class="box learn col" style="flex:1.3"><div class="center big">{FORM}</div>
<div class="row" style="margin-top:6px"><div class="col"><span class="m">m</span> = slope = the <b>rate</b><br><span class="small">clue words: per · each · every</span></div>
<div class="col">(<span class="o">x<sub>1</sub></span>, <span class="b">y<sub>1</sub></span>) = <b>one point</b> you know<br><span class="small">"after 5 knots, 200 inches" → (5, 200)</span></div></div></div>
<div class="box blue col" style="flex:.7"><b>3 steps</b><br><span class="step">1</span>Find m<br><span class="step">2</span>Find a point<br><span class="step">3</span>Substitute, then simplify</div>
</div>
<h2>② Worked example – fill in the gaps</h2>
<div class="box">A rope has <b>5 knots</b> and is <b>200 inches</b> long. Every time a knot is added, the rope gets <b>3 inches shorter</b>. {rope}</div>
<div class="box"><span class="step">1</span><b>Find the slope and a point.</b><br>
The rope gets 3 inches shorter for each knot, so the slope is m = {bl(a("−3"),"s")}.<br>
A point on the line is (5, {bl(a("200"),"s")}). &nbsp;<span class="small">(x = number of knots, y = length in inches)</span></div>
<div class="box"><span class="step">2</span><b>Write the equation.</b><br>
Point-slope form: y − y<sub>1</sub> = m(x − x<sub>1</sub>), where m is the {bl(a("slope"))} and ({bl(a("x₁"),"s")}, {bl(a("y₁"),"s")}) is a point on the line.<br>
Our equation: &nbsp; y − {bl(a("200"),"s")} = {bl(a("−3"),"s")}(x − {bl(a("5"),"s")})</div>
<div class="box"><span class="step">3</span><b>Use it.</b> How long is the rope with <b>no knots</b>?<br>
No knots means x = {bl(a("0"),"s")}.<br>
y − 200 = −3({bl(a("0"),"s")} − 5)<br>
y − 200 = {bl(a("15"),"s")}<br>
y = {bl(a("215"),"s")} &nbsp;&nbsp; The rope is {bl(a("215"),"s")} inches long.</div>
<h2>③ Your turn</h2>
{q(1, f'''💰 Gerald puts <b>$50 every week</b> into his savings account. At <b>week 16</b>, the balance is <b>$1650</b>. Write an equation for the balance y after x weeks.<br>
m = {bl(a("50"),"s")} &nbsp; point ({bl(a("16"),"s")}, {bl(a("1650"),"s")})<br>
y − {bl(a("1650"),"s")} = {bl(a("50"),"s")}(x − {bl(a("16"),"s")}) &nbsp;→&nbsp; y − 1650 = 50x − {bl(a("800"),"s")} &nbsp;→&nbsp; y = {bl(a("50x + 850"))}''')}
"""
    P.append(inner)
    road = """<svg width="640" height="86" viewBox="0 0 640 86" font-family="Inter,Arial"><rect x="20" y="40" width="600" height="20" rx="4" fill="#5b6270"/>
<line x1="30" y1="50" x2="610" y2="50" stroke="#fff" stroke-width="2" stroke-dasharray="14 10"/>
<text x="22" y="30" font-size="15" font-weight="800" fill="#2E7D32">🏙️ Cleveland</text>
<text x="330" y="30" font-size="13" font-weight="700" fill="#E65100">🚗 3 h: 212 miles away</text><text x="150" y="80" font-size="13" font-weight="700" fill="#7030A0">🚗 5 h: 82 miles away</text></svg>"""
    gi = [("pt", 7, 1, "#E65100", "(7, 1)", "r"), ("pt", -4, 8, "#7030A0", "(−4, 8)", "r")]
    if K: gi = [("line", -7/11, 60/11, "#2E7D32", 3)] + gi
    gp = grid(-6, 9, -2, 10, gi, w=300, h=250, font=11, xlabel_every=2, ylabel_every=2)
    inner = f"""
<h2>④ Two points → equation</h2>
<div class="small">When you know <b>two points</b>, find the slope first. Then use point-slope form.</div>
<div class="box">A car is driving towards Cleveland. After <b>3 hours</b> it is <b>212 miles</b> away. After <b>5 hours</b> it is <b>82 miles</b> away. {road}</div>
<div class="box"><span class="step">1</span><b>Find the slope.</b> Points: (3, 212) and (5, 82)<br>
<div style="margin:6px 0 2px 30px">m = {F("y<sub>2</sub> − y<sub>1</sub>","x<sub>2</sub> − x<sub>1</sub>")} = {F("82 − " + (a("212") or "____"), (a("5") or "____") + " − 3")} = {F(a("−130") or "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", a("2") or "&nbsp;&nbsp;&nbsp;&nbsp;")} = {bl(a("−65"),"s")}</div></div>
<div class="box"><span class="step">2</span><b>Write the equation.</b> Use the point (5, 82):<br>
y − {bl(a("82"),"s")} = {bl(a("−65"),"s")}(x − 5)</div>
<div class="box"><span class="step">3</span><b>Use it.</b> After how many hours will the car reach Cleveland?<br>
The car reaches Cleveland when y = {bl(a("0"),"s")}.<br>
0 − {bl(a("82"),"s")} = {bl(a("−65"),"s")}(x − {bl(a("5"),"s")})<br>
−82 = −65x + 325 &nbsp;→&nbsp; {bl(a("−407"),"s")} = −65x &nbsp;→&nbsp; x = {F(a("−407") or "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", a("−65") or "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;")} ≈ {bl(a("6.26"),"s")}<br>
The car reaches Cleveland after about {bl(a("6.3"),"s")} hours.</div>
{q(2, f'''A particle moves in a straight line. It starts at <b>(7, 1)</b> and stops at <b>(−4, 8)</b>. Find the equation of its path.
<div class="row" style="align-items:center"><div class="col">
m = {F("8 − 1", "−4 − 7")} = {F(a("7") or "&nbsp;&nbsp;&nbsp;&nbsp;", a("−11") or "&nbsp;&nbsp;&nbsp;&nbsp;")} = {a("−" + F(7, 11)) or bl("", "s")}<br><br>
y − 1 = {a("−" + F(7, 11)) or bl("", "s")}(x − {bl(a("7"),"s")})<br><br>
y = {a("−" + F(7, 11) + "x + " + F(60, 11)) or bl("", "l")}
<div class="small" style="margin-top:6px">Check: put x = −4. Do you get y = 8?</div></div>
<div class="col center">{gp}</div></div>''')}
"""
    P.append(inner)
    return P


def challenge(K):
    a = lambda s: s if K else ""
    P = []
    pts = [(-1, (-6, 1)), (0, (-1, 3)), (1, (4, 5)), (1.5, (6.5, 6))]
    gi = []
    if K:
        gi = [("line", 0.4, 3.4, "#2E7D32", 3)] + [("pt", p[0], p[1], "#C2185B", f"t = {t}", "ul") for t, p in pts]
    g = grid(-8, 8, -8, 8, gi, w=330, h=330, font=11, xlabel_every=2, ylabel_every=2)
    rows = "".join(f"<tr><td>{t}</td><td>{a(str(5*t-1).replace('.0','').replace('-','−'))}</td><td>{a(str(2*t+3).replace('.0','').replace('-','−'))}</td><td>{a('(' + str(p[0]).replace('-','−') + ', ' + str(p[1]) + ')')}</td></tr>" for t, p in pts)
    def L_(n): return lines(n) if not K else ""
    inner = f"""
<h2>Lines in a Different Form</h2>
<div class="box learn">Every point in this set has the form <b class="big" style="font-size:14pt">(5t − 1, 2t + 3)</b>, where t is any real number.<br>
Example: t = 2 gives (5·2 − 1, 2·2 + 3) = (9, 7).</div>
{q(1, f'''Complete the table for four values of t. Plot the points on the grid. What do you notice?
<div class="row" style="align-items:flex-start"><div class="col">
<table class="t"><tr><th>t</th><th>x = 5t − 1</th><th>y = 2t + 3</th><th>point</th></tr>{rows}</table>
<div style="margin-top:6px">I notice: {L_(3)}</div><div class="key">{a("The points all lie on one straight line.")}</div></div>
<div class="col center" style="flex:.85">{g}</div></div>''')}
{q(2, f'''Explain why these points will <b>always</b> fall on a straight line. <span class="small">Hint: what happens to x and to y when t goes up by 1?</span>
{L_(3)}<div class="key">{a("When t goes up by 1, x always goes up by 5 and y always goes up by 2. So the rise/run between any two points is always 2 ÷ 5 – a constant rate of change, which means a straight line.")}</div>''')}
"""
    P.append(inner)
    inner = f"""
{q(3, f'''Find the slope-intercept form of the line made by these points. How is the slope related to (5t − 1, <b>2</b>t + 3)?
<div class="box" style="margin-top:4px">Slope: m = {F("change in y","change in x")} = {F(a("2") or "&nbsp;&nbsp;&nbsp;&nbsp;", a("5") or "&nbsp;&nbsp;&nbsp;&nbsp;")}<br><br>
Use the point (−1, 3): &nbsp; y − 3 = {a(F(2,5)) or bl("","s")}(x − ({bl(a("−1"),"s")}))<br><br>
y = {a(F(2,5) + "x + " + F(17,5)) or bl("","l")}</div>
How is the slope related to the point form? {L_(2)}<div class="key">{a("The slope is (number in front of t in y) ÷ (number in front of t in x) = " + F(2,5) + ".")}</div>''')}
{q(4, f'''<b>Test your rule.</b> Points have the form (3t + 2, −t + 1). Predict the slope, then find the equation in slope-intercept form.
{L_(4)}<div class="key">{a("Predict m = " + F("−1","3") + " = −" + F(1,3) + ". t = 0 gives (2, 1). y − 1 = −" + F(1,3) + "(x − 2) → y = −" + F(1,3) + "x + " + F(5,3) + ".")}</div>''')}
{q(5, f'''<b>Create your own.</b> Write a point form (__t + __, __t + __) whose line has slope 4 and passes through (0, 1).
{L_(3)}<div class="key">{a("Example: (t, 4t + 1). When t = 0 the point is (0, 1); x grows by 1 and y by 4 each time, so m = 4. (Any (kt, 4kt + 1) with k ≠ 0 works.)")}</div>''')}
<div class="box tip"><b>Big idea:</b> In (at + b, ct + d), the slope of the line is {F("c","a")} &nbsp;(when a ≠ 0). This is called a <b>parametric</b> form – you will meet it again in Precalculus.</div>
"""
    P.append(inner)
    return P


def ell(K):
    a = lambda s: s if K else ""
    P = []
    kw = f"""<div class="kw">
<div><div class="ic">📶</div><b>slope (m)</b><br>rate</div>
<div><div class="ic">📍</div><b>point</b><br>(x, y)</div>
<div><div class="ic">🔁</div><b>each / every / per</b><br>→ m</div>
<div><div class="ic">▶️</div><b>start</b><br>x = 0</div>
<div><div class="ic">✏️</div><b>substitute</b><br>put in the number</div></div>"""
    def rd(eq, m, x1, y1):
        return f'<div class="box" style="flex:1;text-align:center"><div style="font-size:15pt;font-weight:800">{eq}</div><div style="margin-top:6px" class="nw">m = {fb(a(m))}</div><div style="margin-top:6px" class="nw">point ({fb(a(x1))}, {fb(a(y1))})</div></div>'
    inner = f"""
<h2>Key words</h2>{kw}
<div class="box learn center"><span class="big">{FORM}</span><br>
<span class="m">m</span> = slope &nbsp;·&nbsp; (<span class="o">x<sub>1</sub></span>, <span class="b">y<sub>1</sub></span>) = point</div>
{q(1, '<b>Read the slope and the point.</b><div class="row" style="margin-top:4px">' + rd('y − 4 = 2(x − 3)', "2", "3", "4") + rd('y − 1 = 5(x − 6)', "5", "6", "1") + rd('y + 2 = −3(x − 1)', "−3", "1", "−2") + '</div><div class="small">⚠️ y <b>+</b> 2 = y − (<b>−2</b>)</div>')}
{q(2, f'<b>Fill the boxes.</b> m = 3, point (1, 5)<div class="big center nw" style="margin:6px 0">y − {fb(a("5"))} = {fb(a("3"))}(x − {fb(a("1"))})</div>')}
{q(3, f'<b>Fill the boxes.</b> m = −2, point (4, 7)<div class="big center nw" style="margin:6px 0">y − {fb(a("7"))} = {fb(a("−2"))}(x − {fb(a("4"))})</div>')}
"""
    P.append(inner)
    bank = """<svg width="230" height="120" viewBox="0 0 230 120" font-family="Inter,Arial"><text x="5" y="70" font-size="54">🐷</text>
<text x="80" y="40" font-size="18" font-weight="800" fill="#C2185B">+ AED 10</text><text x="80" y="60" font-size="13" fill="#555">📅 each week</text>
<text x="80" y="95" font-size="15" font-weight="800" fill="#1565C0">week 2 → AED 50</text></svg>"""
    gi = [("pt", 1, 2, "#E65100", "(1, 2)", "r"), ("pt", 3, 6, "#7030A0", "(3, 6)", "r"), ("arrow", 1, 2, 1, 6, "#C2185B", "↑ ?", "left"), ("arrow", 1, 6, 3, 6, "#E65100", "→ ?", "above")]
    if K: gi = [("line", 2, 0, "#2E7D32", 3)] + gi
    g = grid(-1, 5, -1, 8, gi, w=230, h=260, font=11)
    def mt(e, l): return f'<tr><td style="text-align:left">{e}</td><td>→ {fb(a(l))}</td></tr>'
    inner = f"""
{q(4, f'''<b>Picture problem.</b>
<div class="row" style="align-items:center"><div>{bank}</div><div class="col">
m = {fb(a("10"))} &nbsp; point ({fb(a("2"))}, {fb(a("50"))})<br><br>
<span class="nw">y − {fb(a("50"))} = {fb(a("10"))}(x − {fb(a("2"))})</span><br><br>
<span class="nw">y = {fb(a("10"))}x + {fb(a("30"))}</span> &nbsp; <span class="small">▶️ start: AED {a("30") or "___"}</span></div></div>''')}
{q(5, f'''<b>Two points.</b> Count ↑ and →.
<div class="row" style="align-items:center"><div class="col">
↑ {fb(a("4"))} &nbsp; → {fb(a("2"))}<br><br>
m = {F(a("4") or "&nbsp;&nbsp;&nbsp;", a("2") or "&nbsp;&nbsp;&nbsp;")} = {fb(a("2"))}<br><br>
<span class="nw">y − {fb(a("2"))} = {fb(a("2"))}(x − {fb(a("1"))})</span></div>
<div class="col center">{g}</div></div>''')}
{q(6, f'''<b>Match.</b>
<table class="t" style="margin-top:4px"><tr><th>equation</th><th>letter</th></tr>
{mt("y − 3 = 4(x − 1)", "B")}{mt("y − 1 = 3(x − 4)", "A")}{mt("y + 1 = 4(x − 3)", "C")}</table>
<div class="small">A: m = 3, point (4, 1) &nbsp;&nbsp; B: m = 4, point (1, 3) &nbsp;&nbsp; C: m = 4, point (3, −1)</div>''')}
<div class="box tip"><b>I can…</b> &nbsp; ☐ find m &nbsp;&nbsp; ☐ find the point &nbsp;&nbsp; ☐ fill y − y<sub>1</sub> = m(x − x<sub>1</sub>)</div>
"""
    P.append(inner)
    return P


def build_all(outdir):
    for name, fn, kind, col in [("Reteach Worksheet", reteach, "Reteach", RC), ("Challenge Worksheet", challenge, "Challenge", CC), ("ELL Worksheet", ell, "ELL Worksheet", EC)]:
        pg = fn(False)
        pdf([page(p, L, T, kind, col, i + 1, len(pg)) for i, p in enumerate(pg)], f"{outdir}/{L} {name}.pdf")
    allp = []
    for fn, kind, col in [(reteach, "Reteach", RC), (challenge, "Challenge", CC), (ell, "ELL Worksheet", EC)]:
        allp += [(p, kind + " – KEY", col) for p in fn(True)]
    pdf([page(p, L, T, k, c, i + 1, len(allp), who=False) for i, (p, k, c) in enumerate(allp)], f"{outdir}/{L} Answer Key.pdf")

if __name__ == "__main__":
    build_all("/home/claude/out/ws")
