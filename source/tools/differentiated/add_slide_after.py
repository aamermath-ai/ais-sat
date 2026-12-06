"""Add a 'Differentiated Task' QR slide to a lesson deck that has NO 'Differentiated Tasks' slide.
It copies a chosen slide's sidebar, header and footer (with their pictures) and inserts the new slide right after it.
Usage: python3 add_slide_after.py <in.pptx> <out.pptx> <qr-folder> <prefix> <header text of the slide to copy, e.g. 'Evaluate: Exit Ticket'>
Needs: pip install python-pptx segno"""
import sys, copy, segno
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.opc.constants import RELATIONSHIP_TYPE as RT

SITE = 'https://aamermath-ai.github.io/ais-sat/worksheets/'
GROUPS = [  # header, file suffix, line 1, line 2, colour, soft fill
    ('Group A – Reteach', 'group-a-reteach', 'Small steps + hints', 'Easy start, then build up', 'C55A11', 'FBE5D6'),
    ('ELL', 'ell', 'Pictures + word bank', 'Short, simple sentences', 'BF9000', 'FFF4D6'),
    ('Group B – Practice', 'group-b-practice', 'On-level practice', 'Lesson skills + real life', '2F5597', 'DEEBF7'),
    ('Group C – Challenge', 'group-c-challenge', 'Think deeper', 'Find the error · UAE problems', '548235', 'E2F0D9'),
]
NS = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
RNS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'


def lines(sh, rows, anchor=MSO_ANCHOR.MIDDLE):
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = Inches(0.04)
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    for n, (text, size, bold, col, al) in enumerate(rows):
        p = tf.paragraphs[0] if n == 0 else tf.add_paragraph()
        for r in list(p.runs):
            r._r.getparent().remove(r._r)
        p.alignment = al; p.space_after = Pt(2)
        r = p.add_run(); r.text = text
        f = r.font; f.size = Pt(size); f.bold = bold; f.name = 'Calibri'; f.color.rgb = RGBColor.from_string(col)


def box(slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    s = slide.shapes.add_shape(shape, x, y, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = RGBColor.from_string(fill)
    if line:
        s.line.color.rgb = RGBColor.from_string(line); s.line.width = Pt(2)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.08
    return s


def main(src, out, qrdir, prefix, after_title):
    prs = Presentation(src)
    idx = next(i for i, s in enumerate(prs.slides)
               if any(sh.has_text_frame and sh.text_frame.text.strip() == after_title for sh in s.shapes))
    base = prs.slides[idx]
    new = prs.slides.add_slide(base.slide_layout)
    for el in list(new.shapes._spTree):
        if el.tag.endswith('}sp') or el.tag.endswith('}pic'):
            new.shapes._spTree.remove(el)
    hdr = None
    for sh in base.shapes:
        x, y = sh.left / 914400, sh.top / 914400
        txt = sh.text_frame.text.strip() if sh.has_text_frame else ''
        sidebar = x < 1.7 and sh.width / 914400 < 1.7
        footer = y > 6.3
        header = txt == after_title
        if not (sidebar or footer or header):
            continue
        el = copy.deepcopy(sh._element)
        for blip in el.iter(f'{NS}blip'):           # carry the brush-stroke pictures across
            rid = blip.get(f'{RNS}embed')
            blip.set(f'{RNS}embed', new.part.relate_to(base.part.related_part(rid), RT.IMAGE))
        new.shapes._spTree.append(el)
        if header:
            hdr = el
    lst = prs.slides._sldIdLst; ids = list(lst)
    lst.remove(ids[-1]); lst.insert(idx + 1, ids[-1])

    h = next(sh for sh in new.shapes if sh._element is hdr)
    head_col = h.text_frame.paragraphs[0].runs[0].font.color.rgb if h.text_frame.paragraphs[0].runs else RGBColor(255, 255, 255)
    lines(h, [('Differentiated Task – Scan your group’s QR code', 26, True, str(head_col or 'FFFFFF'), PP_ALIGN.LEFT)])
    h.text_frame.margin_left = Inches(0.15)

    x0, w, gap = 1.72, 2.67, 0.2
    for n, (head, suf, l1, l2, col, soft) in enumerate(GROUPS):
        x = Inches(x0 + n * (w + gap))
        card = box(new, x, Inches(1.85), Inches(w), Inches(4.0), soft, col)
        lines(card, [(l1, 17, True, col, PP_ALIGN.CENTER), (l2, 13, False, '404040', PP_ALIGN.CENTER)], MSO_ANCHOR.TOP)
        card.text_frame.margin_top = Inches(0.12)
        hd = box(new, x, Inches(1.15), Inches(w), Inches(0.6), col)
        lines(hd, [(head, 18, True, 'FFFFFF', PP_ALIGN.CENTER)])
        url = f'{SITE}{prefix}-{suf}.html'
        png = f'{qrdir}/{prefix}-{suf}.png'
        segno.make(url, error='m').save(png, scale=12, border=2, dark='#002060')
        q = Inches(2.05)
        pic = new.shapes.add_picture(png, x + (Inches(w) - q) // 2, Inches(2.72), q, q)
        pic.click_action.hyperlink.address = url
        cap = new.shapes.add_textbox(x, Inches(4.85), Inches(w), Inches(0.9))
        lines(cap, [('📱 Scan me', 16, True, '1F1F1F', PP_ALIGN.CENTER),
                    ('10 questions · no login', 13, False, '404040', PP_ALIGN.CENTER)], MSO_ANCHOR.TOP)
    strip = box(new, Inches(1.72), Inches(5.95), Inches(9.0), Inches(0.42), 'DEEBF7')
    lines(strip, [('Scan your group’s code → type your name and class → answer the 10 questions → press Send to my teacher.',
                   13, True, '002060', PP_ALIGN.CENTER)])
    prs.save(out)
    print('saved', out, '· new slide', idx + 2, 'of', len(prs.slides))


if __name__ == '__main__':
    main(*sys.argv[1:6])
