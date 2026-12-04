from deck_core import *
from pptx.util import Inches, Pt


def title_slide(D, num, name, objective, flow, bigq):
    s = D.prs.slides.add_slide(D.blank); s._anims = []; s._timers = []
    D.box(s, 0, 0, 13.333, 0.35, fill="7030A0", shape=MSO_SHAPE.RECTANGLE)
    D.box(s, 0, 7.15, 13.333, 0.35, fill="7030A0", shape=MSO_SHAPE.RECTANGLE)
    D.text(s, 0.6, 0.6, 4.0, 0.5, f"**{getattr(D, 'course_tag', 'Grade 9 · Algebra 1 · Unit 4')}**", size=16, color="FFFFFF", fill="002060", align="c", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    D.text(s, 0.6, 1.25, 12.1, 1.1, f"**{num}  {name}**", size=50, color="C00000")
    D.text(s, 0.6, 2.35, 12.1, 0.7, objective, size=24, color="002060")
    # flow boxes
    cols = ["FFF4D6", "DEEBF7", "E2F0D9"]; lines = ["FFC000", "2E75B6", "548235"]
    bw, by = 3.55, 3.35
    for i, (head, body) in enumerate(flow):
        x = 0.6 + i * (bw + 0.6)
        D.text(s, x, by, bw, 0.5, f"**{head}**", size=18, color="FFFFFF", fill=lines[i], align="c", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        D.box(s, x, by + 0.55, bw, 1.5, fill=cols[i], line=lines[i], lw=2)
        D.math(s, body, x, by + 0.75, size=24, align="c", w=bw, maxw=bw - 0.2)
        if i < 2:
            a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + bw + 0.1), Inches(by + 1.0), Inches(0.4), Inches(0.5))
            a.fill.solid(); a.fill.fore_color.rgb = rgb("7F7F7F"); a.line.fill.background()
    D.text(s, 0.6, 5.65, 12.1, 0.9, f"**Big question:** {bigq}", size=22, color="7030A0", fill="F2E6FA", line="7030A0", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
    D.text(s, 9.0, 6.62, 3.7, 0.45, "Mr Aamer · American International School Dubai", size=12, color="595959", align="r")
    return s


def wellbeing(D):
    s = D.slide("Well being", "Before We Start")
    D.text(s, 1.65, 1.15, 5.6, 0.5, "**How are you feeling today?**", size=22, color="385723")
    feel = [("Ready!", "C5E0B4", "385723", MSO_SHAPE.SMILEY_FACE), ("OK", "FFE699", "7F6000", MSO_SHAPE.SMILEY_FACE), ("Need help", "F8CBAD", "843C0C", MSO_SHAPE.SMILEY_FACE)]
    for i, (t, f, c, shp) in enumerate(feel):
        x = 1.75 + i * 1.85
        sm = s.shapes.add_shape(shp, Inches(x + 0.25), Inches(1.8), Inches(1.2), Inches(1.2))
        sm.fill.solid(); sm.fill.fore_color.rgb = rgb(f); sm.line.color.rgb = rgb(c); sm.line.width = Pt(2)
        if i == 2:
            sm.adjustments[0] = 0.0
        if i == 1:
            sm.adjustments[0] = 0.0465
        D.text(s, x, 3.05, 1.7, 0.45, f"**{t}**", size=18, color=c, align="c")
    D.text(s, 1.75, 3.7, 5.4, 1.6, ["Show me with your **thumb**:", "👍 Ready   👌 OK   👎 Need help", "It is OK to need help. That is why we learn together!"],
           size=18, fill="E2F0D9", line="70AD47", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2, spacing=4)
    D.text(s, 7.5, 1.15, 5.6, 0.5, "**Notebook routine**", size=22, color="385723")
    steps = ["Open your notebook to a new page", "Draw your Cornell Notes lines", "Write the date and title: **" + D.lesson + "**", "Pencil, ruler and eraser ready"]
    for i, t in enumerate(steps):
        y = 1.8 + i * 0.95
        D.circle(s, 7.55, y + 0.08, i + 1, col="548235", d=0.6, size=20)
        D.text(s, 8.3, y, 4.8, 0.78, t, size=19, fill="F2F8EE", line="A9D18E", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
    return s


def lo_slide(D, lo, simple, standards):
    D._lo = (lo, simple, standards); return None


def _old_lo_slide(D, lo, simple, standards):
    s = D.slide("Learning Objectives", "Learning Objective")
    D.text(s, 1.65, 1.2, 11.5, 0.5, "**Today I will learn…**", size=22, color="2E75B6")
    D.text(s, 1.65, 1.75, 11.5, 1.45, f"**LO:** {lo}", size=26, color="002060", fill="DEEBF7", line="2E75B6", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.25)
    D.text(s, 1.65, 3.45, 11.5, 0.5, "**In simple words:**", size=22, color="2E75B6")
    D.text(s, 1.65, 4.0, 11.5, 1.1, simple, size=26, color="1F1F1F", fill="FFF4D6", line="FFC000", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.25)
    D.text(s, 1.65, 5.35, 11.5, 1.2, ["**Standards:** " + standards[0], standards[1]], size=16, color="385723", fill="E2F0D9", line="548235", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.25)
    return s


def sc_slide(D, crit):
    lo, simple, standards = D._lo
    s = D.slide("Learning Objectives", "Learning Objective & Success Criteria")
    D.text(s, 1.65, 1.12, 11.5, 0.95, [f"**LO:** {lo}", f"__In simple words:__ {simple}"], size=18, color="002060", fill="DEEBF7", line="2E75B6", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
    D.text(s, 1.65, 2.12, 11.5, 0.4, f"**Standards:** {standards[0]}  ·  **I will know I am successful when…**", size=14, color="385723")
    cols = ["C00000", "ED7D31", "2E75B6", "548235"]
    h = 0.98
    for i, (t, ex) in enumerate(crit):
        y = 2.58 + i * h
        D.circle(s, 1.7, y + h / 2 - 0.3, i + 1, col=cols[i], d=0.6, size=20)
        D.text(s, 2.45, y + 0.04, 7.0, h - 0.12, f"I can {t}", size=19, anchor="m", fill="FFFFFF", line=cols[i], lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.18)
        D.box(s, 9.55, y + 0.04, 3.6, h - 0.12, fill="F2F2F2", line=cols[i], lw=1)
        D.math(s, ex, 9.6, y + 0.12, size=17, align="c", w=3.5, maxw=3.4)
    return s


def _old_sc_slide(D, crit):
    s = D.slide("Learning Objectives", "Success Criteria – I will know I am successful when…")
    cols = ["C00000", "ED7D31", "2E75B6", "548235"]
    n = len(crit); h = 4.9 / n
    for i, (t, ex) in enumerate(crit):
        y = 1.2 + i * h
        D.circle(s, 1.7, y + h / 2 - 0.35, i + 1, col=cols[i], d=0.7, size=24)
        D.text(s, 2.55, y + 0.05, 6.9, h - 0.15, f"I can {t}", size=22, anchor="m", fill="FFFFFF", line=cols[i], lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
        D.box(s, 9.55, y + 0.05, 3.6, h - 0.15, fill="F2F2F2", line=cols[i], lw=1)
        D.math(s, ex, 9.6, y + 0.15, size=19, align="c", w=3.5, maxw=3.4)
    D.text(s, 1.65, 6.22, 11.5, 0.45, "Tick ✔ each one in your notebook when you can do it.", size=15, color="595959", align="c")
    return s


def vocab_slide(D, rows):
    s = D.slide("Vocabulary", "Connect to Vocabulary")
    widths = [2.7, 4.6, 4.2]; x0 = 1.65
    heads = ["Word", "Simple meaning", "Example"]
    hx = x0
    for w, t in zip(widths, heads):
        D.text(s, hx, 1.15, w - 0.06, 0.5, f"**{t}**", size=18, color="FFFFFF", fill="2E75B6", align="c", anchor="m")
        hx += w
    n = len(rows); rh = min(0.88, 5.1 / n)
    for i, (word, mean, ex) in enumerate(rows):
        y = 1.72 + i * rh
        fill = "DEEBF7" if i % 2 == 0 else "FFFFFF"
        D.text(s, x0, y, widths[0] - 0.06, rh - 0.06, f"**{word}**", size=18, color="002060", fill=fill, anchor="m", margin=0.12)
        D.text(s, x0 + widths[0], y, widths[1] - 0.06, rh - 0.06, mean, size=17, fill=fill, anchor="m", margin=0.12)
        D.box(s, x0 + widths[0] + widths[1], y, widths[2] - 0.06, rh - 0.06, fill=fill, shape=MSO_SHAPE.RECTANGLE)
        _, wi, hi = render(ex, 18)
        D.math(s, ex, x0 + widths[0] + widths[1] + 0.1, y + max(0, (rh - 0.06 - min(hi, rh - 0.12)) / 2), size=18, maxw=widths[2] - 0.3)
    return s


def qr(D, s, path, x, y, size, caption, col="002060"):
    D.box(s, x - 0.08, y - 0.08, size + 0.16, size + 0.55, fill="FFFFFF", line=col, lw=2)
    D.pic(s, path, x, y, w=size, h=size)
    D.text(s, x - 0.08, y + size - 0.02, size + 0.16, 0.5, f"**{caption}**", size=11, color=col, align="c", anchor="m", margin=0.02)


def video_slide(D, video, poster, points, qrpath=None):
    s = D.slide("Explore", "Watch & Learn – Step-by-step Video", badge="watch")
    s.shapes.add_movie(video, Inches(1.75), Inches(1.15), Inches(8.0), Inches(4.5), poster_frame_image=poster, mime_type="video/mp4")
    D.text(s, 9.95, 1.15, 3.2, 0.5, "**While you watch:**", size=19, color="C00000")
    D.text(s, 9.95, 1.7, 3.2, 2.45 if qrpath else 3.95, points, size=14 if qrpath else 16, fill="FFF4D6", line="FFC000", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.12, spacing=3)
    if qrpath: qr(D, s, qrpath, 10.83, 4.33, 1.45, "Scan: watch at home", "C00000")
    D.text(s, 1.75, 5.8, 11.4, 0.85, ["Click the video to play. Pause after each step and copy it into your notes.",
                                       "Watch again at home: scan the QR code, or use the file shared on Teams."], size=15, color="595959")
    return s


def diff_slide(D, rows, links, qrpath=None):
    s = D.slide("Express", "Differentiated Tasks – Choose your group")
    cols = [("F4B183", "843C0C"), ("FFE699", "7F6000"), ("BDD7EE", "002060"), ("C5E0B4", "385723")]
    w = (11.5 - 0.36) / 4
    for i, (head, body) in enumerate(rows):
        x = 1.65 + i * (w + 0.12)
        D.text(s, x, 1.2, w, 0.7, f"**{head}**", size=18, color=cols[i][1], fill=cols[i][0], align="c", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        D.text(s, x, 2.0, w, 2.9, body, size=16, fill="FFFFFF", line=cols[i][0], lw=2.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15, spacing=6)
    if qrpath: qr(D, s, qrpath, 11.65, 4.98, 1.25, "Omega worksheet")
    D.text(s, 1.65, 5.05, 9.75 if qrpath else 11.5, 1.6, links, size=13, color="002060", fill="F2F2F2", line="BFBFBF", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2, spacing=3)
    return s


def self_assess(D, lo, nexts, qrpath=None):
    s = D.slide("Self Assessment", "Self Assessment – Where are you with your understanding?")
    D.text(s, 1.65, 1.15, 11.5, 0.75, f"**LO:** {lo}", size=18, color="FFFFFF", fill="7030A0", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.2)
    levels = [("4", "I can teach it to a friend", "C5E0B4", "385723", 0.0465),
              ("3", "I can do it on my own", "DEEBF7", "002060", 0.0465),
              ("2", "I can do it with some help", "FFE699", "7F6000", 0.0),
              ("1", "I need more help", "F8CBAD", "843C0C", -0.04653)]
    for i, (n, t, f, c, adj) in enumerate(levels):
        x = 1.75 + i * 2.88
        sm = s.shapes.add_shape(MSO_SHAPE.SMILEY_FACE, Inches(x + 0.75), Inches(2.1), Inches(1.15), Inches(1.15))
        sm.fill.solid(); sm.fill.fore_color.rgb = rgb(f); sm.line.color.rgb = rgb(c); sm.line.width = Pt(2)
        sm.adjustments[0] = adj
        D.text(s, x, 3.3, 2.65, 1.0, [f"**{n}**", t], size=17, color=c, align="c", fill=f, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    D.text(s, 1.65, 4.55, 11.5, 0.45, "**My next step (tick one):**", size=18, color="7030A0")
    for i, t in enumerate(nexts):
        bw = 3.15 if qrpath else 3.7; st = 3.27 if qrpath else 3.85
        D.text(s, 1.75 + i * st, 5.05, bw, 1.4, "☐  " + t, size=16, fill="F2E6FA", line="7030A0", anchor="m", shape=MSO_SHAPE.ROUNDED_RECTANGLE, margin=0.15)
    if qrpath: qr(D, s, qrpath, 11.78, 4.6, 1.2, "Practise online", "7030A0")
    return s
