import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mathsvg import F, grid

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,Arial,sans-serif;color:#1d2433;font-size:12.5pt}
.page{width:210mm;height:297mm;padding:11mm 13mm 12mm;position:relative;page-break-after:always;overflow:hidden}
.page:last-child{page-break-after:auto}
.hdr{display:flex;align-items:stretch;border-radius:10px;overflow:hidden;border:2px solid var(--c)}
.hdr .l{background:var(--c);color:#fff;padding:7px 14px;display:flex;flex-direction:column;justify-content:center;min-width:46mm}
.hdr .l b{font-size:17pt;line-height:1.1}.hdr .l span{font-size:9.5pt;opacity:.9}
.hdr .r{flex:1;padding:6px 12px;display:flex;flex-direction:column;justify-content:center}
.hdr .r .t{font-size:16pt;font-weight:800;color:#002060}
.hdr .r .s{font-size:9.5pt;color:#555}
.who{display:flex;gap:10px;margin:7px 0 8px;font-size:10.5pt}
.who div{flex:1;border-bottom:1.5px solid #888;padding:2px 0}
.foot{position:absolute;left:13mm;right:13mm;bottom:6mm;font-size:8.5pt;color:#888;display:flex;justify-content:space-between;border-top:1px solid #ddd;padding-top:3px}
h2{font-size:13.5pt;margin:9px 0 5px;color:#fff;background:var(--c);display:inline-block;padding:3px 12px;border-radius:14px}
h3{font-size:12.5pt;margin:8px 0 4px;color:#002060}
.box{border:2px solid #cfd5e1;border-radius:10px;padding:8px 11px;margin:5px 0}
.learn{background:#FFF8E6;border-color:#FFC000}
.tip{background:#E9F5E1;border-color:#70AD47}
.warn{background:#FDECEC;border-color:#E57373}
.blue{background:#EAF2FB;border-color:#2E75B6}
.pink{background:#FCE4EF;border-color:#C2185B}
.row{display:flex;gap:10px;align-items:flex-start}
.col{flex:1}
.q{display:flex;gap:9px;margin:7px 0;align-items:flex-start}
.qn{flex:0 0 26px;height:26px;border-radius:50%;background:var(--c);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:11.5pt}
.qt{flex:1}
.bl{display:inline-block;min-width:26mm;border-bottom:1.6px solid #333;height:1.25em;vertical-align:bottom;text-align:center;color:#C2185B;font-weight:700}
.bl.s{min-width:13mm}.bl.l{min-width:50mm}
.nw{white-space:nowrap}
.fb{display:inline-block;width:12mm;height:8.5mm;border:2px solid #333;border-radius:5px;vertical-align:middle;background:#fff;text-align:center;line-height:8mm;color:#C2185B;font-weight:800}
.fb.w{width:24mm}
.lines div{border-bottom:1.3px solid #9aa3b5;height:8.5mm}
.work{border:1.8px dashed #9aa3b5;border-radius:8px;min-height:18mm;padding:4px 8px;color:#888;font-size:9pt}
.step{display:inline-flex;width:22px;height:22px;border-radius:50%;background:#002060;color:#fff;font-weight:800;align-items:center;justify-content:center;font-size:10.5pt;margin-right:5px}
.m{color:#C2185B;font-weight:800}.b{color:#1565C0;font-weight:800}.g{color:#2E7D32;font-weight:800}.o{color:#E65100;font-weight:800}.r{color:#d32f2f;font-weight:800}
.frac{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 .1em;line-height:1.05;font-size:1em}
.frac .num{border-bottom:.08em solid currentColor;padding:0 .12em}.frac .den{padding:0 .12em}
table.t{border-collapse:collapse;margin:4px 0}
table.t td,table.t th{border:1.6px solid #9aa3b5;padding:4px 10px;text-align:center;min-width:12mm;height:8mm}
table.t th{background:#DEEBF7;color:#002060}
.big{font-size:19pt;font-weight:800}
.center{text-align:center}
.small{font-size:10pt;color:#555}
.kw{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.kw div{border:2px solid #cfd5e1;border-radius:9px;padding:5px;text-align:center;font-size:10.5pt;background:#fff}
.kw .ic{font-size:22pt;line-height:1.2}
.key{color:#C2185B;font-weight:700}
.sol{border-left:4px solid var(--c);padding:3px 10px;margin:5px 0 9px;background:#fafbfd}
.sol p{margin:2px 0}
.badge{display:inline-block;background:#002060;color:#fff;border-radius:6px;padding:1px 8px;font-size:10pt;font-weight:700}
"""

def page(inner, lesson, title, kind, color, pno, total, who=True, footer_note=""):
    w = ('<div class="who"><div>Name:</div><div style="flex:.6">Class:</div><div style="flex:.6">Date:</div></div>' if who else '<div style="height:6px"></div>')
    return f"""<div class="page" style="--c:{color}">
<div class="hdr"><div class="l"><b>{kind}</b><span>Lesson {lesson} · Algebra 1</span></div>
<div class="r"><div class="t">{title}</div><div class="s">Grade 9 · Teacher: Mr Aamer · American International School Dubai</div></div></div>
{w}{inner}
<div class="foot"><div>{kind} · {lesson} {title}{footer_note}</div><div>Page {pno} of {total}</div></div></div>"""

def pdf(pages_html, out):
    from playwright.sync_api import sync_playwright
    html = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages_html)}</body></html>'
    with open(out.replace(".pdf", ".html"), "w") as f: f.write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page()
        pg.set_content(html); pg.wait_for_timeout(200)
        # overflow check
        ov = pg.evaluate("""()=>[...document.querySelectorAll('.page')].map((p,i)=>{const f=p.querySelector('.foot');let m=0;for(const c of p.children){if(c===f)continue;const r=c.getBoundingClientRect();m=Math.max(m,r.bottom-p.getBoundingClientRect().top)}return [i+1,Math.round(m),Math.round(p.getBoundingClientRect().height)]})""")
        for i, m, h in ov:
            if m > h - 45: print(f"  OVERFLOW {os.path.basename(out)} page {i}: content bottom {m}px of {h}px")
        pg.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)
        b.close()

def lines(n): return '<div class="lines">' + "<div></div>" * n + "</div>"
def bl(t="", c=""): return f'<span class="bl {c}">{t}</span>'
def fb(t="", c=""): return f'<span class="fb {c}">{t}</span>'
def q(n, body): return f'<div class="q"><div class="qn">{n}</div><div class="qt">{body}</div></div>'
