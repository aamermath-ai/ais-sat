from ws_core import *
L, T = "4.2", "Linear Functions"
RC, CC, EC, KC = "#C00000", "#7030A0", "#2E75B6", "#548235"

def reteach(K):
    a = lambda s: s if K else ""
    P = []
    # ---------- page 1
    tamika_road = """<svg width="660" height="92" viewBox="0 0 660 92" font-family="Inter,Arial" >
<rect x="20" y="44" width="620" height="22" rx="4" fill="#5b6270"/><line x1="30" y1="55" x2="630" y2="55" stroke="#fff" stroke-width="2" stroke-dasharray="14 10"/>
<text x="20" y="36" font-size="15" font-weight="800" fill="#2E7D32">🏠 HOME</text><text x="560" y="36" font-size="15" font-weight="800" fill="#1565C0">🚗 Tamika</text>
<text x="330" y="88" font-size="14" text-anchor="middle" font-weight="700" fill="#1d2433">← 1200 miles at the start →</text>
<text x="330" y="30" font-size="14" font-weight="700" fill="#C2185B" text-anchor="middle">← 60 miles closer every hour</text></svg>"""
    inner = f"""
<h2>① Learn it</h2>
<div class="row">
 <div class="box learn col" style="flex:1.25">
  <div class="center big">f(x) = <span class="m">m</span>x + <span class="b">b</span></div>
  <div class="row" style="margin-top:5px">
   <div class="col"><span class="m">m = slope</span><br>how steep the line is<br>slope = {F('rise','run')} = {F('up / down','right')}</div>
   <div class="col"><span class="b">b = y-intercept</span><br>where the line crosses the y-axis<br>the <b>start</b> point (0, <span class="b">b</span>)</div>
  </div>
  <div class="small" style="margin-top:6px">✔ <b>Linear</b>: x has power 1 (f(x) = 2x + 1, f(x) = 5) &nbsp; ✘ <b>Not linear</b>: x<sup>2</sup> or x at the bottom ({F(3,'x')})</div>
 </div>
 <div class="box blue col" style="flex:.75;text-align:center">
  <b>Graph in 3 steps</b><br>
  {grid(-1, 4, -1, 6, [("pt",0,1,"#1565C0","① (0, b)","r"),("arrow",0,1,0,3,"#C2185B","② up","left"),("arrow",0,3,1,3,"#E65100","right","above"),("line",2,1,"#2E7D32",3,-0.5,2.5),("pt",1,3,"#C2185B")], w=240, h=250, font=12)}
  <div class="small">③ join the dots with a ruler</div>
 </div>
</div>
<h2>② Worked example – fill in the gaps</h2>
<div class="box">Tamika is driving home from her holiday. She starts <b>1200 miles</b> from home and drives at <b>60 miles per hour</b>.
{tamika_road}</div>
<div class="box"><span class="step">1</span><b>Write the linear model.</b><br>
 d(x) = {bl(a("1200"),"s")} − {bl(a("60"),"s")} x, &nbsp; where x is measured in {bl(a("hours"))} and d(x) is measured in {bl(a("miles"))}.</div>
<div class="box"><span class="step">2</span><b>Understand the model.</b><br>
 The slope is {bl(a("−60"),"s")}. It is negative because Tamika gets {bl(a("closer"))} to home every hour (60 is taken away).<br>
 The y-intercept is ({bl(a("0"),"s")}, {bl(a("1200"),"s")}). It means {bl(a("she starts 1200 miles from home"),"l")}.</div>
<div class="box"><span class="step">3</span><b>Find the domain and range.</b> <span class="small">(Hint: she is home when d(x) = 0)</span><br>
 1200 − 60x = 0 &nbsp;→&nbsp; 60x = {bl(a("1200"),"s")} &nbsp;→&nbsp; x = {bl(a("20"),"s")} hours<br>
 For the general function, the domain and range are <b>all real numbers</b>.<br>
 For Tamika's trip: &nbsp; <b>Domain:</b> 0 ≤ x ≤ {bl(a("20"),"s")} &nbsp;&nbsp; <b>Range:</b> {bl(a("0"),"s")} ≤ d(x) ≤ {bl(a("1200"),"s")}</div>
<div class="box tip small"><b>Remember:</b> In real life, only some x-values make sense. Time cannot be negative, and Tamika stops when she is home. So we draw only the part of the line from <b>x = 0</b> to <b>x = 20</b>.</div>
"""
    P.append(inner)
    # ---------- page 2
    gitems_a = [("pt",0,1200,"#1565C0","(0, 1200)","r"),("arrow",0,1200,0,600,"#C2185B","−600","left"),("arrow",0,600,10,600,"#E65100","10","below"),("pt",10,600,"#C2185B","(10, 600)","ur"),("line",-60,1200,"#2E7D32",3,0,20)] if K else []
    gitems_b = [("pt",0,1200,"#1565C0","(0, 1200)","r"),("pt",10,600,"#C2185B","(10, 600)","ur"),("line",-60,1200,"#2E7D32",3,0,20)] if K else []
    gA = grid(0, 20, 0, 1400, gitems_a, w=320, h=240, xstep=2, ystep=200, font=11, xname="x", yname="d", axis_titles=("Time (hours)", "Distance (miles)"))
    gB = grid(0, 20, 0, 1400, gitems_b, w=320, h=240, xstep=2, ystep=200, font=11, xname="x", yname="d", axis_titles=("Time (hours)", "Distance (miles)"))
    tbl = "".join(f"<td>{a(v)}</td>" for v in ["100", "200", "300", "500"])
    g2items = [("line",25,100,"#2E7D32",3,0,16),("pt",0,100,"#1565C0"),("pt",4,200,"#C2185B"),("pt",8,300,"#C2185B"),("pt",16,500,"#C2185B")] if K else []
    g2 = grid(0, 18, 0, 600, g2items, w=310, h=225, xstep=2, ystep=100, font=11, xname="x", yname="A", axis_titles=("Time (seconds)", "Solution (mL)"))
    inner = f"""
<h2>③ Graph Tamika's trip: d(x) = 1200 − 60x, &nbsp;0 ≤ x ≤ 20</h2>
<div class="small">You only need <b>two points</b> to draw a line. Here are two ways to find them.</div>
<div class="row">
 <div class="box learn col"><b>Way A: y-intercept + slope</b><br>
  Start at ({bl(a("0"),"s")}, {bl(a("1200"),"s")}).<br>
  Slope −60 = {F("−600","10")}: move <b>down</b> {bl(a("600"),"s")} and <b>right</b> {bl(a("10"),"s")}.<br>
  New point: ({bl(a("10"),"s")}, {bl(a("600"),"s")}). Join and continue to the x-axis.
  <div class="center">{gA}</div></div>
 <div class="box blue col"><b>Way B: y-intercept + another point</b><br>
  Choose x = 10: &nbsp;d(10) = 1200 − 60({bl(a("10"),"s")}) = {bl(a("600"),"s")}<br>
  Points: (0, 1200) and ({bl(a("10"),"s")}, {bl(a("600"),"s")}).<br>
  Plot both points and join them with a ruler.
  <div class="center">{gB}</div></div>
</div>
<h2>④ Your turn</h2>
{q(1, f'''🧪 A scientist has a flask with <b>100 mL</b> of a chemical. She adds water at <b>25 mL every second</b>. She needs <b>500 mL</b> in total. A(x) is the amount after x seconds.
<div class="row" style="margin-top:4px"><div class="col">
Start amount: b = {bl(a("100"),"s")} &nbsp; Rate: m = {bl(a("25"),"s")}<br>
A(x) = {bl(a("100"),"s")} + {bl(a("25"),"s")}x<br>
Full when A(x) = 500: &nbsp;100 + 25x = 500 → x = {bl(a("16"),"s")}<br>
Domain: {bl(a("0"),"s")} ≤ x ≤ {bl(a("16"),"s")} &nbsp; Range: {bl(a("100"),"s")} ≤ A(x) ≤ {bl(a("500"),"s")}</div></div>''')}
{q(2, f'''Graph A(x) = 100 + 25x for 0 ≤ x ≤ 16. Complete the table, plot the points, and join them.
<div class="row" style="align-items:center"><div class="col" style="flex:.8">
<table class="t"><tr><th>x (s)</th><td>0</td><td>4</td><td>8</td><td>16</td></tr><tr><th>A(x) (mL)</th>{tbl}</tr></table>
<div class="small">Example: A(4) = 100 + 25(4) = 100 + 100 = {a("200") or "___"}</div>
<div class="box tip small" style="margin-top:6px">✔ Check: is your line <b>straight</b>? Does it start at <b>(0, 100)</b> and stop at <b>(16, 500)</b>?</div></div>
<div class="col center">{g2}</div></div>''')}
"""
    P.append(inner)
    return P


def challenge(K):
    a = lambda s: s if K else ""
    P = []
    g = grid(-2, 2, -6, 14, [("line",10,3,"#1565C0",3),("line",100,3,"#2E7D32",3),("line",1000,3,"#C2185B",3),("line",-10,3,"#E65100",2.5),
                             ("text",0.55,12.6,"f: 10x + 3","#1565C0",11),("text",0.12,-5.2,"g: 100x + 3","#2E7D32",11),("text",-0.05,13.5,"h","#C2185B",11),("text",-1.9,12,"−10x + 3","#E65100",11)],
             w=300, h=330, xstep=0.5, ystep=2, xlabel_every=1, ylabel_every=4, font=11)
    def L_(n): return lines(n) if not K else ""
    inner = f"""
<h2>A Linear Non-Function</h2>
<div class="row"><div class="col" style="flex:1.3">
<div class="box learn">As the number in front of x gets <b>bigger and bigger</b>, the line gets <b>steeper and steeper</b>. What happens to the slope when the line becomes <b>vertical</b> (straight up)?</div>
{q(1, f'''Compare the slopes of f(x) = 10x + 3, g(x) = 100x + 3 and h(x) = 1000x + 3.
<table class="t"><tr><th>function</th><td>f</td><td>g</td><td>h</td></tr><tr><th>slope m</th><td>{a("10")}</td><td>{a("100")}</td><td>{a("1000")}</td></tr></table>''')}
{q(2, f'''As the lines get closer to <b>vertical</b>, what happens to the slopes? How would you describe the slope of a vertical line?
{L_(2)}<div class="key">{a("The slopes get bigger and bigger (they grow without stopping). A vertical line would need an \"infinitely large\" slope – there is no real number big enough.")}</div>''')}
</div><div class="col center" style="flex:.7">{g}<div class="small">The steeper lines almost stand straight up.</div></div></div>
{q(3, f'''Compare the slopes of f(x) = −10x + 3, g(x) = −100x + 3 and h(x) = −1000x + 3.
<table class="t"><tr><th>function</th><td>f</td><td>g</td><td>h</td></tr><tr><th>slope m</th><td>{a("−10")}</td><td>{a("−100")}</td><td>{a("−1000")}</td></tr></table>''')}
{q(4, f'''As these lines get closer to vertical, what happens to the slopes now? What does this say about the slope of a vertical line?
{L_(2)}<div class="key">{a("The slopes get more and more negative without stopping. Coming from this side, a vertical line would need an \"infinitely negative\" slope.")}</div>''')}
{q(5, f'''Use your answers to Questions 2 and 4. Why does it make sense to say the slope of a vertical line is <b>undefined</b>?
{L_(3)}<div class="key">{a("From one side the slope grows towards +∞ and from the other side towards −∞. A vertical line cannot have both, and no real number fits, so we say its slope is undefined.")}</div>''')}
"""
    P.append(inner)
    g2items = [("vline",2,"#C2185B"),("pt",2,1,"#1565C0","(2, 1)","r"),("pt",2,5,"#1565C0","(2, 5)","r")]
    g2 = grid(-1, 5, -1, 7, g2items, w=260, h=290, font=11)
    inner = f"""
<h2>Go further</h2>
<div class="row"><div class="col">
{q(6, f'''The vertical line x = 2 passes through (2, 1) and (2, 5). Use the slope formula.<br><br>
m = {F("y<sub>2</sub> − y<sub>1</sub>","x<sub>2</sub> − x<sub>1</sub>")} = {F(a("5 − 1") or "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", a("2 − 2") or "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;")} = {F(a("4") or "&nbsp;&nbsp;&nbsp;", a("0") or "&nbsp;&nbsp;&nbsp;")}<br><br>
What goes wrong? {'<span class="key">We cannot divide by 0, so the slope is undefined.</span>' if K else bl("", "l")}''')}
{q(7, f'''Is the line x = 2 a <b>function</b>? Use the vertical line test or a mapping (input → output).
{L_(3)}<div class="key">{a("No. The input x = 2 goes to many outputs (y = 1, y = 5, …). A function gives each input only one output, so x = 2 is a linear relation but NOT a function – a \"linear non-function\".")}</div>''')}
</div><div class="col center" style="flex:.6">{g2}</div></div>
{q(8, f'''<b>Create your own:</b> write the equation of a different vertical line and two points on it. Show that its slope is undefined.
{L_(3)}<div class="key">{a("Example: x = −3 through (−3, 0) and (−3, 4): m = (4 − 0) ÷ (−3 − (−3)) = 4 ÷ 0 → undefined. (Any line x = c works.)")}</div>''')}
<div class="box tip"><b>Big idea:</b> horizontal line y = c → slope <b>0</b> (a function). &nbsp; Vertical line x = c → slope <b>undefined</b> (not a function).</div>
"""
    P.append(inner)
    return P


def ell(K):
    a = lambda s: s if K else ""
    P = []
    kw = f"""<div class="kw">
<div><div class="ic">📏</div><b>straight line</b><br>linear</div>
<div><div class="ic">📶</div><b>slope (m)</b><br>{F("↑ up","→ right")}</div>
<div><div class="ic">📍</div><b>y-intercept (b)</b><br>start on the y-axis</div>
<div><div class="ic">⬆️⬇️</div><b>+ up ↗</b><br><b>− down ↘</b></div>
<div><div class="ic">🔁</div><b>each / every</b><br>= rate = m</div></div>"""
    def mini(items, lab):
        return f'<div class="center" style="border:2px solid #cfd5e1;border-radius:8px;padding:3px"><b>{lab}</b><br>' + grid(-3, 3, -3, 3, items, w=125, h=125, labels=False, pad=12, font=9) + f'<br>✔ &nbsp; ✘</div>'
    curve = [("seg", x/4, (x/4)**2 - 2.5, (x+1)/4, ((x+1)/4)**2 - 2.5, "#1565C0") for x in range(-9, 9)]
    hyp = [("seg", x/4, 1.2/(x/4), (x+1)/4, 1.2/((x+1)/4), "#1565C0") for x in range(2, 12)] + [("seg", -x/4, -1.2/(x/4), -(x+1)/4, -1.2/((x+1)/4), "#1565C0") for x in range(2, 12)]
    minis = "".join([mini([("line", 1, 0.5, "#1565C0", 3)], "A"), mini(curve, "B"), mini([("line", -0.5, 1, "#1565C0", 3)], "C"), mini(hyp, "D")])
    def mb(eq, m, b):
        return f'<div class="box" style="flex:1;text-align:center"><div class="big">{eq}</div><div style="margin-top:6px">m = {fb(a(m))} &nbsp; b = {fb(a(b))}</div></div>'
    inner = f"""
<h2>Key words</h2>{kw}
{q(1, f'Straight line? Circle <b>✔</b> or <b>✘</b>. <span class="key">{a("A ✔ · B ✘ · C ✔ · D ✘")}</span><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:4px">{minis}</div>')}
{q(2, '<b>Find m and b.</b><div class="row" style="margin-top:4px">' + mb('f(x) = <span class="m">3</span>x + <span class="b">2</span>', "3", "2") + mb('f(x) = −2x + 5', "−2", "5") + mb('f(x) = ' + F(1, 2) + 'x − 1', "½" if False else (F(1,2) if K else ""), "−1") + '</div>')}
<div class="box tip center">f(x) = <span class="m">m</span>x + <span class="b">b</span> &nbsp; → &nbsp; <span class="m">m</span> = number <b>with x</b> &nbsp; · &nbsp; <span class="b">b</span> = number <b>alone</b></div>
{q(3, f'''<b>Draw the line.</b> f(x) = 2x + 1
<div class="row" style="align-items:center"><div class="col">
<span class="nw"><span class="step">1</span> 📍 Start: (0, {fb(a("1"))})</span><br><br>
<span class="nw"><span class="step">2</span> ↑ {fb("2")} &nbsp; → {fb("1")}</span><br><br><span class="nw">● new point ({fb(a("1"))}, {fb(a("3"))})</span><br><br>
<span class="step">3</span> 📏 Join the dots.</div>
<div class="col center">{grid(-3, 4, -2, 6, [("line",2,1,"#2E7D32",3),("pt",0,1,"#1565C0"),("pt",1,3,"#C2185B")] if K else [], w=230, h=240, font=11)}</div></div>''')}
"""
    P.append(inner)
    tank = """<svg width="250" height="120" viewBox="0 0 250 120" font-family="Inter,Arial"><rect x="20" y="20" width="80" height="90" rx="8" fill="#fff" stroke="#2E75B6" stroke-width="3"/>
<rect x="23" y="70" width="74" height="37" rx="5" fill="#9DC3E6"/><text x="60" y="94" font-size="16" font-weight="800" text-anchor="middle" fill="#002060">10 L</text>
<text x="115" y="50" font-size="26">⏱️</text><text x="150" y="50" font-size="18" font-weight="800" fill="#C2185B">+2 L</text><text x="150" y="72" font-size="13" fill="#555">each minute</text>
<text x="20" y="14" font-size="12" fill="#555">start</text></svg>"""
    gm = lambda it: grid(-2, 3, -2, 4, it, w=170, h=170, font=10, pad=20)
    tvals = "".join(f"<td>{a(v)}</td>" for v in ["12", "14", "16"])
    inner = f"""
{q(4, f'''<b>Draw the line.</b> f(x) = −x + 3 &nbsp; <span class="small">(−x means m = −1)</span>
<div class="row" style="align-items:center"><div class="col">
<span class="nw"><span class="step">1</span> 📍 Start: (0, {fb(a("3"))})</span><br><br>
<span class="nw"><span class="step">2</span> ↓ {fb("1")} &nbsp; → {fb("1")}</span><br><br><span class="nw">● new point ({fb(a("1"))}, {fb(a("2"))})</span><br><br>
<span class="step">3</span> 📏 Join the dots. ↘</div>
<div class="col center">{grid(-2, 5, -2, 6, [("line",-1,3,"#2E7D32",3),("pt",0,3,"#1565C0"),("pt",1,2,"#C2185B")] if K else [], w=230, h=240, font=11)}</div></div>''')}
{q(5, f'''<b>Fill the table.</b>
<div class="row" style="align-items:center"><div>{tank}</div><div class="col">
<table class="t"><tr><th>⏱️ minutes (x)</th><td>0</td><td>1</td><td>2</td><td>3</td></tr><tr><th>🪣 litres</th><td>10</td>{tvals}</tr></table>
f(x) = {fb(a("2"))} x + {fb(a("10"))}</div></div>''')}
{q(6, f'''<b>Match.</b> Write the letter. <span class="key">{a("y = x + 1 → B · y = −x + 2 → C · y = 2x → A")}</span>
<div class="row" style="margin-top:4px">
<div class="center col"><b>A</b>{gm([("line",2,0,"#1565C0",3)])}</div>
<div class="center col"><b>B</b>{gm([("line",1,1,"#1565C0",3)])}</div>
<div class="center col"><b>C</b>{gm([("line",-1,2,"#1565C0",3)])}</div>
<div class="col" style="padding-top:30px;line-height:2.4">y = x + 1 → {fb(a("B"))}<br>y = −x + 2 → {fb(a("C"))}<br>y = 2x → {fb(a("A"))}</div></div>''')}
<div class="box tip"><b>I can…</b> &nbsp; ☐ find m and b &nbsp;&nbsp; ☐ start at b &nbsp;&nbsp; ☐ use ↑ → to draw a line</div>
"""
    P.append(inner)
    return P


def build_all(outdir):
    for name, fn, kind, col in [("Reteach Worksheet", reteach, "Reteach", RC), ("Challenge Worksheet", challenge, "Challenge", CC), ("ELL Worksheet", ell, "ELL Worksheet", EC)]:
        pg = fn(False)
        pdf([page(p, L, T, kind, col, i + 1, len(pg)) for i, p in enumerate(pg)], f"{outdir}/{L} {name}.pdf")
    # answer key: all three filled
    allp = []
    for fn, kind, col in [(reteach, "Reteach", RC), (challenge, "Challenge", CC), (ell, "ELL Worksheet", EC)]:
        allp += [(p, kind + " – KEY", col) for p in fn(True)]
    pdf([page(p, L, T, k, c, i + 1, len(allp), who=False) for i, (p, k, c) in enumerate(allp)], f"{outdir}/{L} Answer Key.pdf")

if __name__ == "__main__":
    os.makedirs("/home/claude/out/ws", exist_ok=True)
    build_all("/home/claude/out/ws")
