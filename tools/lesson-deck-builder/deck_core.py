"""AIS 4E lesson deck builder (python-pptx)."""
import os, re, hashlib, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree
import sys
sys.path.insert(0, os.path.dirname(__file__))
from mathsvg import F, grid

CHECK = os.environ.get("CHECK") == "1"
IMGDIR = "/home/claude/out/img"
os.makedirs(IMGDIR, exist_ok=True)

def rgb(h): return RGBColor.from_string(h.lstrip("#"))

SEC = {  # name: (sidebar colour, header colour, header text colour)
    "TOPIC": ("7030A0", "7030A0", "FFFFFF"),
    "Well being": ("70AD47", "A9D18E", "1F2D16"),
    "Learning Objectives": ("2E75B6", "2E75B6", "FFFFFF"),
    "Vocabulary": ("9DC3E6", "BDD7EE", "002060"),
    "Engage": ("FFC000", "FFC000", "1F1F1F"),
    "Explore": ("FF0000", "FF0000", "FFFFFF"),
    "Express": ("002060", "002060", "FFFFFF"),
    "Evaluate": ("548235", "548235", "FFFFFF"),
    "Self Assessment": ("7030A0", "7030A0", "FFFFFF"),
}
ORDER = list(SEC.keys())

# ---------- rendering of maths / graphs to PNG ----------
_pw = None
def _page():
    global _pw
    if _pw is None:
        from playwright.sync_api import sync_playwright
        p = sync_playwright().start()
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = b.new_context(device_scale_factor=3)
        _pw = (p, b, ctx.new_page())
    return _pw[2]

MCSS = """body{margin:0;background:transparent;font-family:Calibri,Carlito,Arial,sans-serif}
#m{display:inline-block;padding:2px 4px;white-space:nowrap}
.frac{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 .1em;line-height:1.05}
.frac .num{border-bottom:.07em solid currentColor;padding:0 .1em}.frac .den{padding:0 .1em}
.m{color:#C2185B;font-weight:700}.b{color:#1565C0;font-weight:700}.g{color:#2E7D32;font-weight:700}.o{color:#E65100;font-weight:700}"""

def render(html, size_pt=24, color="#1F1F1F", bold=False, kind="math"):
    key = hashlib.md5(f"{html}|{size_pt}|{color}|{bold}|{kind}".encode()).hexdigest()[:16]
    path = f"{IMGDIR}/{key}.png"
    pg = _page()
    if kind == "math":
        px = size_pt * 96 / 72
        doc = f'<html><head><style>{MCSS}</style></head><body><div id="m" style="font-size:{px}px;color:{color};font-weight:{700 if bold else 400}">{html}</div></body></html>'
    else:
        doc = f'<html><head><style>{MCSS}</style></head><body><div id="m">{html}</div></body></html>'
    pg.set_content(doc)
    el = pg.query_selector("#m")
    bb = el.bounding_box()
    if not os.path.exists(path):
        el.screenshot(path=path, omit_background=True)
    return path, bb["width"] / 96, bb["height"] / 96

def close():
    if _pw:
        _pw[1].close(); _pw[0].stop()

# ---------- deck ----------
class Deck:
    def __init__(self, lesson, keywords, lo, standard):
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        self.lesson, self.keywords, self.lo, self.standard = lesson, keywords, lo, standard
        self.blank = self.prs.slide_layouts[6]

    # ----- primitives -----
    def box(self, s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=1.5, radius=0.12):
        sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        else: sh.fill.background()
        if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
        else: sh.line.fill.background()
        sh.shadow.inherit = False
        if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
            try: sh.adjustments[0] = radius
            except Exception: pass
        sh.text_frame.text = ""
        return sh

    def text(self, s, x, y, w, h, paras, size=20, color="1F1F1F", bold=False, align="l", anchor="t",
             fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, font="Calibri", margin=0.08, lw=1.5, spacing=None):
        """paras: str or list of str; markup **bold**, ^^magenta^^, ~~blue~~, %%green%%, !!red!!, ##orange##"""
        if isinstance(paras, str): paras = [paras]
        if fill or line:
            sh = self.box(s, x, y, w, h, fill, line, shape, lw)
        else:
            sh = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = sh.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(margin); tf.margin_top = tf.margin_bottom = Inches(0.04)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        for i, para in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
            if spacing: p.space_after = Pt(spacing)
            for seg, st in parse(para):
                r = p.add_run(); r.text = seg
                f = r.font; f.size = Pt(size); f.name = font
                f.bold = bold or st.get("b", False)
                f.italic = st.get("i", False)
                f.color.rgb = rgb(st.get("c", color))
        return sh

    def pic(self, s, path, x, y, w=None, h=None):
        kw = {}
        if w: kw["width"] = Inches(w)
        if h: kw["height"] = Inches(h)
        return s.shapes.add_picture(path, Inches(x), Inches(y), **kw)

    def math(self, s, html, x, y, size=24, color="#1F1F1F", bold=False, align="l", w=None, maxw=None):
        p, wi, hi = render(html, size, color, bold)
        if maxw and wi > maxw:
            hi = hi * maxw / wi; wi = maxw
        if align == "c" and w: x = x + (w - wi) / 2
        return self.pic(s, p, x, y, w=wi, h=hi), wi, hi

    def graph(self, s, svg, x, y, w=None, h=None):
        p, wi, hi = render(svg, kind="svg")
        if w and not h: h = hi * w / wi
        if h and not w: w = wi * h / hi
        return self.pic(s, p, x, y, w=w, h=h)

    # ----- slide frame -----
    def slide(self, section, title, badge=None, timer=None, footer=True):
        s = self.prs.slides.add_slide(self.blank)
        s._anims = []      # list of lists of shapes (each list = one click)
        s._timers = []
        bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb("FFFFFF")
        # sidebar
        n = len(ORDER); hh = 7.5 / n; sw = 1.45
        for i, name in enumerate(ORDER):
            col = SEC[name][0]
            sh = self.text(s, 0, i * hh, sw, hh + 0.01, name, size=11, color="FFFFFF", bold=False, align="c", anchor="m",
                           fill=col, font="Amasis MT Pro Black", margin=0.04)
            sh.line.fill.background()
            if name == section:
                tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(sw - 0.16), Inches(i * hh + hh / 2 - 0.16), Inches(0.32), Inches(0.32))
                tri.rotation = 270
                tri.fill.solid(); tri.fill.fore_color.rgb = rgb("FFFFFF"); tri.line.fill.background()
                sh.text_frame.paragraphs[0].runs[0].font.size = Pt(12.5)
                sh.text_frame.paragraphs[0].runs[0].font.underline = True
        # header
        hc, tc = SEC[section][1], SEC[section][2]
        hw = 8.25 if (badge or timer) else 11.6
        if badge and timer: hw = 7.0
        self.text(s, 1.65, 0.18, hw, 0.78, title, size=28, color=tc, bold=True, anchor="m", fill=hc, margin=0.18)
        bx = 1.65 + hw + 0.12
        if badge:
            self.badge(s, badge, bx, 0.18, (13.15 - bx - (1.55 if timer else 0)))
        if timer:
            self.timer(s, timer, 11.6, 0.18)
        if footer:
            self.text(s, 1.65, 6.82, 4.25, 0.56, f"**Keywords:** {self.keywords}", size=12, anchor="m", fill="FFE699", margin=0.12, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
            self.text(s, 6.0, 6.82, 1.95, 0.56, f"**Standard:**  {self.standard}", size=11, color="FFFFFF", anchor="m", fill="548235", margin=0.08, shape=MSO_SHAPE.ROUNDED_RECTANGLE, align="c")
            self.text(s, 8.05, 6.82, 5.1, 0.56, f"**LO:** {self.lo}", size=11.5, color="FFFFFF", anchor="m", fill="7030A0", margin=0.12, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        return s

    def badge(self, s, kind, x, y, w):
        styles = {
            "ido": ("I DO – Learn with Me", "C00000"),
            "wedo": ("WE DO – I guide and support", "ED7D31"),
            "together": ("You Do It Together – Collaborative", "2E75B6"),
            "youdo": ("YOU DO", "548235"),
            "levelup": ("TRY TO LEVEL UP!", "7030A0"),
            "watch": ("WATCH & LEARN", "C00000"),
        }
        if kind == "critical":
            sh = self.text(s, x, y - 0.1, w, 0.98, "Critical Thinking", size=13, color="FFFFFF", bold=True, align="c", anchor="m",
                           fill="E0301E", shape=MSO_SHAPE.EXPLOSION1, margin=0.02)
            return sh
        t, c = styles[kind]
        shp = MSO_SHAPE.PENTAGON if kind == "levelup" else MSO_SHAPE.ROUNDED_RECTANGLE
        return self.text(s, x, y, w, 0.78, t, size=14, color="FFFFFF", bold=True, align="c", anchor="m", fill=c, shape=shp, margin=0.05)

    def timer(self, s, secs, x, y):
        w, h = 1.55, 0.78
        base = self.text(s, x, y, w, h, [f"**{secs//60}:{secs%60:02d}**", "click to start"], size=13, color="000000", align="c",
                         anchor="m", fill="BDD7EE", line="000000", shape=MSO_SHAPE.RECTANGLE, lw=2)
        base.text_frame.paragraphs[0].runs[0].font.size = Pt(24)
        overlays = []
        if not CHECK:
            for k in range(1, secs + 1):
                left = secs - k
                if left == 0:
                    o = self.text(s, x, y, w, h, "**Time's up!**", size=18, color="FFFFFF", align="c", anchor="m", fill="FF0000", line="000000", lw=2)
                else:
                    col = "FF0000" if left <= 10 else "000000"
                    o = self.text(s, x, y, w, h, f"**{left//60}:{left%60:02d}**", size=26, color=col, align="c", anchor="m", fill="BDD7EE", line="000000", lw=2)
                overlays.append(o)
        s._timers.append((base, overlays))

    def reveal(self, s, *shapes):
        """Shapes appear together on the next click."""
        s._anims.append(list(shapes))

    # ----- composite widgets -----
    def answer(self, s, x, y, w, h, content, size=20, math_html=None, click=True, align="l"):
        """Pink answer box (hidden until click). content uses markup; or math_html image."""
        if math_html:
            grp = s.shapes.add_group_shape()
            bx = grp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
            bx.fill.solid(); bx.fill.fore_color.rgb = rgb("FCE4EF"); bx.line.color.rgb = rgb("C2185B"); bx.line.width = Pt(1.5)
            bx.shadow.inherit = False
            p, wi, hi = render(math_html, size, "#C2185B", True)
            sc = min(1, (w - 0.2) / wi, (h - 0.08) / hi)
            wi, hi = wi * sc, hi * sc
            px = x + (w - wi) / 2 if align == "c" else x + 0.12
            grp.shapes.add_picture(p, Inches(px), Inches(y + (h - hi) / 2), Inches(wi), Inches(hi))
            sh = grp
        else:
            sh = self.text(s, x, y, w, h, content, size=size, color="C2185B", bold=True, anchor="m", fill="FCE4EF", line="C2185B",
                           shape=MSO_SHAPE.ROUNDED_RECTANGLE, align=align)
        if click: self.reveal(s, sh)
        return sh

    def circle(self, s, x, y, n, col="002060", d=0.5, size=18):
        return self.text(s, x, y, d, d, f"**{n}**", size=size, color="FFFFFF", align="c", anchor="m", fill=col, shape=MSO_SHAPE.OVAL, margin=0)

    def tiers(self, s, items, y=1.15, h=4.25, ans_h=0.85, size=20):
        """items: list of 3 (question_paras, answer_text or ('math', html))"""
        heads = [("A  Almost there", "F4B183", "843C0C"), ("B  On Track", "FFE699", "7F6000"), ("C  Ready for More", "C5E0B4", "385723")]
        x0, gap = 1.65, 0.12; w = (13.15 - x0 - 2 * gap) / 3
        anss = []
        for i, (q, a) in enumerate(items):
            x = x0 + i * (w + gap)
            self.text(s, x, y, w, 0.5, f"**{heads[i][0]}**", size=17, color=heads[i][2], align="c", anchor="m", fill=heads[i][1], shape=MSO_SHAPE.ROUNDED_RECTANGLE)
            body = self.box(s, x, y + 0.55, w, h - 0.55, fill="FFFFFF", line=heads[i][1], lw=2.5)
            if isinstance(q, tuple):  # (paras, extra callable)
                paras, extra = q
            else:
                paras, extra = q, None
            self.text(s, x + 0.08, y + 0.62, w - 0.16, h - 0.75, paras, size=size, spacing=4)
            if extra: extra(x, y, w)
            ay = y + h + 0.1
            if isinstance(a, tuple) and a[0] == "math":
                anss.append(self.answer(s, x, ay, w, ans_h, None, math_html=a[1], size=size, click=False))
            else:
                anss.append(self.answer(s, x, ay, w, ans_h, a, size=size - 1, click=False))
        s._anims.append(anss)

    # ----- save with animations -----
    def save(self, path):
        for s in self.prs.slides:
            if getattr(s, "_anims", None) or getattr(s, "_timers", None):
                if CHECK: continue
                add_timing(s)
        self.prs.save(path)


def parse(t):
    out = []
    pat = re.compile(r"(\*\*.+?\*\*|\^\^.+?\^\^|~~.+?~~|%%.+?%%|!!.+?!!|##.+?##|__.+?__)")
    for part in pat.split(t):
        if not part: continue
        st = {}
        for mk, d in (("**", {"b": True}), ("^^", {"b": True, "c": "C2185B"}), ("~~", {"b": True, "c": "1565C0"}),
                      ("%%", {"b": True, "c": "2E7D32"}), ("!!", {"b": True, "c": "D32F2F"}), ("##", {"b": True, "c": "E65100"}),
                      ("__", {"i": True})):
            if part.startswith(mk) and part.endswith(mk) and len(part) > 4:
                part = part[2:-2]; st = d; break
        out.append((part, st))
    return out


P = "http://schemas.openxmlformats.org/presentationml/2006/main"

def _set(ctn, spid):
    return (f'<p:set><p:cBhvr><p:cTn id="{ctn}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:to><p:strVal val="visible"/></p:to></p:set>')

def add_timing(s):
    cid = [2]
    def nid():
        cid[0] += 1; return cid[0]
    bld = []
    def effect(sh, node, delay=0, fade=True):
        spid = sh.shape_id
        tag = etree.QName(sh._element).localname
        if tag == "sp": bld.append(spid)
        a = nid()
        inner = _set(nid(), spid)
        if fade:
            inner += (f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="400"/>'
                      f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>')
        pid = 10 if fade else 1
        return (f'<p:par><p:cTn id="{a}" presetID="{pid}" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="{node}">'
                f'<p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>')
    def click_group(shapes, timed=False):
        o = nid(); i = nid()
        effs = []
        for k, sh in enumerate(shapes):
            if timed:
                effs.append(effect(sh, "clickEffect" if k == 0 else "withEffect", delay=(k + 1) * 1000, fade=False))
            else:
                effs.append(effect(sh, "clickEffect" if k == 0 else "withEffect"))
        return (f'<p:par><p:cTn id="{o}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
                f'<p:par><p:cTn id="{i}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                + "".join(effs) + '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    main = "".join(click_group(g) for g in s._anims)
    xml = (f'<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>')
    if s._anims:
        xml += (f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{main}</p:childTnLst></p:cTn>'
                '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
                '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>')
    for base, ov in s._timers:
        if not ov: continue
        sid = nid()
        body = click_group(ov, timed=True)
        xml += (f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{sid}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq">'
                f'<p:stCondLst><p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{base.shape_id}"/></p:tgtEl></p:cond></p:stCondLst>'
                '<p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync>'
                f'<p:childTnLst>{body}</p:childTnLst></p:cTn>'
                f'<p:nextCondLst><p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{base.shape_id}"/></p:tgtEl></p:cond></p:nextCondLst></p:seq>')
    xml += '</p:childTnLst></p:cTn></p:par></p:tnLst>'
    if bld:
        xml += '<p:bldLst>' + "".join(f'<p:bldP spid="{b}" grpId="0" animBg="1"/>' for b in dict.fromkeys(bld)) + '</p:bldLst>'
    xml += '</p:timing>'
    el = etree.fromstring(xml)
    sld = s._element
    # timing must come after clrMapOvr / before extLst
    ext = sld.find(qn("p:extLst"))
    if ext is not None: ext.addprevious(el)
    else: sld.append(el)
