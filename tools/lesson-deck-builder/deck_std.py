"""Standard 16-slide lesson deck (4.2 Linear Functions reference). Content comes from a cfg dict."""
from common import *
from common import qr
import segno

def qrimg(url, name, col="#002060"):
    p = f"/home/claude/out/img/qr_{name}.png"
    segno.make(url, error="m").save(p, scale=12, border=2, dark=col)
    return p

def steps_slide(D, s, steps, x=1.75, y0=2.05, gap=1.12, pill_w=2.9, res_w=3.8, size=20):
    for i, (inst, res) in enumerate(steps):
        y = y0 + i * gap
        D.text(s, x, y, pill_w, 0.75, f"**{inst}**", size=16, color="FFFFFF", fill="C00000", anchor="m", align="c", shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        D.answer(s, x + pill_w + 0.1, y, res_w, 0.75, None, math_html=res, size=size)

def desmos_card(D, s, lines, qrp, x=8.75, y=5.2, w=2.95, h=1.45):
    D.box(s, x, y, w, h, fill="E2F0D9", line="548235")
    D.math(s, '<span class="g">✔ Desmos check</span><br>' + "<br>".join(lines), x + 0.07, y + 0.04, size=14, maxw=w - 0.15)
    qr(D, s, qrp, x + w + 0.25, y - 0.2, 1.05, "Desmos", "2E7D32")

def build(c, out):
    D = Deck(c["title_full"], c["keywords"], c["lo_short"], c["std"])
    D.course_tag = c.get("course_tag", "Grade 10 · Geometry · Module 13")
    title_slide(D, c["num"], c["name"], c["objective"], c["flow"], c["bigq"])
    wellbeing(D)
    lo_slide(D, c["lo"], c["simple"], c["standards"])
    sc_slide(D, c["sc"])
    vocab_slide(D, c["vocab"])
    video_slide(D, c["video"], c["poster"], qrpath=c["qr_v"], points=c["video_points"])
    # Entry ticket
    s = D.slide("Engage", "Entry Ticket – Recall", timer=120)
    D.text(s, 1.65, 1.15, 9.8, 0.5, "Answer in your notebook. Try your best!", size=18, color="7F6000")
    for i, (q, a, pic) in enumerate(c["entry"]):
        x = 1.7 + i * 5.9
        D.circle(s, x, 1.85, i + 1, col="FFC000")
        if isinstance(q, str) and q.startswith("<"):
            D.math(s, q, x + 0.65, 1.85, size=22, maxw=5.0)
        else:
            D.text(s, x + 0.65, 1.8, 5.0, 1.2, q, size=22)
        if pic: D.graph(s, pic, x + 1.2, 3.0, h=1.45)
        D.answer(s, x + 0.65, 4.6, 5.0, 0.9, None, math_html=a, size=22)
    D.text(s, 1.65, 5.75, 11.5, 0.7, "💡 " + c["entry_tip"], size=17, color="7F6000", fill="FFF4D6", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
    # Career
    cr = c["career"]
    s = D.slide("Engage", cr["title"])
    D.text(s, 1.65, 1.15, 6.0, 1.6, cr["scenario"], size=19, fill="FFF4D6", line="FFC000", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2, anchor="m")
    D.graph(s, cr["svg"], 2.3, 2.9, h=3.05)
    for i, (h, t) in enumerate(cr["cards"]):
        D.text(s, 7.9, 1.15 + i * 1.2, 5.25, 1.05, [f"**{h}**", t], size=18, fill="DEEBF7", line="2E75B6", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15, anchor="m")
    D.text(s, 7.9, 4.85, 5.25, 1.75, ["**Think – Pair – Share**"] + cr["tps"], size=17, fill="E2F0D9", line="548235", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
    D.answer(s, 1.75, 6.05, 5.9, 0.58, None, math_html=cr["answer"], size=16)
    # Toolkit
    s = D.slide("Explore", "Your Toolkit")
    tk = c["toolkit"]
    for i, (title, body_html, pic) in enumerate(tk):
        x = 1.65 + i * 3.9
        D.text(s, x, 1.15, 3.7, 0.5, f"**{i + 1}. {title}**", size=20, color="C00000")
        D.box(s, x, 1.7, 3.7, 4.9, fill=["FFF4D6", "FCE4EF", "DEEBF7"][i], line=["FFC000", "C2185B", "2E75B6"][i], lw=2)
        _, wi, hi = D.math(s, body_html, x + 0.12, 1.85, size=20, maxw=3.45)
        if pic: D.graph(s, pic, x + 0.25, 1.95 + hi + 0.1, w=3.2)
    # I Do
    ido = c["ido"]
    s = D.slide("Explore", ido["title"], badge="ido")
    D.math(s, ido["problem"], 1.75, 1.1, size=24, bold=True, maxw=6.9)
    steps_slide(D, s, ido["steps"])
    D.graph(s, ido["svg"], 8.75, 1.1, w=4.4) if ido.get("svg_w") is None else D.graph(s, ido["svg"], 8.75 + (4.4 - ido["svg_w"]) / 2, 1.1, w=ido["svg_w"])
    desmos_card(D, s, ido["desmos"], c["qr_d"])
    # We Do
    wd = c["wedo"]
    s = D.slide("Explore", wd["title"], badge="wedo")
    D.text(s, 1.65, 1.15, 5.7, 0.5, f"**{wd['left_title']}**", size=19, color="ED7D31")
    D.math(s, wd["left_problem"], 1.75, 1.7, size=18, maxw=3.2)
    if wd.get("svg"): D.graph(s, wd["svg"], 4.95, 1.65, w=2.4)
    yy = 3.55; wa = []
    for lab, an in wd["rows"]:
        D.text(s, 1.7, yy, 1.5, 0.7, f"**{lab}**", size=15, anchor="m")
        wa.append(D.answer(s, 3.2, yy, 4.15, 0.7, None, math_html=an, size=17, click=False)); yy += 0.8
    for w_ in wa: s._anims.append([w_])
    D.text(s, 7.55, 1.15, 5.6, 0.5, "**Find the Error** 🔍", size=19, color="ED7D31")
    D.box(s, 7.55, 1.7, 5.6, 1.75, fill="FFFFFF", line="ED7D31", lw=2)
    D.math(s, wd["error"], 7.7, 1.8, size=18, maxw=5.3)
    D.answer(s, 7.55, 3.55, 5.6, 1.4, None, math_html=wd["fix"], size=17)
    D.text(s, 7.55, 5.15, 4.15, 1.5, wd["desmos"], size=14, fill="E2F0D9", line="548235", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.12)
    qr(D, s, c["qr_d"], 11.95, 5.0, 1.05, "Desmos", "2E7D32")
    # AfL
    af = c["afl"]
    s = D.slide("Express", "Assessment for Learning", timer=180)
    D.math(s, af["problem"], 1.75, 1.15, size=22, bold=True, maxw=7.0)
    if af.get("svg"): D.graph(s, af["svg"], 9.6, 1.15, h=2.5)
    for i, (q, a) in enumerate(af["qs"]):
        y = 2.15 + i * 0.92
        D.circle(s, 1.7, y + 0.06, i + 1, col="002060", d=0.48, size=16)
        D.text(s, 2.3, y, 4.6, 0.6, q, size=18, anchor="m")
        D.answer(s, 6.95, y + 0.02, 2.55 if af.get("svg") else 4.0, 0.6, None, math_html=a, size=16)
    D.text(s, 1.65, 5.9, 11.5, 0.75, "**Explain it!**  " + af['explain'].replace('___', '……'), size=17, color="002060", fill="DEEBF7", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
    # Together / Alone
    for sec, ttl, badge, key in (("Express", "You Do It Together", "together", "together"), ("Evaluate", "You Do It Alone", "youdo", "alone")):
        s = D.slide(sec, ttl, badge=badge, timer=300)
        items = []
        for paras, ans, pic in c[key]:
            items.append((paras, ("math", ans)))
        D.tiers(s, items, h=4.2, ans_h=1.0, size=18)
        w = (11.5 - 0.24) / 3
        for i, (paras, ans, pic) in enumerate(c[key]):
            if pic: D.graph(s, pic, 1.65 + i * (w + 0.12) + (w - 2.6) / 2, 3.05, h=2.2)
    # Exit
    s = D.slide("Evaluate", "Exit Ticket", timer=180)
    for i, (q, a) in enumerate(c["exit"]):
        y = 1.2 + i * 1.8
        D.circle(s, 1.7, y + 0.1, i + 1, col="548235", d=0.6, size=20)
        D.math(s, q, 2.45, y + 0.12, size=21, maxw=10.6)
        D.answer(s, 2.45, y + 0.92, 7.5, 0.68, None, math_html=a, size=18)
    diff_slide(D, c["diff"], qrpath=c["qr_ws"], links=c["links"])
    self_assess(D, c["lo"], ["Watch the video again at home", "Do the Reteach worksheet", "Try the Challenge worksheet"], qrpath=c["qr_ws"])
    D.save(out)
    close()
