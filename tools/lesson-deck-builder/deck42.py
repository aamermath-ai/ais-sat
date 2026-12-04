from common import *
from common import qr

LO = "I can identify a linear function, find its slope and y-intercept, and graph it."
D = Deck("4.2 Linear Functions", "linear function, slope (m), y-intercept (b), slope-intercept form, domain, range",
         LO, "F.IF.C.7a")
VID = "/home/claude/out/v42/4.2 Linear Functions - Video Explanation.mp4"
POSTER = "/home/claude/out/v42/f000.png"

# 1 Title
title_slide(D, "4.2", "Linear Functions", "I can find m and b in f(x) = mx + b and use them to draw a straight line.",
            [("Equation", 'f(x) = <span class="m">2</span>x + <span class="b">1</span>'),
             ("Read m and b", '<span class="m">m = 2</span>, <span class="b">b = 1</span>'),
             ("Draw the line", 'start (0, <span class="b">1</span>), up <span class="m">2</span>, right 1')],
            "How can just two numbers, m and b, draw a whole straight line?")
# 2 Well being
wellbeing(D)
# 3 LO
lo_slide(D, LO, "I can read the two numbers in f(x) = mx + b and draw the straight line.",
         ("F.IF.C.7a · F.IF.B.5 · F.IF.A.2", "Graph linear functions and show intercepts; relate the domain to the graph and the real situation."))
# 4 Success criteria
sc_slide(D, [
    ("tell if a function is **linear** (x has power 1).", 'f(x) = 4x − 1 ✔ &nbsp; f(x) = x<sup>2</sup> ✘'),
    ("find the **slope m** and the **y-intercept b** from f(x) = mx + b.", 'f(x) = <span class="m">−3</span>x + <span class="b">5</span>'),
    ("**graph** a line: plot b, then use " + "rise over run.", 'slope ' + F(2, 3) + ': up 2, right 3'),
    ("give a sensible **domain and range** for a real-life model.", '0 ≤ x ≤ 20'),
])
# 5 Vocabulary
vocab_slide(D, [
    ("linear function", "A rule that makes a **straight line**.", 'f(x) = 2x + 1'),
    ("slope (m)", "How **steep** the line is: rise ÷ run.", 'm = ' + F("rise", "run") + ' = ' + F(2, 1)),
    ("y-intercept (b)", "Where the line **crosses the y-axis**. The start.", '(0, <span class="b">1</span>)'),
    ("slope-intercept form", "f(x) = mx + b", 'f(x) = <span class="m">−x</span> + <span class="b">4</span>'),
    ("domain / range", "The x-values allowed / the y-values we get.", '0 ≤ x ≤ 20'),
    ("discrete / continuous", "**Dots only** (count things) / **solid line** (time, distance).", 'tickets: dots · time: line'),
])
# 6 Video
video_slide(D, VID, POSTER, qrpath="/home/claude/out/img/qr_v42.png", points=["1. What makes a function **linear**?", "2. What do **m** and **b** mean?", "3. How do we **graph** f(x) = 2x + 1?",
                             "4. What does a **negative** slope look like?", "5. Tamika's trip: **domain** and **range**."])
# 7 Engage: Entry ticket
s = D.slide("Engage", "Entry Ticket – Recall", timer=120)
D.text(s, 1.65, 1.15, 9.8, 0.5, "Answer in your notebook. Try your best!", size=18, color="7F6000")
D.circle(s, 1.7, 1.85, 1, col="FFC000")
D.text(s, 2.35, 1.8, 5.2, 1.2, ["Find the **slope** of the line through", "(0, 1) and (2, 5)."], size=22)
D.math(s, 'slope = ' + F("change in y", "change in x"), 2.4, 3.0, size=20, color="#595959")
D.circle(s, 7.6, 1.85, 2, col="FFC000")
D.text(s, 8.25, 1.8, 4.9, 1.2, ["If f(x) = 3x − 2,", "find **f(4)**."], size=22)
D.answer(s, 2.35, 4.3, 5.0, 1.0, None, math_html='slope = ' + F("5 − 1", "2 − 0") + ' = ' + F(4, 2) + ' = 2', size=22)
D.answer(s, 8.25, 4.3, 4.9, 1.0, "f(4) = 3(4) − 2 = 12 − 2 = 10", size=22)
D.text(s, 1.65, 5.6, 11.5, 0.75, "💡 Try your best! Mistakes help our brain grow.", size=17, color="7F6000", fill="FFF4D6", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
# 8 Engage: Career readiness
s = D.slide("Engage", "Career Readiness – Why are linear functions important?")
D.text(s, 1.65, 1.15, 6.0, 1.6, ["🚕 A Dubai taxi: **AED 12** to start + **AED 2 per km**.", "Fare: f(x) = 2x + 12"], size=21, fill="FFF4D6", line="FFC000", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2, anchor="m")
D.graph(s, grid(0, 10, 0, 35, [("line", 2, 12, "#2E7D32", 4, 0, 10), ("pt", 0, 12, "#1565C0", "start 12", "r"), ("pt", 5, 22, "#C2185B", "5 km → AED 22", "lr")],
               w=520, h=360, xstep=1, ystep=5, font=15, xlabel_every=2, xname="km", yname="AED", axis_titles=("Distance (km)", "Fare (AED)")), 1.75, 2.9, w=4.4)
cards = [("✈️ Pilot", "Fuel used = rate × time"), ("🏗️ Civil engineer", "Road slope for safe driving"), ("💼 Business planner", "Cost = start fee + price per item")]
for i, (h, t) in enumerate(cards):
    D.text(s, 7.9, 1.15 + i * 1.2, 5.25, 1.05, [f"**{h}**", t], size=18, fill="DEEBF7", line="2E75B6", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15, anchor="m")
D.text(s, 7.9, 4.85, 5.25, 1.75, ["**Think – Pair – Share**", "Which number is the **start** (b)?", "Which number is the **rate** (m)?"], size=17, fill="E2F0D9", line="548235", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
a = D.answer(s, 1.75, 6.05, 5.9, 0.58, "b = 12 (start fee) · m = 2 (AED per km)", size=16)
# 9 Explore: toolkit
s = D.slide("Explore", "Your Toolkit")
D.text(s, 1.65, 1.15, 3.6, 0.5, "**1. Is it linear?**", size=20, color="C00000")
D.box(s, 1.65, 1.7, 3.6, 3.3, fill="FFF4D6", line="FFC000", lw=2)
for i, (h, ok) in enumerate([('y = 2x + 1', True), ('y = 5', True), ('y = x<sup>2</sup> + 3', False), ('y = ' + F(3, "x"), False)]):
    D.math(s, h + (' <span class="g">✔</span>' if ok else ' <span style="color:#d32f2f;font-weight:700">✘</span>'), 1.85, 1.85 + i * 0.75, size=22)
D.text(s, 1.65, 5.1, 3.6, 1.5, ["✔ x has power 1", "✘ no x², no x at the bottom"], size=16, color="595959")
D.text(s, 5.45, 1.15, 3.6, 0.5, "**2. Read m and b**", size=20, color="C00000")
D.box(s, 5.45, 1.7, 3.6, 3.3, fill="FCE4EF", line="C2185B", lw=2)
D.math(s, 'f(x) = <span class="m">m</span>x + <span class="b">b</span>', 5.45, 1.95, size=32, align="c", w=3.6)
D.text(s, 5.6, 2.9, 3.3, 2.0, ["^^m^^ = slope = rise ÷ run", "  + goes uphill ↗", "  − goes downhill ↘", "~~b~~ = y-intercept (0, b)"], size=18)
D.text(s, 9.25, 1.15, 3.9, 0.5, "**3. Graph in 3 steps**", size=20, color="C00000")
D.graph(s, grid(-1, 4, -1, 6, [("pt", 0, 1, "#1565C0", "① (0, b)", "l"), ("arrow", 0, 1, 0, 3, "#C2185B", "② rise", "left"), ("arrow", 0, 3, 1, 3, "#E65100", "run", "above"),
                                ("line", 2, 1, "#2E7D32", 4, -0.5, 2.5), ("pt", 1, 3, "#C2185B")], w=380, h=420, font=15), 9.45, 1.7, h=3.9)
D.text(s, 9.25, 5.65, 3.9, 0.9, "③ Join the dots with a ruler.", size=17, color="385723", fill="E2F0D9", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
# 10 Explore: I Do 1
s = D.slide("Explore", "I Do – Graph a linear function", badge="ido")
D.math(s, 'Graph &nbsp; f(x) = <span class="m">−' + F(3, 4) + '</span>x + <span class="b">2</span>', 1.75, 1.1, size=28, bold=True)
steps = [("Read m and b", 'm = −' + F(3, 4) + ', &nbsp;b = 2'),
         ("Plot b on the y-axis", 'point (0, 2)'),
         ("Use the slope", 'down 3, right 4 → (4, −1)'),
         ("Join the dots", 'the line goes downhill ↘')]
for i, (inst, res) in enumerate(steps):
    y = 2.05 + i * 1.12
    D.text(s, 1.75, y, 2.9, 0.75, f"**{inst}**", size=17, color="FFFFFF", fill="C00000", anchor="m", align="c", shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    D.answer(s, 4.75, y, 3.8, 0.75, None, math_html=res, size=20)
D.graph(s, grid(-3, 6, -3, 5, [("pt", 0, 2, "#1565C0", "(0, 2)", "ur"), ("arrow", 0, 2, 0, -1, "#C2185B", "down 3", "left"), ("arrow", 0, -1, 4, -1, "#E65100", "right 4", "below"),
                               ("line", -0.75, 2, "#2E7D32", 4), ("pt", 4, -1, "#C2185B", "(4, −1)", "ur")], w=440, h=400, font=15), 8.75, 1.1, w=4.4)
D.box(s, 8.75, 5.2, 2.95, 1.45, fill="E2F0D9", line="548235")
D.math(s, '<span class="g">✔ Desmos check</span><br>Type: y = −3/4x + 2<br>Does it pass (0, 2)<br>and (4, −1)?', 8.82, 5.24, size=14, maxw=2.8)
qr(D, s, "/home/claude/out/img/qr_desmos.png", 11.95, 5.0, 1.05, "Desmos", "2E7D32")
# 12 Explore: We Do
s = D.slide("Explore", "We Do – Together", badge="wedo")
D.text(s, 1.65, 1.15, 5.6, 0.5, "**Which functions are linear?** Circle them.", size=19, color="ED7D31")
items = ['f(x) = x<sup>2</sup> + 1', 'g(x) = 4x − 7', 'h(x) = 5', 'k(x) = ' + F(2, "x") + ' + 1']
ans = ['✘ x<sup>2</sup>', '✔ m = 4, b = −7', '✔ m = 0, b = 5', '✘ x at bottom']
wa = []
for i, (it, an) in enumerate(zip(items, ans)):
    y = 1.75 + i * 1.05
    D.box(s, 1.75, y, 2.9, 0.88, fill="FFF4D6", line="FFC000")
    D.math(s, it, 1.85, y + 0.12, size=22, maxw=2.7)
    wa.append(D.answer(s, 4.75, y + 0.1, 2.45, 0.7, None, math_html=an, size=18, click=False))
s._anims.append(wa)
D.text(s, 7.5, 1.15, 5.65, 0.5, "**Find the Error** 🔍", size=19, color="ED7D31")
D.box(s, 7.5, 1.75, 5.65, 2.0, fill="FFFFFF", line="ED7D31", lw=2)
D.text(s, 7.65, 1.8, 5.4, 0.5, "Ali says:", size=17, color="595959")
D.math(s, '"In f(x) = ' + F(1, 2) + 'x + 5, the slope is 5 <br>and the y-intercept is ' + F(1, 2) + '."', 7.65, 2.25, size=20)
D.answer(s, 7.5, 3.9, 5.65, 1.35, None, math_html='Ali swapped them! slope m = ' + F(1, 2) + '<br>y-intercept b = 5 → point (0, 5)', size=19)
D.text(s, 7.5, 5.15, 4.15, 1.5, ["**Desmos:** type all four functions.", "Which ones make a **straight line**?"], size=15, fill="E2F0D9", line="548235", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.12)
qr(D, s, "/home/claude/out/img/qr_desmos.png", 11.95, 5.0, 1.05, "Desmos", "2E7D32")
# 13 Express: AfL
s = D.slide("Express", "Assessment for Learning", timer=180)
D.math(s, 'f(x) = −2x + 3', 1.75, 1.15, size=32, bold=True)
qs = [("What is the slope m?", "m = −2"), ("What is the y-intercept? Write it as a point.", "(0, 3)"), ("Does the line go uphill or downhill?", "Downhill ↘ (m is negative)"), ("Find f(1).", "f(1) = −2(1) + 3 = 1")]
for i, (q, a) in enumerate(qs):
    y = 2.05 + i * 0.95
    D.circle(s, 1.7, y + 0.06, i + 1, col="002060", d=0.48, size=16)
    D.text(s, 2.3, y, 5.2, 0.6, q, size=19, anchor="m")
    D.answer(s, 7.6, y + 0.02, 3.6, 0.6, a, size=17)
D.text(s, 1.65, 5.9, 11.5, 0.75, "**Explain it!**  \"The slope is …… because ……. The line crosses the y-axis at …….\"", size=17, color="002060", fill="DEEBF7", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
# 14 Express: You Do It Together
s = D.slide("Express", "You Do It Together", badge="together", timer=300)
D.tiers(s, [
    (["Find **m** and **b**:", "", "f(x) = 4x − 1", "", "Write the y-intercept as a point."], "m = 4, b = −1 → (0, −1)"),
    (["Graph:"], ("math", "(0, 2) → up 1, right 3 → (3, 3)")),
    (["A phone shop has **50** cases. It sells **5** each day.", "Write f(x). Find the domain."], "f(x) = 50 − 5x · 0 ≤ x ≤ 10"),
], h=4.35)
D.math(s, "f(x) = " + F(1, 3) + "x + 2", 5.65, 2.4, size=26)
D.graph(s, grid(-1, 5, -1, 5, [], w=260, h=240, font=12, labels=True), 5.55, 3.25, w=2.7)
# 15 Evaluate: You Do It Alone
s = D.slide("Evaluate", "You Do It Alone", badge="youdo", timer=300)
D.tiers(s, [
    (["Find **m** and **b**:", "", "f(x) = −x + 6", "", "Uphill or downhill?"], "m = −1, b = 6, downhill"),
    (["Is it linear? Why?", "", "f(x) = 3x² + 2", "", "g(x) = 7 − 2x"], "f: No (x²) · g: Yes (m = −2, b = 7)"),
    (["✈️ **UAE:** A plane landing at **DXB** is at **12,000 m**. It comes down **600 m each minute**.", "Write H(t). When does it land?", "Give the domain."], "H(t) = 12000 − 600t · 20 min · 0 ≤ t ≤ 20"),
], h=4.35)
# 17 Exit ticket
s = D.slide("Evaluate", "Exit Ticket", timer=180)
qs = [("Is f(x) = 7 − 2x linear? Give m and b.", "Yes · m = −2 · b = 7"),
      ("Write the y-intercept of f(x) = 5x + 3 as a point.", "(0, 3)"),
      ("f(x) = x − 2. Start at b and use the slope to find one more point.", "(0, −2) → up 1, right 1 → (1, −1)")]
for i, (q, a) in enumerate(qs):
    y = 1.25 + i * 1.75
    D.circle(s, 1.7, y + 0.1, i + 1, col="548235", d=0.6, size=20)
    D.text(s, 2.45, y, 10.6, 0.8, q, size=22, anchor="m")
    D.answer(s, 2.45, y + 0.85, 6.5, 0.7, a, size=19)
# 18 Differentiated
diff_slide(D, [("Group A: Reteach", ["4.2 **Reteach** worksheet", "Learn → follow the steps → try", "Teacher table"]),
               ("ELL", ["4.2 **ELL** worksheet", "Pictures + key words", "Partner support"]),
               ("Group B: Practice", ["Textbook **On Your Own** p. 107", "Questions 7–12, 14–25", "Submit on Teams"]),
               ("Group C: Challenge", ["4.2 **Challenge**:", "\"A Linear Non-Function\"", "Why is a vertical slope undefined?"])],
          qrpath="/home/claude/out/img/qr_ws42.png", links=["**Extra practice links:**", "Omega online worksheet (4.2): scan the QR code →", "Quizizz – Linear Functions: quizizz.com/admin/presentation/6409f371175bf0001d716bc0",
           "MAP & SAT practice: quizizz.com/admin/quiz/63935c7e7055a2001e1eb346", "Video: youtube.com/watch?v=3nhb8YD2oy4"])
# 19 Self assessment
self_assess(D, LO, ["Watch the video again at home", "Do the Reteach worksheet", "Try the Challenge worksheet"], qrpath="/home/claude/out/img/qr_ws42.png")

D.save(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/4.2 Linear Functions.pptx")
close()
