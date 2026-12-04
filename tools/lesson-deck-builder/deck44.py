from common import *
from common import qr

LO = "I can write a linear equation in point-slope form from a slope and a point, or from two points, and use it to model real life."
D = Deck("4.4 Linear Models and Point-Slope Form", "point-slope form, slope (m), point (x₁, y₁), rate of change, linear model",
         "I can write and use point-slope form y − y₁ = m(x − x₁).", "F.LE.A.2")
VID = "/home/claude/out/v44/4.4 Point-Slope Form - Video Explanation.mp4"
POSTER = "/home/claude/out/v44/f000.png"
FORM = 'y − <span class="b">y<sub>1</sub></span> = <span class="m">m</span>(x − <span class="o">x<sub>1</sub></span>)'

title_slide(D, "4.4", "Linear Models and Point-Slope Form", "I can use one slope and one point to write the equation of a line.",
            [("Slope + point", '<span class="m">m = 3</span>, (<span class="o">2</span>, <span class="b">12</span>)'),
             ("Substitute", 'y − <span class="b">12</span> = <span class="m">3</span>(x − <span class="o">2</span>)'),
             ("Simplify", 'y = 3x + 6')],
            "If you know where you are now and how fast you change, can you predict the future?")
wellbeing(D)
lo_slide(D, LO, "I can fill in y − y₁ = m(x − x₁) and use it to solve a real problem.",
         ("F.LE.A.2 · F.BF.A.1a · F.IF.B.4 · F.IF.C.7a", "Construct linear functions from a description or two input-output pairs; interpret key features in context."))
sc_slide(D, [
    ("find the **slope m** and **one point** in a word problem.", '"<b>each</b> week" → m &nbsp; "after 4 weeks, 350" → (4, 350)'),
    ("**substitute** into point-slope form.", FORM),
    ("find the slope from **two points** first.", 'm = ' + F("y<sub>2</sub> − y<sub>1</sub>", "x<sub>2</sub> − x<sub>1</sub>")),
    ("change it to **y = mx + b** and answer the question.", 'y − 12 = 3(x − 2) → y = 3x + 6'),
])
vocab_slide(D, [
    ("point-slope form", "An equation made from **a slope and one point**.", FORM),
    ("slope (m)", "The **rate**: how much y changes for each 1 of x.", '−20 litres <b>per</b> minute'),
    ("point (x₁, y₁)", "One **(x, y) pair** we already know.", '(4, 64)'),
    ("slope-intercept form", "y = mx + b (b = the start value)", 'y = −14x + 120'),
    ("linear model", "A linear equation for a **real situation**.", 'rope length, savings'),
    ("clue words", "**per, each, every** → slope", '"AED 50 <b>each</b> week"'),
])
video_slide(D, VID, POSTER, qrpath="/home/claude/out/img/qr_v44.png", points=["1. What are the **3 parts** of y − y₁ = m(x − x₁)?", "2. Example: slope 3, point (2, 12).",
                             "3. Sara's savings: which words give **m**?", "4. Two points: find **m** first.", "5. When is the tank **empty**?"])
# Entry ticket
s = D.slide("Engage", "Entry Ticket – Recall", timer=120)
D.text(s, 1.65, 1.15, 9.8, 0.5, "Answer in your notebook. Try your best!", size=18, color="7F6000")
D.circle(s, 1.7, 1.85, 1, col="FFC000")
D.text(s, 2.35, 1.8, 5.2, 1.2, ["Find the **slope** of the line through", "(2, 3) and (6, 11)."], size=22)
D.circle(s, 7.6, 1.85, 2, col="FFC000")
D.text(s, 8.25, 1.8, 4.9, 1.2, ["Distribute (open the bracket):", "**−3(x − 5)**"], size=22)
D.answer(s, 2.35, 3.6, 5.0, 1.0, None, math_html='m = ' + F("11 − 3", "6 − 2") + ' = ' + F(8, 4) + ' = 2', size=22)
D.answer(s, 8.25, 3.6, 4.9, 1.0, "−3x + 15", size=24)
D.text(s, 1.65, 5.6, 11.5, 0.75, "💡 Both skills are used today: slope and distributing.", size=17, color="7F6000", fill="FFF4D6", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
# Career readiness
s = D.slide("Engage", "Career Readiness – Why are linear models important?")
D.text(s, 1.65, 1.15, 6.0, 1.75, ["🏦 A bank officer sees: Sara saves **AED 50 each week**. After **4 weeks** she has **AED 350**.", "How much did she have at the start?"],
       size=19, fill="FFF4D6", line="FFC000", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2, anchor="m")
D.graph(s, grid(0, 8, 0, 600, [("line", 50, 150, "#2E7D32", 4, 0, 8), ("pt", 4, 350, "#E65100", "(4, 350)", "ul"), ("pt", 0, 150, "#1565C0", "?", "r")],
               w=480, h=330, xstep=1, ystep=100, font=15, xname="x", yname="y", axis_titles=("Weeks", "Savings (AED)")), 1.75, 3.0, w=4.4)
cards = [("✈️ Pilot", "Fuel left after each hour of flying"), ("🏦 Bank officer", "Savings and loan payments"), ("🌡️ Scientist", "Temperature change with depth")]
for i, (h, t) in enumerate(cards):
    D.text(s, 7.9, 1.15 + i * 1.2, 5.25, 1.05, [f"**{h}**", t], size=18, fill="DEEBF7", line="2E75B6", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15, anchor="m")
D.text(s, 7.9, 4.85, 5.25, 1.75, ["**Think – Pair – Share**", "Which words tell us the **rate**?", "Which numbers make a **point**?"], size=17, fill="E2F0D9", line="548235", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
D.answer(s, 6.3, 3.3, 1.5, 2.6, ["rate: 50 each week", "point: (4, 350)", "start: AED 150"], size=14)
# Toolkit
s = D.slide("Explore", "Your Toolkit")
D.box(s, 1.65, 1.15, 11.5, 1.35, fill="FCE4EF", line="C2185B", lw=2)
D.math(s, FORM, 1.65, 1.3, size=40, align="c", w=11.5)
D.text(s, 1.65, 2.65, 3.7, 0.5, "**1. Find m**", size=20, color="C00000")
D.text(s, 1.65, 3.15, 3.7, 2.4, ["Clue words:", "**per · each · every**", "", "Or use two points:"], size=18, fill="FFF4D6", line="FFC000", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
D.math(s, 'm = ' + F("y<sub>2</sub> − y<sub>1</sub>", "x<sub>2</sub> − x<sub>1</sub>"), 1.85, 4.55, size=22)
D.text(s, 5.55, 2.65, 3.7, 0.5, "**2. Find a point**", size=20, color="C00000")
D.text(s, 5.55, 3.15, 3.7, 2.4, ["\"After **4** weeks she has **350**\"", "→ point (4, 350)", "", "x = input (time, items)", "y = output (money, length)"], size=18, fill="DEEBF7", line="2E75B6", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
D.text(s, 9.45, 2.65, 3.7, 0.5, "**3. Substitute & simplify**", size=20, color="C00000")
D.text(s, 9.45, 3.15, 3.7, 2.4, ["Put m, x₁, y₁ in the boxes.", "Open the bracket.", "Get y on its own → **y = mx + b**", "", "b = value when x = 0 (the start)"], size=18, fill="E2F0D9", line="548235", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
D.text(s, 1.65, 5.75, 11.5, 0.8, "⚠️ Watch the signs: point (3, −5) → y − (−5) = y + 5 and x − 3", size=18, color="C00000", fill="FFFFFF", line="C00000", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
# I Do 2 real-world
s = D.slide("Explore", "I Do – A linear model", badge="ido")
D.text(s, 1.65, 1.15, 11.5, 0.95, "📚 A bookstore in Dubai Mall gets a new book. It sells **14 copies each week**. After **4 weeks** it has **64 copies** left. Write an equation.", size=20, fill="FFF4D6", line="FFC000", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
qs = [("Slope (each week, copies go down):", "m = −14"), ("A point:", "(4, 64)"), ("Point-slope form:", "y − 64 = −14(x − 4)"),
      ("Slope-intercept form:", "y = −14x + 56 + 64 → y = −14x + 120"), ("How many copies at the start?", "120 copies (when x = 0)")]
for i, (q, a) in enumerate(qs):
    y = 2.3 + i * 0.86
    D.circle(s, 1.7, y + 0.06, i + 1, col="C00000", d=0.42, size=15)
    D.text(s, 2.25, y, 4.4, 0.55, q, size=17, anchor="m")
    D.answer(s, 6.6, y + 0.02, 4.1, 0.55, a, size=16)
D.graph(s, grid(0, 9, 0, 140, [("line", -14, 120, "#2E7D32", 4, 0, 8.57), ("pt", 4, 64, "#E65100", "(4, 64)", "r")], w=300, h=380, xstep=1, ystep=20, xlabel_every=2, font=13, xname="x", yname="y",
               axis_titles=("Weeks", "Copies")), 10.85, 2.2, w=2.3)
# We Do
s = D.slide("Explore", "We Do – Two points", badge="wedo")
D.text(s, 1.65, 1.15, 6.3, 1.25, "📱 Eric pays back money for a phone, the same amount each month. After **6 months** he owes **$505**. After **12 months** he owes **$385**.", size=18, fill="FFF4D6", line="FFC000", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
rows = [("Points:", "(6, 505) and (12, 385)", False), ("Slope:", 'm = ' + F("385 − 505", "12 − 6") + ' = ' + F("−120", 6) + ' = −20', True),
        ("Equation:", "y − 505 = −20(x − 6)<br>y = −20x + 625", True), ("After 16 months:", "y = −20(16) + 625 = $305", True)]
wa = []
yy = 2.55
for i, (lab, an, m) in enumerate(rows):
    hgt = 0.95 if i in (1, 2) else 0.6
    D.text(s, 1.7, yy, 1.85, hgt, f"**{lab}**", size=16, anchor="m")
    wa.append(D.answer(s, 3.55, yy, 4.4, hgt, None, math_html=an, size=18, click=False))
    yy += hgt + 0.1
for w_ in wa: s._anims.append([w_])
D.text(s, 8.2, 1.15, 4.95, 0.5, "**Find the Error** 🔍", size=19, color="ED7D31")
D.text(s, 8.2, 1.7, 4.95, 1.65, ["Omar: slope **−2**, point **(3, 5)**", "y − 5 = −2(x **+** 3)"], size=19, fill="FFFFFF", line="ED7D31", lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2, anchor="m")
D.answer(s, 8.2, 3.5, 4.95, 1.4, ["The formula has **x − x₁**, so it is (x − 3), not (x + 3).", "y − 5 = −2(x − 3)"], size=17)
D.text(s, 8.2, 5.05, 3.55, 1.55, ["**Desmos:** type (6, 505) and (12, 385), then y = −20x + 625.", "Zoom out: does the line hit both points?"], size=13, fill="E2F0D9", line="548235", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.1)
qr(D, s, "/home/claude/out/img/qr_desmos.png", 11.95, 5.0, 1.05, "Desmos", "2E7D32")
# AfL
s = D.slide("Express", "Assessment for Learning", timer=180)
D.text(s, 1.75, 1.15, 11.0, 0.7, "A line has **slope 4** and passes through **(1, 7)**.", size=26)
qs = [("Name m, x₁ and y₁.", "m = 4, x₁ = 1, y₁ = 7"), ("Write it in point-slope form.", "y − 7 = 4(x − 1)"), ("Write it in slope-intercept form.", "y = 4x + 3"), ("Where does it cross the y-axis?", "(0, 3)")]
for i, (q, a) in enumerate(qs):
    y = 2.1 + i * 0.95
    D.circle(s, 1.7, y + 0.06, i + 1, col="002060", d=0.48, size=16)
    D.text(s, 2.3, y, 5.2, 0.6, q, size=20, anchor="m")
    D.answer(s, 7.6, y + 0.02, 3.8, 0.6, a, size=18)
D.text(s, 11.55, 1.15, 1.6, 0.9, ["**Desmos check**", "Type both:"], size=13, color="2E7D32", align="c")
D.text(s, 11.5, 2.0, 1.7, 1.15, ["y − 7 = 4(x − 1)", "y = 4x + 3", "Same line?"], size=12, fill="E2F0D9", line="548235", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.05, align="c", anchor="m")
qr(D, s, "/home/claude/out/img/qr_desmos.png", 11.72, 3.35, 1.25, "Desmos", "2E7D32")
D.text(s, 1.65, 5.9, 11.5, 0.75, "**Explain it!**  \"The slope is …… and the point is ……, so I put …… in place of x₁ and …… in place of y₁.\"", size=17, color="002060", fill="DEEBF7", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
# Together
s = D.slide("Express", "You Do It Together", badge="together", timer=300)
D.tiers(s, [
    (["Write in point-slope form:", "", "slope **2**,", "point **(3, 5)**"], "y − 5 = 2(x − 3)"),
    (["Write in point-slope form, then y = mx + b:", "", "", "point **(4, 1)**"], ("math", 'y − 1 = −' + F(1, 2) + '(x − 4)<br>y = −' + F(1, 2) + 'x + 3')),
    (["Two points:", "**(2, 9)** and **(5, 18)**", "", "Find m, then write y = mx + b."], "m = 3 · y = 3x + 3"),
], h=4.2, ans_h=1.0)
D.math(s, "slope −" + F(1, 2) + ",", 5.6, 2.62, size=22)
# Alone
s = D.slide("Evaluate", "You Do It Alone", badge="youdo", timer=300)
D.tiers(s, [
    (["Write in point-slope form:", "", "slope **5**,", "point **(1, −2)**", "", "Watch the sign!"], "y + 2 = 5(x − 1)"),
    (["🏊 A pool drains **20 gallons per minute**. After **35 minutes** it has **14,300 gallons**.", "Write y = mx + b."], "y − 14300 = −20(x − 35) → y = −20x + 15000"),
    (["🚗 **UAE:** Hamdan drives to **Abu Dhabi**. After **1 h** he is **180 km** away; after **2 h**, **90 km**.", "Write y = mx + b. When does he arrive?"], "y = −90x + 270 · arrives after 3 h"),
], h=4.2, ans_h=1.0)
# Exit
s = D.slide("Evaluate", "Exit Ticket", timer=180)
qs = [("Write the point-slope form: slope −3 through (2, 4).", "y − 4 = −3(x − 2)"),
      ("Name the slope and the point:  y + 1 = 6(x − 5)", "m = 6 · point (5, −1)"),
      ("A gym costs AED 100 each month. After 3 months, Ali has paid AED 450. Write y = mx + b. What is the joining fee?", "y − 450 = 100(x − 3) → y = 100x + 150 · fee AED 150")]
for i, (q, a) in enumerate(qs):
    y = 1.2 + i * 1.8
    D.circle(s, 1.7, y + 0.1, i + 1, col="548235", d=0.6, size=20)
    D.text(s, 2.45, y, 10.6, 0.85, q, size=21, anchor="m")
    D.answer(s, 2.45, y + 0.92, 7.5, 0.68, a, size=18)
diff_slide(D, [("Group A: Reteach", ["4.4 **Reteach** worksheet", "Learn → follow the steps → try", "Teacher table"]),
               ("ELL", ["4.4 **ELL** worksheet", "Pictures + key words", "Partner support"]),
               ("Group B: Practice", ["Textbook **On Your Own** p. 120–123", "Problems 2–8, 17–20", "Submit on Teams"]),
               ("Group C: Challenge", ["4.4 **Challenge**:", "\"Lines in a Different Form\"", "Points (5t − 1, 2t + 3)"])],
          qrpath="/home/claude/out/img/qr_ws44.png", links=["**Extra practice links:**", "Omega online worksheet (4.4): scan the QR code →", "Quizizz – Point-Slope Form: quizizz.com/admin/quiz/6304fdb35de488001e2288b7",
           "Video: youtube.com/watch?v=N8iYmG6QVik"])
self_assess(D, LO, ["Watch the video again at home", "Do the Reteach worksheet", "Try the Challenge worksheet"], qrpath="/home/claude/out/img/qr_ws44.png")

D.save(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/4.4 Linear Models and Point-Slope Form.pptx")
close()
