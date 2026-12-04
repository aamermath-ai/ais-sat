"""Small SVG helpers for coordinate grids, plus HTML fraction helper."""

def F(n, d, cls="frac"):
    """Stacked fraction in HTML."""
    return f'<span class="{cls}"><span class="num">{n}</span><span class="den">{d}</span></span>'


_cid = [0]
def grid(xmin, xmax, ymin, ymax, items=(), w=420, h=None, xstep=1, ystep=1,
         xlabel_every=None, ylabel_every=None, xname="x", yname="y", font=13,
         labels=True, gridcol="#c9d3e0", pad=34, axis_titles=None):
    if h is None:
        h = w * (ymax - ymin) / ystep / ((xmax - xmin) / xstep)
    xl = xlabel_every or xstep
    yl = ylabel_every or ystep
    padL = pad + (int(font * 2.6) if axis_titles else 0)
    padB = pad + (int(font * 1.4) if axis_titles else 0)
    iw, ih = w - padL - pad, h - pad - padB
    def X(x): return padL + (x - xmin) / (xmax - xmin) * iw
    def Y(y): return pad + (ymax - y) / (ymax - ymin) * ih
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" font-family="Inter, Arial, sans-serif">']
    o.append('<defs>' + ''.join(
        f'<marker id="ah{c[1:]}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{c}"/></marker>'
        for c in ["#333333", "#C2185B", "#1565C0", "#2E7D32", "#E65100", "#7030A0", "#d32f2f"]) + '</defs>')
    # grid lines
    def frange(a, b, s):
        v = a; out = []
        while v <= b + 1e-9:
            out.append(round(v, 6)); v += s
        return out
    for x in frange(xmin, xmax, xstep):
        o.append(f'<line x1="{X(x):.1f}" y1="{Y(ymin):.1f}" x2="{X(x):.1f}" y2="{Y(ymax):.1f}" stroke="{gridcol}" stroke-width="1"/>')
    for y in frange(ymin, ymax, ystep):
        o.append(f'<line x1="{X(xmin):.1f}" y1="{Y(y):.1f}" x2="{X(xmax):.1f}" y2="{Y(y):.1f}" stroke="{gridcol}" stroke-width="1"/>')
    # axes
    ax0 = 0 if xmin <= 0 <= xmax else xmin
    ay0 = 0 if ymin <= 0 <= ymax else ymin
    o.append(f'<line x1="{X(xmin):.1f}" y1="{Y(ay0):.1f}" x2="{X(xmax)+10:.1f}" y2="{Y(ay0):.1f}" stroke="#333" stroke-width="2" marker-end="url(#ah333333)"/>')
    o.append(f'<line x1="{X(ax0):.1f}" y1="{Y(ymin):.1f}" x2="{X(ax0):.1f}" y2="{Y(ymax)-10:.1f}" stroke="#333" stroke-width="2" marker-end="url(#ah333333)"/>')
    o.append(f'<text x="{X(xmax)+12:.1f}" y="{Y(ay0)+18:.1f}" font-size="{font+3}" font-style="italic" font-weight="700">{xname}</text>')
    o.append(f'<text x="{X(ax0)+8:.1f}" y="{Y(ymax)-6:.1f}" font-size="{font+3}" font-style="italic" font-weight="700">{yname}</text>')
    if labels:
        for x in frange(xmin, xmax, xl):
            if abs(x) < 1e-9 and xmin < 0: continue
            t = int(x) if float(x).is_integer() else x
            o.append(f'<text x="{X(x):.1f}" y="{Y(ay0)+font+6:.1f}" font-size="{font}" text-anchor="middle" fill="#333">{t}</text>')
        for y in frange(ymin, ymax, yl):
            if abs(y) < 1e-9:
                if xmin < 0: continue
            t = int(y) if float(y).is_integer() else y
            o.append(f'<text x="{X(ax0)-5:.1f}" y="{Y(y)+font/3:.1f}" font-size="{font}" text-anchor="end" fill="#333">{t}</text>')
        if xmin < 0 and ymin < 0:
            o.append(f'<text x="{X(0)-5:.1f}" y="{Y(0)+font+2:.1f}" font-size="{font}" text-anchor="end" fill="#333">0</text>')
    if axis_titles:
        xt, yt = axis_titles
        o.append(f'<text x="{(X(xmin)+X(xmax))/2:.1f}" y="{h-4:.1f}" font-size="{font+1}" text-anchor="middle" font-weight="600" fill="#002060">{xt}</text>')
        o.append(f'<text x="{font+2}" y="{(Y(ymin)+Y(ymax))/2:.1f}" font-size="{font+1}" text-anchor="middle" font-weight="600" fill="#002060" transform="rotate(-90 {font+2} {(Y(ymin)+Y(ymax))/2:.1f})">{yt}</text>')
    _cid[0] += 1; cid = f"cp{_cid[0]}"
    o.append(f'<clipPath id="{cid}"><rect x="{X(xmin)}" y="{Y(ymax)}" width="{iw}" height="{ih}"/></clipPath>')
    for it in items:
        k = it[0]
        if k == "line":   # ('line', m, b, color, width, x_from, x_to)
            _, m, b, c = it[:4]
            wdt = it[4] if len(it) > 4 else 3
            xa = it[5] if len(it) > 5 else xmin
            xb = it[6] if len(it) > 6 else xmax
            o.append(f'<line clip-path="url(#{cid})" x1="{X(xa):.1f}" y1="{Y(m*xa+b):.1f}" x2="{X(xb):.1f}" y2="{Y(m*xb+b):.1f}" stroke="{c}" stroke-width="{wdt}" stroke-linecap="round"/>')
        elif k == "vline":
            _, x0, c = it[:3]
            o.append(f'<line x1="{X(x0):.1f}" y1="{Y(ymin):.1f}" x2="{X(x0):.1f}" y2="{Y(ymax):.1f}" stroke="{c}" stroke-width="3"/>')
        elif k == "seg":  # ('seg', x1,y1,x2,y2,color,dash)
            _, x1, y1, x2, y2, c = it[:6]
            dash = 'stroke-dasharray="7 5"' if len(it) > 6 and it[6] else ''
            o.append(f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{c}" stroke-width="3" {dash} stroke-linecap="round"/>')
        elif k == "arrow":  # ('arrow', x1,y1,x2,y2,color,label,labelside)
            _, x1, y1, x2, y2, c = it[:6]
            lab = it[6] if len(it) > 6 else ""
            o.append(f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{c}" stroke-width="{max(3.5,font*0.2):.1f}" marker-end="url(#ah{c[1:]})"/>')
            if lab:
                mx, my = (X(x1) + X(x2)) / 2, (Y(y1) + Y(y2)) / 2
                if abs(x1 - x2) < 1e-9:  # vertical
                    side = it[7] if len(it) > 7 else "left"
                    dx = -8 if side == "left" else 8
                    anc = "end" if side == "left" else "start"
                    o.append(f'<text x="{mx+dx:.1f}" y="{my+5:.1f}" font-size="{font+3}" font-weight="800" fill="{c}" text-anchor="{anc}" paint-order="stroke" stroke="#fff" stroke-width="4">{lab}</text>')
                else:
                    side = it[7] if len(it) > 7 else "below"
                    dy = font + 10 if side == "below" else -9
                    o.append(f'<text x="{mx:.1f}" y="{my+dy:.1f}" font-size="{font+3}" font-weight="800" fill="{c}" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">{lab}</text>')
        elif k == "pt":  # ('pt', x, y, color, label, pos)
            _, x, y, c = it[:4]
            lab = it[4] if len(it) > 4 else ""
            pos = it[5] if len(it) > 5 else "ur"
            o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{max(6.5,font*0.42):.1f}" fill="{c}" stroke="#fff" stroke-width="2"/>')
            if lab:
                q = font * 0.7
                dx, dy, anc = {"ur": (q, -q, "start"), "ul": (-q, -q, "end"), "lr": (q, font + 8, "start"),
                               "ll": (-q, font + 8, "end"), "r": (q + 3, font * 0.35, "start"), "l": (-q - 3, font * 0.35, "end")}[pos]
                o.append(f'<text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" font-size="{font+2}" font-weight="700" fill="{c}" text-anchor="{anc}" paint-order="stroke" stroke="#fff" stroke-width="4">{lab}</text>')
        elif k == "opt":  # open point (empty circle to fill)
            _, x, y = it[:3]
            o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="7" fill="#fff" stroke="#888" stroke-width="2" stroke-dasharray="3 2"/>')
        elif k == "text":
            _, x, y, s, c = it[:5]
            fs = it[5] if len(it) > 5 else font + 2
            o.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-size="{fs}" font-weight="700" fill="{c}" paint-order="stroke" stroke="#fff" stroke-width="4">{s}</text>')
    o.append('</svg>')
    return "".join(o)


def rtri(base, height, labels=None, angle=None, colors=None, names=None, w=300, h=None, flip=False, font=15, pad=40, extra=""):
    """Right triangle: right angle at bottom-left (or bottom-right if flip). legs: 'base' (horizontal), 'height' (vertical), 'hyp'.
    angle=('base'|'top', label) marks the acute angle at the end of the base or at the top.
    labels/colors keyed by 'base','height','hyp'. names = (right_vertex, base_vertex, top_vertex)."""
    labels = labels or {}; colors = colors or {}
    if h is None:
        s = (w - 2 * pad) / base
        h = height * s + 2 * pad
    import re as _re
    hl = len(_re.sub(r'<[^>]+>|&[a-z]+;', 'x', labels.get('height', ''))) * (font + 2) * 0.6 + 18
    padL = max(pad, hl) if not flip else pad
    padR = max(pad, hl) if flip else pad
    s = min((w - padL - padR) / base, (h - 2 * pad) / height)
    tw, th = base * s, height * s
    ox = padL + (w - padL - padR - tw) / 2; oy = (h + th) / 2
    R = (ox, oy); B = (ox + tw, oy); T = (ox, oy - th)
    if flip:
        R = (ox + tw, oy); B = (ox, oy); T = (ox + tw, oy - th)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" font-family="Inter, Arial, sans-serif">']
    def side(p, q, key):
        c = colors.get(key, "#1d2433")
        o.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{5 if key in colors else 3}" stroke-linecap="round"/>')
    side(R, B, 'base'); side(R, T, 'height'); side(B, T, 'hyp')
    q = 14 if not flip else -14
    o.append(f'<path d="M{R[0]+q:.1f} {R[1]:.1f} V{R[1]-14:.1f} H{R[0]:.1f}" fill="none" stroke="#1d2433" stroke-width="2"/>')
    def lab(x, y, t, c, anc="middle"):
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{font+2}" font-weight="800" fill="{c}" text-anchor="{anc}" paint-order="stroke" stroke="#fff" stroke-width="4">{t}</text>')
    if 'base' in labels: lab((R[0] + B[0]) / 2, R[1] + font + 10, labels['base'], colors.get('base', '#1d2433'))
    if 'height' in labels:
        lab(R[0] + (-10 if not flip else 10), (R[1] + T[1]) / 2 + 5, labels['height'], colors.get('height', '#1d2433'), "end" if not flip else "start")
    if 'hyp' in labels:
        mx, my = (B[0] + T[0]) / 2, (B[1] + T[1]) / 2
        lab(mx + (12 if not flip else -12), my - 8, labels['hyp'], colors.get('hyp', '#1d2433'), "start" if not flip else "end")
    if angle:
        where, t = angle
        import math
        P, Q1, Q2 = (B, R, T) if where == 'base' else (T, R, B)
        a1 = math.atan2(Q1[1] - P[1], Q1[0] - P[0]); a2 = math.atan2(Q2[1] - P[1], Q2[0] - P[0])
        r = 34
        x1, y1 = P[0] + r * math.cos(a1), P[1] + r * math.sin(a1); x2, y2 = P[0] + r * math.cos(a2), P[1] + r * math.sin(a2)
        sweep = 1 if ((a2 - a1) % (2 * math.pi)) < math.pi else 0
        o.append(f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 {sweep} {x2:.1f} {y2:.1f}" fill="none" stroke="#E65100" stroke-width="3"/>')
        am = (a1 + a2) / 2 if abs(a1 - a2) < math.pi else (a1 + a2) / 2 + math.pi
        lab(P[0] + (r + 26) * math.cos(am), P[1] + (r + 26) * math.sin(am) + 6, t, "#E65100")
    if names:
        for (P, n, dx, dy) in [(R, names[0], -16 if not flip else 16, 18), (B, names[1], 16 if not flip else -16, 18), (T, names[2], 0, -10)]:
            if n: lab(P[0] + dx, P[1] + dy, n, "#555")
    o.append(extra + '</svg>')
    return "".join(o)
