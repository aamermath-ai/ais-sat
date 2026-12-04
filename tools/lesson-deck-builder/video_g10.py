import sys; sys.path.insert(0, "/home/claude/build")
from video_core import build, rows_html, F
from mathsvg import rtri

def main(left, right=""):
    return f'<div class="main"><div class="left">{left}</div><div class="right">{right}</div></div>'
def center(h):
    return f'<div class="center">{h}</div>'
M, B, G, O = "#C2185B", "#1565C0", "#2E7D32", "#E65100"
def T(*a, **k):
    k.setdefault("w", 720); k.setdefault("font", 30); k.setdefault("pad", 60)
    return rtri(*a, **k)

# ---------------------------------------------------------------- 13.1
S131 = []
S131.append(("Welcome!", [(center('<div class="big">13.1 The Tangent Ratio</div><div style="font-size:48px;color:#555">Use one angle and one side to find the missing side or angle.</div>' + T(8, 5, {}, ('base', 'θ'), w=520)),
  "Hello everyone, and welcome. Today we learn the tangent ratio. With it, we can find a missing side or a missing angle in a right triangle. We will go slowly, one step at a time.")]))
names = [("Hypotenuse", "the longest side, opposite the right angle", {'hyp': G}, {'hyp': 'hypotenuse'}),
         ("Opposite", "the side across from the angle θ", {'height': M}, {'height': 'opposite'}),
         ("Adjacent", "the side next to the angle θ (not the hypotenuse)", {'base': B}, {'base': 'adjacent'})]
says = ["First, we name the sides. The longest side, across from the right angle, is the hypotenuse.",
        "Now look at the angle theta. The side across from theta is called the opposite side.",
        "The side next to theta, that is not the hypotenuse, is called the adjacent side. Adjacent means next to."]
cols, labs = {}, {}
st = []
for i, (n, d, c, l) in enumerate(names):
    cols.update(c); labs.update(l)
    rows = [f'<b style="color:{list(x[2].values())[0]}">{x[0]}</b>: {x[1]}' for x in names[:i + 1]]
    st.append((main(rows_html(rows, i + 1), T(8, 5, dict(labs), ('base', 'θ'), dict(cols))), says[i]))
S131.append(("Name the sides", st))
form = f'<div class="big">tan θ = {F("<span class=c-m>opposite</span>", "<span class=c-b>adjacent</span>")}</div>'
S131.append(("The tangent ratio", [(center(form + '<div class="card" style="font-size:44px">Remember <b>TOA</b>: <b>T</b>angent = <b>O</b>pposite ÷ <b>A</b>djacent</div>'),
  "The tangent of an angle is the opposite side divided by the adjacent side. Tan theta equals opposite over adjacent. To remember it, say T O A. Tangent equals opposite over adjacent."),
  (center(form + '<div class="card" style="font-size:44px">🧮 Calculator in <b>DEGREE</b> mode (D on the screen)</div>'),
  "One important tip. Your calculator must be in degree mode. Look for a small D at the top of the screen before you start.")]))
L = ['Find x.',
     f'<span class="step">1</span>angle 35°: x is <b class="c-m">opposite</b>, 10 is <b class="c-b">adjacent</b>',
     f'<span class="step">2</span>tan 35° = {F("x", "10")}',
     '<span class="step">3</span>x = 10 × tan 35°',
     '<span class="step">4</span>x ≈ 10 × 0.700 ≈ <b class="c-g">7.0</b>']
says = ["Example one. Find x. The angle is thirty five degrees and the side next to it is ten.",
        "Step one. Name the sides from the angle. x is across from the angle, so x is opposite. Ten is next to the angle, so ten is adjacent. Opposite and adjacent means we use tangent.",
        "Step two. Write the ratio. Tan thirty five degrees equals x over ten.",
        "Step three. x is divided by ten, so we multiply both sides by ten. x equals ten times tan thirty five degrees.",
        "Step four. Use the calculator. Tan thirty five is about zero point seven. Ten times zero point seven is seven. So x is about seven point zero."]
S131.append(("Example 1: find a side", [(main(rows_html(L, i + 1), T(10, 7, {'base': '10', 'height': 'x'}, ('base', '35°'), {'height': M, 'base': B} if i else {})), says[i]) for i in range(5)]))
L = ['A 36 ft building makes a 5 ft shadow. Find the sun angle θ.',
     f'<span class="step">1</span>36 is <b class="c-m">opposite</b>, 5 is <b class="c-b">adjacent</b>',
     f'<span class="step">2</span>tan θ = {F(36, 5)} = 7.2',
     '<span class="step">3</span>θ = tan<sup>−1</sup>(7.2)',
     '<span class="step">4</span>θ ≈ <b class="c-g">82.1°</b>']
says = ["Example two. Now we find an angle. A building thirty six feet tall makes a shadow five feet long. What is the angle of the sun, theta?",
        "Step one. From the angle theta on the ground, the building, thirty six, is opposite. The shadow, five, is adjacent.",
        "Step two. Tan theta equals thirty six over five, which is seven point two.",
        "Step three. To find an angle, we use the inverse tangent. On the calculator, press shift, then tan. Theta equals tan inverse of seven point two.",
        "Step four. The answer is about eighty two point one degrees. The sun is very high in the sky."]
S131.append(("Example 2: find an angle", [(main(rows_html(L, i + 1), T(5, 36 / 4, {'base': '5 ft', 'height': '36 ft'}, ('base', 'θ'), {'height': M, 'base': B} if i else {}, w=520, h=760)), says[i]) for i in range(5)]))
summ = ('<div class="card" style="font-size:46px;line-height:1.7;text-align:left">'
        '<span class="step">1</span>Name the sides from the angle: opposite, adjacent<br>'
        f'<span class="step">2</span>tan θ = {F("opposite", "adjacent")}<br>'
        '<span class="step">3</span>Missing side → multiply (or divide)<br>'
        '<span class="step">4</span>Missing angle → tan<sup>−1</sup> (shift tan)</div>')
S131.append(("Remember", [(center(summ), "Let us remember. One, name the sides from the angle. Two, tan theta equals opposite over adjacent. Three, to find a missing side, multiply or divide. Four, to find a missing angle, use tan inverse. And keep your calculator in degree mode. Great work today!")]))

# ---------------------------------------------------------------- 13.2
S132 = []
S132.append(("Welcome!", [(center('<div class="big">13.2 Sine and Cosine</div><div style="font-size:48px;color:#555">Two more ratios that use the <b class="c-g">hypotenuse</b>.</div>'),
  "Hello everyone, and welcome back. Today we learn two more ratios, sine and cosine. Both of them use the hypotenuse, the longest side. Let us go step by step.")]))
S132.append(("SOH CAH TOA", [
  (center(f'<div class="big" style="font-size:70px"><span class="c-m">S</span>OH &nbsp; <span class="c-b">C</span>AH &nbsp; <span class="c-o">T</span>OA</div><div class="card" style="font-size:44px;line-height:1.8">sin θ = {F("opposite", "hypotenuse")} &nbsp;&nbsp; cos θ = {F("adjacent", "hypotenuse")} &nbsp;&nbsp; tan θ = {F("opposite", "adjacent")}</div>'),
   "Here is a magic word to remember all three ratios: SOH CAH TOA. S O H means sine equals opposite over hypotenuse. C A H means cosine equals adjacent over hypotenuse. And T O A, from last lesson, means tangent equals opposite over adjacent."),
  (center('<div class="card" style="font-size:46px;line-height:1.8;text-align:left">Which one do I use?<br>✔ Look at the 2 sides you <b>know</b> or <b>want</b><br>opposite + hypotenuse → <b class="c-m">sin</b><br>adjacent + hypotenuse → <b class="c-b">cos</b><br>opposite + adjacent → <b class="c-o">tan</b></div>'),
   "How do we choose? Look at the two sides in the question, the one you know and the one you want. Opposite and hypotenuse means sine. Adjacent and hypotenuse means cosine. Opposite and adjacent means tangent.")]))
L = ['Hypotenuse 12, angle 40°. Find x and y.',
     f'<span class="step">1</span>x is <b class="c-m">opposite</b>, 12 is <b class="c-g">hypotenuse</b> → sin',
     f'<span class="step">2</span>sin 40° = {F("x", "12")} → x = 12 sin 40° ≈ <b>7.7</b>',
     f'<span class="step">3</span>y is <b class="c-b">adjacent</b> → cos 40° = {F("y", "12")}',
     '<span class="step">4</span>y = 12 cos 40° ≈ <b>9.2</b>']
says = ["Example one. The hypotenuse is twelve and the angle is forty degrees. Find x and y.",
        "Step one. x is across from the angle, so x is opposite. Twelve is the hypotenuse. Opposite and hypotenuse means sine.",
        "Step two. Sine forty degrees equals x over twelve. Multiply by twelve. x equals twelve sine forty, which is about seven point seven.",
        "Step three. y is next to the angle, so y is adjacent. Adjacent and hypotenuse means cosine. Cos forty degrees equals y over twelve.",
        "Step four. y equals twelve cos forty, which is about nine point two."]
S132.append(("Example 1: find two sides", [(main(rows_html(L, i + 1), T(9.2, 7.7, {'base': 'y', 'height': 'x', 'hyp': '12'}, ('base', '40°'), {'height': M, 'hyp': G} if i in (1, 2) else ({'base': B, 'hyp': G} if i > 2 else {}))), says[i]) for i in range(5)]))
L = ['Find the hypotenuse h. Angle 55°, opposite side 10.',
     f'<span class="step">1</span>opposite + hypotenuse → sin 55° = {F(10, "h")}',
     '<span class="step">2</span>h is at the <b>bottom</b>: h = 10 ÷ sin 55°',
     '<span class="step">3</span>h ≈ 10 ÷ 0.819 ≈ <b class="c-g">12.2</b>']
says = ["Example two. This time the missing side is the hypotenuse. The angle is fifty five degrees and the opposite side is ten.",
        "Step one. Opposite and hypotenuse, so we use sine. Sine fifty five degrees equals ten over h.",
        "Step two. Be careful. Now h is at the bottom of the fraction. So we divide. h equals ten divided by sine fifty five degrees.",
        "Step three. Sine fifty five is about zero point eight one nine. Ten divided by that is about twelve point two. The hypotenuse is always the longest side, so this answer makes sense."]
S132.append(("Example 2: the hypotenuse", [(main(rows_html(L, i + 1), T(7, 10, {'height': '10', 'hyp': 'h'}, ('base', '55°'), {'height': M, 'hyp': G} if i else {}, w=600)), says[i]) for i in range(4)]))
L = ['Opposite 3, hypotenuse 6. Find the angle θ.',
     f'<span class="step">1</span>sin θ = {F(3, 6)} = 0.5',
     '<span class="step">2</span>θ = sin<sup>−1</sup>(0.5)',
     '<span class="step">3</span>θ = <b class="c-g">30°</b>']
says = ["Example three. Find an angle. The opposite side is three and the hypotenuse is six.",
        "Step one. Opposite and hypotenuse means sine. Sine theta equals three over six, which is zero point five.",
        "Step two. To find the angle, use inverse sine. Press shift, then sin. Theta equals sine inverse of zero point five.",
        "Step three. Theta equals thirty degrees."]
S132.append(("Example 3: find an angle", [(main(rows_html(L, i + 1), T(5.2, 3, {'height': '3', 'hyp': '6'}, ('base', 'θ'), {'height': M, 'hyp': G} if i else {})), says[i]) for i in range(4)]))
summ = ('<div class="card" style="font-size:46px;line-height:1.7;text-align:left">'
        '<span class="step">1</span>SOH CAH TOA: choose the ratio from the 2 sides<br>'
        '<span class="step">2</span>Missing side on top → multiply<br>'
        '<span class="step">3</span>Missing side at the bottom → divide<br>'
        '<span class="step">4</span>Missing angle → sin<sup>−1</sup> or cos<sup>−1</sup></div>')
S132.append(("Remember", [(center(summ), "Let us remember. One, say SOH CAH TOA and choose the ratio from the two sides. Two, if the missing side is on top of the fraction, multiply. Three, if it is at the bottom, divide. Four, to find an angle, use sine inverse or cosine inverse. Well done today!")]))

# ---------------------------------------------------------------- 13.3
S133 = []
S133.append(("Welcome!", [(center('<div class="big">13.3 Special Right Triangles</div><div style="font-size:48px;color:#555">Two triangles with sides you can find <b>without</b> a calculator.</div>'),
  "Hello everyone, and welcome. Today we meet two special right triangles. Their sides always follow the same pattern, so we can find missing sides quickly, without trig on the calculator.")]))
L = ['45°-45°-90°: two equal legs x',
     '<span class="step">1</span>Pythagoras: x² + x² = hyp²',
     '<span class="step">2</span>2x² = hyp² → hyp = x√2',
     '<span class="step">3</span>Pattern: <b class="c-b">x</b> : <b class="c-b">x</b> : <b class="c-g">x√2</b>']
says = ["The first special triangle has angles of forty five, forty five and ninety degrees. Its two legs are equal. Call each one x.",
        "Use Pythagoras. x squared plus x squared equals the hypotenuse squared.",
        "Two x squared equals the hypotenuse squared. Take the square root. The hypotenuse is x root two.",
        "So the pattern is x, x, x root two. Leg, leg, and leg times root two."]
S133.append(("The 45°-45°-90° triangle", [(main(rows_html(L, i + 1), T(6, 6, {'base': 'x', 'height': 'x', 'hyp': 'x√2' if i > 1 else ''}, ('base', '45°'), {'hyp': G} if i > 1 else {}, w=600)), says[i]) for i in range(4)]))
L = ['Leg = 5. Hypotenuse?',
     '<span class="step">1</span>hyp = leg × √2 = <b class="c-g">5√2 ≈ 7.07</b>',
     'Hypotenuse = 8. Leg?',
     f'<span class="step">2</span>leg = 8 ÷ √2 = <b class="c-g">4√2 ≈ 5.66</b>']
says = ["Example one. The leg is five. What is the hypotenuse?",
        "Multiply the leg by root two. The hypotenuse is five root two, which is about seven point zero seven.",
        "Now go backwards. The hypotenuse is eight. What is the leg?",
        "Divide by root two. Eight divided by root two is four root two, about five point six six."]
S133.append(("Using 45°-45°-90°", [(main(rows_html(L, i + 1), T(6, 6, {'base': '5' if i < 2 else 'leg', 'height': '5' if i < 2 else 'leg', 'hyp': ('?' if i == 0 else '5√2') if i < 2 else '8'}, ('base', '45°'), w=600)), says[i]) for i in range(4)]))
L = ['30°-60°-90°: half of an equilateral triangle',
     '<span class="step">1</span>short leg = <b class="c-b">x</b> (opposite 30°)',
     '<span class="step">2</span>hypotenuse = <b class="c-g">2x</b>',
     '<span class="step">3</span>long leg = <b class="c-m">x√3</b> (opposite 60°)']
says = ["The second special triangle has angles of thirty, sixty and ninety degrees. It is exactly half of an equilateral triangle.",
        "The shortest leg is across from the thirty degree angle. Call it x.",
        "The hypotenuse is always two times the short leg. Two x.",
        "The long leg, across from sixty degrees, is x root three. So the pattern is x, x root three, two x."]
S133.append(("The 30°-60°-90° triangle", [(main(rows_html(L, i + 1), T(1.732 * 4, 4, {'height': 'x' if i else '', 'hyp': '2x' if i > 1 else '', 'base': 'x√3' if i > 2 else ''}, ('base', '30°'), {'height': B, 'hyp': G, 'base': M} if i else {})), says[i]) for i in range(4)]))
L = ['Short leg = 4.',
     '<span class="step">1</span>hypotenuse = 2 × 4 = <b class="c-g">8</b>',
     '<span class="step">2</span>long leg = 4√3 ≈ <b class="c-m">6.93</b>',
     f'Exact values: sin 30° = {F(1, 2)}, cos 30° = {F("√3", 2)}, tan 45° = 1']
says = ["Example two. The short leg is four.",
        "The hypotenuse is two times four, which is eight.",
        "The long leg is four root three, about six point nine three.",
        "These triangles also give exact trig values. For example, sine thirty is one half, cos thirty is root three over two, and tan forty five is one."]
S133.append(("Using 30°-60°-90°", [(main(rows_html(L, i + 1), T(1.732 * 4, 4, {'height': '4', 'hyp': '8' if i else '', 'base': '4√3' if i > 1 else ''}, ('base', '30°'), {'height': B, 'hyp': G, 'base': M})), says[i]) for i in range(4)]))
summ = ('<div class="card" style="font-size:46px;line-height:1.7;text-align:left">'
        '<span class="step">1</span>45°-45°-90° → x : x : x√2<br>'
        '<span class="step">2</span>30°-60°-90° → x : x√3 : 2x<br>'
        '<span class="step">3</span>Shortest side is opposite the smallest angle<br>'
        '<span class="step">4</span>Going back → divide by √2, √3 or 2</div>')
S133.append(("Remember", [(center(summ), "Let us remember. One, forty five, forty five, ninety: x, x, x root two. Two, thirty, sixty, ninety: x, x root three, two x. Three, the shortest side is always across from the smallest angle. Four, to go backwards, divide. Excellent work today!")]))

if __name__ == "__main__":
    import video_core; video_core.BRAND = "Geometry"
    n = sys.argv[1]
    S = {"131": S131, "132": S132, "133": S133}[n]
    name = {"131": "13.1 Tangent Ratio", "132": "13.2 Sine and Cosine Ratios", "133": "13.3 Special Right Triangles"}[n]
    if len(sys.argv) > 2:  # preview
        from video_core import page
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width": 1920, "height": 1080})
            for si, (t, sts) in enumerate(S):
                pg.set_content(page(n[:2] + "." + n[2], t, sts[-1][0], si, len(S))); pg.screenshot(path=f"/home/claude/render/pv{n}_{si}.png")
            b.close()
    else:
        print(build(f"{name} - Video Explanation.mp4", n[:2] + "." + n[2], S, f"/home/claude/out/v{n}"))
