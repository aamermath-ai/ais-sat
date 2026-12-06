"""Add a 'Differentiated Task' QR slide right after a lesson deck's 'Differentiated Tasks' slide.
Usage: python3 add_slide.py <in.pptx> <out.pptx> <qr-folder> <prefix>
prefix = worksheet file prefix, e.g. g9-algebra-4-4 → g9-algebra-4-4-group-a-reteach.html etc.
Needs: pip install python-pptx segno"""
import sys, copy, segno
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SITE = 'https://aamermath-ai.github.io/ais-sat/worksheets/'
GROUPS = [  # header text on the slide, file suffix, line 1, line 2, colour
    ('Group A', 'group-a-reteach', 'Small steps + hints', 'Easy start, then build up', 'C55A11'),
    ('ELL', 'ell', 'Pictures + word bank', 'Short, simple sentences', 'BF9000'),
    ('Group B', 'group-b-practice', 'On-level practice', 'Lesson skills + real life', '2F5597'),
    ('Group C', 'group-c-challenge', 'Think deeper', 'Errors · UAE problems', '548235'),
]


def set_text(sh, lines):
    tf = sh.text_frame
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    for n, (text, size, bold, col, al) in enumerate(lines):
        p = tf.paragraphs[0] if n == 0 else tf.add_paragraph()
        for r in list(p.runs):
            r._r.getparent().remove(r._r)
        p.alignment = al; p.space_after = Pt(2)
        r = p.add_run(); r.text = text
        f = r.font; f.size = Pt(size); f.bold = bold; f.name = 'Calibri'; f.color.rgb = RGBColor.from_string(col)


def main(src, out, qrdir, prefix, lines2=None):
    prs = Presentation(src)
    idx = next(i for i, s in enumerate(prs.slides)
               if any(sh.has_text_frame and sh.text_frame.text.strip().startswith('Differentiated Tasks') for sh in s.shapes))
    base = prs.slides[idx]
    new = prs.slides.add_slide(base.slide_layout)
    for el in list(new.shapes._spTree):
        if el.tag.endswith('}sp') or el.tag.endswith('}pic'):
            new.shapes._spTree.remove(el)
    H = prs.slide_height
    for sh in base.shapes:
        top_in = sh.top / 914400
        txt = sh.text_frame.text.strip() if sh.has_text_frame else ''
        keep = sh.left < Inches(1.6) or top_in < 4.8 or top_in > 6.75 or txt.startswith('Extra practice')
        if sh.shape_type == 13 or not keep:   # drop old pictures/QR blocks in the lower area
            continue
        new.shapes._spTree.append(copy.deepcopy(sh._element))
    lst = prs.slides._sldIdLst; ids = list(lst)
    lst.remove(ids[-1]); lst.insert(idx + 1, ids[-1])

    shapes = list(new.shapes)
    def find(pred):
        return next(sh for sh in shapes if sh.has_text_frame and pred(sh.text_frame.text.strip(), sh))
    set_text(find(lambda t, s: t.startswith('Differentiated Tasks')),
             [('Differentiated Task – Scan your group’s QR code', 28, True, 'FFFFFF', PP_ALIGN.LEFT)])
    top = Inches(2.0); box_h = Inches(4.05); qr = Inches(2.05)
    for (head, suf, l1, l2, col), extra in zip(GROUPS, lines2 or [None] * 4):
        hdr = find(lambda t, s: t.startswith(head) and s.top < Inches(1.6))
        body = min((sh for sh in shapes if sh.top > hdr.top + Inches(0.5) and abs(sh.left - hdr.left) < Inches(0.1)),
                   key=lambda s: s.top)
        body.top = top; body.height = box_h
        body.text_frame.vertical_anchor = MSO_ANCHOR.TOP
        set_text(body, [(l1, 18, True, col, PP_ALIGN.CENTER), (extra or l2, 14, False, '404040', PP_ALIGN.CENTER)])
        url = f'{SITE}{prefix}-{suf}.html'
        png = f'{qrdir}/{prefix}-{suf}.png'
        segno.make(url, error='m').save(png, scale=12, border=2, dark='#002060')
        pic = new.shapes.add_picture(png, body.left + (body.width - qr) // 2, top + Inches(0.92), qr, qr)
        pic.click_action.hyperlink.address = url
        cap = new.shapes.add_textbox(body.left, top + Inches(3.0), body.width, Inches(0.9))
        cap.text_frame.word_wrap = True
        set_text(cap, [('📱 Scan me', 16, True, '1F1F1F', PP_ALIGN.CENTER),
                       ('10 questions · no login', 13, False, '404040', PP_ALIGN.CENTER)])
    strip = find(lambda t, s: t.startswith('Extra practice'))
    strip.left = Inches(1.65); strip.width = Inches(11.5)
    strip.top = Inches(6.1); strip.height = Inches(0.62)
    strip.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    set_text(strip, [('Scan your group’s code → type your name and class → answer the 10 questions → press Send to my teacher.',
                      15, True, '002060', PP_ALIGN.CENTER)])
    prs.save(out)
    print('saved', out, '· new slide', idx + 2, 'of', len(prs.slides))


if __name__ == '__main__':
    main(*sys.argv[1:5])
