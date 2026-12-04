"""13.3 Special Right Triangles Omega worksheet, using the same generator as 4.2/4.4."""
import sys; sys.path.insert(0, "/home/claude/build")
src = open("/home/claude/build/site_ws.py").read()
exec(src[:src.index("# ---------------- 4.2")].replace("assert \"4.1\"", "0 and \"4.1\""))
from mathsvg import rtri
import json

def tri(*a, **k):
    k.setdefault("w", 380); k.setdefault("font", 18); k.setdefault("pad", 44)
    s = rtri(*a, **k)
    return s.replace('<svg ', '<svg role="img" aria-label="Right triangle" style="background:#fff;border-radius:18px" ', 1)
J = lambda s: json.dumps(s)

Q = f""" {{p:'A',id:'a1',kind:'pick',opts:['45°-45°-90°','30°-60°-90°','Neither'],ans:'45°-45°-90°',t:'Which special right triangle is this?',d:{{k:'raw',svg:{J(tri(5, 5, {'base': '4', 'height': '4'}, ('base', '45°')))}}},hint:'Look at the angles. Two equal legs means two equal angles.',steps:['The angles are 45°, 45° and 90°','The two legs are equal (4 and 4)','It is a 45°-45°-90° triangle']}},
 {{p:'A',id:'a2',kind:'pick',opts:['45°-45°-90°','30°-60°-90°','Neither'],ans:'30°-60°-90°',t:'Which special right triangle is this?',d:{{k:'raw',svg:{J(tri(6.9, 4, {}, ('base', '30°')))}}},hint:'The angles in a triangle add to 180°. Find the third angle.',steps:['90° + 30° = 120°','180° − 120° = 60°','Angles 30°, 60°, 90°: a 30°-60°-90° triangle']}},
 {{p:'A',id:'a3',kind:'pick',opts:['The side opposite 30°','The side opposite 60°','The hypotenuse'],ans:'The side opposite 30°',t:'In a 30°-60°-90° triangle, which side is the <b>shortest</b>?',d:{{k:'raw',svg:{J(tri(6.9, 4, {'height': 'short?', 'hyp': 'hyp', 'base': 'long?'}, ('base', '30°')))}}},hint:'The shortest side is always across from the smallest angle.',steps:['The smallest angle is 30°','The shortest side is across from it','So the short leg is opposite 30°']}},
 {{p:'B',id:'b1',kind:'pick',opts:['6√2','6√3','12','3√2'],ans:'6√2',t:'45°-45°-90° triangle: each leg is <b>6</b>. What is the hypotenuse?',d:{{k:'raw',svg:{J(tri(6, 6, {'base': '6', 'height': '6', 'hyp': '?'}, ('base', '45°'), {'hyp': '#C2185B'}))}}},hint:'In a 45°-45°-90° triangle, hypotenuse = leg × √2.',steps:['Pattern: x : x : x√2','x = 6','Hypotenuse = 6√2 (about 8.49)']}},
 {{p:'B',id:'b2',t:'45°-45°-90° triangle: the hypotenuse is <b>10√2</b>. How long is each leg?',ans:10,tol:.01,d:{{k:'raw',svg:{J(tri(6, 6, {'base': 'x', 'height': 'x', 'hyp': '10√2'}, ('base', '45°'), {'hyp': '#2E7D32'}))}}},hint:'Hypotenuse = leg × √2. So leg = hypotenuse ÷ √2.',steps:['x√2 = 10√2','Divide both sides by √2','x = 10']}},
 {{p:'B',id:'b3',kind:'pick',opts:['4√2','8√2','4','2√2'],ans:'4√2',t:'45°-45°-90° triangle: the hypotenuse is <b>8</b>. How long is each leg (exact)?',d:{{k:'raw',svg:{J(tri(6, 6, {'base': 'x', 'height': 'x', 'hyp': '8'}, ('base', '45°'), {'hyp': '#2E7D32'}))}}},hint:`Leg = 8 ÷ √2. Multiply top and bottom by √2.`,steps:[`x = ${{fr(8,'√2')}}`,`= ${{fr('8√2',2)}}`,'= 4√2 (about 5.66)']}},
 {{p:'C',id:'c1',t:'30°-60°-90° triangle: the short leg is <b>5</b>. How long is the hypotenuse?',ans:10,tol:.01,d:{{k:'raw',svg:{J(tri(8.66, 5, {'height': '5', 'hyp': '?'}, ('base', '30°'), {'height': '#1565C0', 'hyp': '#C2185B'}))}}},hint:'Hypotenuse = 2 × short leg.',steps:['Pattern: x : x√3 : 2x','x = 5','Hypotenuse = 2 × 5 = 10']}},
 {{p:'C',id:'c2',kind:'pick',opts:['4√3','8','4√2','2√3'],ans:'4√3',t:'30°-60°-90° triangle: the short leg is <b>4</b>. How long is the long leg?',d:{{k:'raw',svg:{J(tri(6.93, 4, {'height': '4', 'base': '?'}, ('base', '30°'), {'height': '#1565C0', 'base': '#C2185B'}))}}},hint:'Long leg = short leg × √3.',steps:['Pattern: x : x√3 : 2x','x = 4','Long leg = 4√3 (about 6.93)']}},
 {{p:'C',id:'c3',t:'30°-60°-90° triangle: the hypotenuse is <b>18</b>. How long is the short leg?',ans:9,tol:.01,d:{{k:'raw',svg:{J(tri(15.6, 9, {'height': 'x', 'hyp': '18'}, ('base', '30°'), {'height': '#C2185B', 'hyp': '#2E7D32'}))}}},hint:'Short leg = hypotenuse ÷ 2.',steps:['2x = 18','x = 18 ÷ 2','x = 9']}},
 {{p:'D',id:'d1',t:'Use a 45°-45°-90° triangle with legs 1 and 1. What is <b>tan 45°</b>?',ans:1,tol:.01,d:{{k:'raw',svg:{J(tri(5, 5, {'base': '1', 'height': '1', 'hyp': '√2'}, ('base', '45°')))}}},hint:'tan = opposite ÷ adjacent. Both legs are 1.',steps:[`tan 45° = ${{fr('opposite','adjacent')}}`,`= ${{fr(1,1)}}`,'= 1']}},
 {{p:'D',id:'d2',t:'Use a 30°-60°-90° triangle with sides 1, √3 and 2. What is <b>sin 30°</b>? (Type a decimal or a fraction like 1/2.)',ans:0.5,tol:.001,d:{{k:'raw',svg:{J(tri(6.93, 4, {'height': '1', 'base': '√3', 'hyp': '2'}, ('base', '30°'), {'height': '#C2185B', 'hyp': '#2E7D32'}))}}},hint:'sin = opposite ÷ hypotenuse. Opposite 30° is the short leg, 1.',steps:[`sin 30° = ${{fr('opposite','hypotenuse')}}`,`= ${{fr(1,2)}}`,'= 0.5']}},
 {{p:'D',id:'d3',kind:'pick',opts:['cos 30°','sin 30°','tan 60°'],ans:'cos 30°',t:`Which one equals ${{fr('√3',2)}}?`,d:{{k:'raw',svg:{J(tri(6.93, 4, {'height': '1', 'base': '√3', 'hyp': '2'}, ('base', '30°'), {'base': '#1565C0', 'hyp': '#2E7D32'}))}}},hint:'Look for √3 on top and 2 (the hypotenuse) at the bottom. Which side is next to 30°?',steps:['√3 is the side next to 30° (adjacent)','2 is the hypotenuse',`cos 30° = ${{fr('adj','hyp')}} = ${{fr('√3',2)}}`]}},
 {{p:'E',id:'e1',t:'🌴 A square garden in Dubai has sides of <b>6 m</b>. How long is the diagonal path? (nearest tenth)',unit:'m',ans:8.5,tol:.051,d:{{k:'raw',svg:{J(tri(6, 6, {'base': '6 m', 'height': '6 m', 'hyp': 'path'}, ('base', '45°'), {'hyp': '#2E7D32'}))}}},hint:'A diagonal cuts the square into two 45°-45°-90° triangles. Hypotenuse = 6√2.',steps:['Half a square is a 45°-45°-90° triangle','Diagonal = 6√2','6√2 ≈ 8.5 m']}},
 {{p:'E',id:'e2',t:'🇦🇪 A triangular sign is an <b>equilateral</b> triangle with sides <b>60 cm</b>. How tall is it? (nearest tenth)',unit:'cm',ans:51.96,tol:.06,d:{{k:'raw',svg:{J(tri(5.2, 9, {'height': 'height', 'hyp': '60 cm', 'base': '30 cm'}, ('top', '30°'), {'height': '#C2185B'}))}}},hint:'Cut it in half: a 30°-60°-90° triangle with short leg 30 cm. Height = 30√3.',steps:['Half of the base = 30 cm (short leg)','Height = long leg = 30√3','30√3 ≈ 52.0 cm']}},
 {{p:'E',id:'e3',t:'🪜 A ladder makes a <b>60°</b> angle with the ground. Its foot is <b>2 m</b> from the wall. How long is the ladder?',unit:'m',ans:4,tol:.01,d:{{k:'raw',svg:{J(tri(2, 3.46, {'base': '2 m', 'hyp': 'ladder'}, ('base', '60°'), {'hyp': '#2E7D32'}))}}},hint:'The side next to 60° is the short leg (opposite 30°). Hypotenuse = 2 × short leg.',steps:['The angle at the top is 30°','The 2 m side is opposite 30°: the short leg','Ladder = hypotenuse = 2 × 2 = 4 m']}}"""

ox, oy, u = 80, 330, 42
scene = f"""<svg viewBox="0 0 640 400" role="img">{SKY}
      <g font-family="Lexend,sans-serif" font-weight="700">
      <path d="M80 330 H250 V160 Z" fill="#fff" stroke="#00843D" stroke-width="5"/><path d="M236 330 V316 H250" fill="none" stroke="#15191c" stroke-width="2"/>
      <text x="165" y="356" text-anchor="middle" font-size="18" fill="#1f6fd1">x</text><text x="262" y="250" font-size="18" fill="#1f6fd1">x</text>
      <text x="130" y="232" font-size="18" fill="#C8102E" text-anchor="end">x√2</text><text x="100" y="322" font-size="15" fill="#E07B00">45°</text>
      <path d="M300 330 H420 V180 Z" transform="translate(0 0)" fill="none"/>
      <path d="M290 330 H420 V255 Z" fill="#fff" stroke="#1f6fd1" stroke-width="5"/><path d="M406 330 V316 H420" fill="none" stroke="#15191c" stroke-width="2"/>
      <text x="355" y="356" text-anchor="middle" font-size="18" fill="#C8102E">x√3</text><text x="432" y="298" font-size="18" fill="#1f6fd1">x</text>
      <text x="345" y="282" font-size="18" fill="#00843D" text-anchor="end">2x</text><text x="312" y="322" font-size="15" fill="#E07B00">30°</text>
      <rect x="150" y="24" width="300" height="46" rx="12" fill="#00843D"/><text x="300" y="55" text-anchor="middle" font-size="21" fill="#fff">x : x : x√2 · x : x√3 : 2x</text>
      </g></svg>"""

parts = """  <section class="part"><h2>Part A · Which triangle?</h2>
    <div class="rule"><div><b>45°-45°-90°</b> two equal legs</div><div><b>30°-60°-90°</b> half an equilateral triangle</div><div><b>Shortest side</b> opposite the smallest angle</div><div><b>Hypotenuse</b> opposite 90°</div></div>
    <p class="mut">Warm-up. Look at the angles. Tap the correct answer.</p><div id="A"></div></section>
  <section class="part"><h2>Part B · 45°-45°-90° triangles</h2><p class="mut">Pattern <b>x : x : x√2</b>. Leg → hypotenuse: multiply by √2. Hypotenuse → leg: divide by √2.</p><div id="B"></div></section>
  <section class="part"><h2>Part C · 30°-60°-90° triangles</h2><p class="mut">Pattern <b>x : x√3 : 2x</b>. The short leg x is opposite 30°. The hypotenuse is 2 × short leg.</p><div id="C"></div></section>
  <section class="part"><h2>Part D · Exact trig values</h2><p class="mut">Use the special triangles: sin = <span class="fr"><span>opp</span><span>hyp</span></span>, cos = <span class="fr"><span>adj</span><span>hyp</span></span>, tan = <span class="fr"><span>opp</span><span>adj</span></span>.</p><div id="D"></div></section>
  <section class="part"><h2>Part E · Real life</h2><p class="mut">Find the special triangle inside the shape first: half a square, or half an equilateral triangle.</p><div id="E"></div></section>

"""
OUT = "/home/claude/ais-sat/source/worksheets/g10-geometry-13-3-special-right-triangles.html"
make(dict(
    title="13.3 Special Right Triangles – Omega Worksheets", out=OUT,
    comment="/* Same system as 4.1/4.2: UAE flag colours, Lexend, stacked question cards with hints and worked steps.\n   Lesson: 13.3 Special Right Triangles (G-SRT.C.6, G-SRT.C.8) */",
    header=header("Grade 10 Geometry · Module 13", "13.3 Special Right Triangles", "I can use the side ratios of 45°-45°-90° and 30°-60°-90° triangles to find missing side lengths and exact trig values.",
                  "Standards: G-SRT.C.6, G-SRT.C.8 · In simple words: learn two patterns and find sides without a calculator.",
                  "x : x : x√2 &nbsp;·&nbsp; x : x√3 : 2x", "<b>Remember:</b> the shortest side is opposite the smallest angle; the hypotenuse is opposite 90°.",
                  ["45°-45°-90°", "30°-60°-90°", "short leg", "long leg", "hypotenuse", "√2", "√3", "exact value"],
                  "13-3-special-right-triangles.mp4", "5 min", "Two special right triangles: a 45-45-90 triangle with sides x, x and x root 2, and a 30-60-90 triangle with sides x, x root 3 and 2x. A UAE flag flies beside the Dubai skyline.", scene),
    n=15, parts_html=parts, footer="Diagrams are not to scale. Write every step in your notebook as well.",
    consts="", Q=Q, key="special133-uae",
    parts="{A:'Which triangle?',B:'45-45-90',C:'30-60-90',D:'Exact values',E:'Real life'}",
    short="13.3 Special Right Triangles", id="g10-geometry-13-3"))
s = open(OUT).read()
s = s.replace('href="../worksheets.html#grade-9"', 'href="../worksheets.html#grade-10"')
s = s.replace("  if(o.k==='card')", "  if(o.k==='raw')return o.svg;\n  if(o.k==='card')", 1)
s = s.replace("window.AISWS={id:'g10-geometry-13-3',title:'13.3 Special Right Triangles',grade:'9'", "window.AISWS={id:'g10-geometry-13-3',title:'13.3 Special Right Triangles',grade:'10'")
open(OUT, "w").write(s)
print("ok", "grade:'10'" in s, "o.k==='raw'" in s)
