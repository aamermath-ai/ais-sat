import sys; sys.path.insert(0, "/home/claude/build")
from video_core import build, rows_html, F, grid

def main(left, right=""):
    return f'<div class="main"><div class="left">{left}</div><div class="right">{right}</div></div>'
def center(h):
    return f'<div class="center">{h}</div>'

S = []
# 1 intro
S.append(("Welcome!", [
    (center('<div class="big">4.2 Linear Functions</div><div style="font-size:48px;color:#555">A <b class="c-p">linear function</b> makes a <b class="c-g">straight line</b>.</div>'
            + grid(-1, 6, -1, 6, [("line", 1, 0, "#2E7D32", 5)], w=380, labels=False)),
     "Hello everyone, and welcome. Today we will learn about linear functions. Do not worry. We will go slowly, one small step at a time. Here is the big idea. A linear function is a rule that makes a straight line when we draw it. Straight. Like a ruler."),
]))
# 2 linear or not
rows = [
    'f(x) = 2x + 1 &nbsp; <span class="ok">✔ linear</span>',
    'f(x) = 5 &nbsp; <span class="ok">✔ linear</span> <span style="font-size:34px;color:#666">(flat line)</span>',
    'f(x) = x<sup>2</sup> + 3 &nbsp; <span class="no">✘ not linear</span>',
    f'f(x) = {F(3,"x")} &nbsp; <span class="no">✘ not linear</span>',
]
says = [
    "How do we know if a function is linear? Look at the x. In f of x equals two x plus one, the x is alone, with no little power on it. So this one is linear.",
    "f of x equals five is also linear. There is no x at all, so the answer is always five. That gives a flat, horizontal line.",
    "Now look at f of x equals x squared plus three. The x has a little two on it. That is x squared. A squared x makes a curve, not a straight line. So this one is not linear.",
    "And f of x equals three over x. Here x is at the bottom of a fraction. That also makes a curve. So it is not linear. Remember: x alone, with power one, and not at the bottom of a fraction, means linear.",
]
S.append(("Linear or not?", [(main(rows_html(rows, i + 1),
    '<div class="card" style="font-size:40px;line-height:1.6"><b>Linear test</b><br>✔ x has power 1<br>✘ no x<sup>2</sup><br>✘ no x at the bottom</div>'), says[i]) for i in range(4)]))
# 3 slope intercept form
form = '<div class="big">f(x) = <span class="c-m">m</span>x + <span class="c-b">b</span></div>'
S.append(("Slope-intercept form", [
    (center(form), "Most linear functions can be written like this. f of x equals m x plus b. This is called slope intercept form. It has two special numbers. Let us meet them."),
    (center(form + '<div class="card" style="font-size:46px"><span class="c-m">m</span> = <b>slope</b> = how steep the line is<br><span style="font-size:38px;color:#555">slope = '
            + F("rise", "run") + ' = ' + F("up or down", "right") + '</span></div>'),
     "The first number is m. m is the slope. The slope tells us how steep the line is. Slope is rise over run. Rise means how many steps we go up or down. Run means how many steps we go to the right."),
    (center(form + '<div class="card" style="font-size:46px"><span class="c-b">b</span> = <b>y-intercept</b> = where the line crosses the y-axis<br><span style="font-size:38px;color:#555">the starting point (0, <span class="c-b">b</span>)</span></div>'),
     "The second number is b. b is the y intercept. It is the place where the line crosses the y axis, the up and down axis. Think of b as the starting point. The point is zero comma b."),
]))
# 4 example graph f(x)=2x+1
L = ['f(x) = <span class="c-m">2</span>x + <span class="c-b">1</span>',
     '<span class="step">1</span>Plot <span class="c-b">b</span>: point (0, <span class="c-b">1</span>)',
     f'<span class="step">2</span>Slope <span class="c-m">2</span> = {F(2,1)}: up <span class="c-m">2</span>, right 1',
     '<span class="step">3</span>Do it again: (2, 5)',
     '<span class="step">4</span>Join the dots with a ruler']
G = [[],
     [("pt", 0, 1, "#1565C0", "(0, 1)", "l")],
     [("pt", 0, 1, "#1565C0", "(0, 1)", "l"), ("arrow", 0, 1, 0, 3, "#C2185B", "up 2", "left"), ("arrow", 0, 3, 1, 3, "#E65100", "right 1", "above"), ("pt", 1, 3, "#C2185B", "(1, 3)", "r")],
     [("pt", 0, 1, "#1565C0", "(0, 1)", "l"), ("pt", 1, 3, "#C2185B", "(1, 3)", "r"), ("arrow", 1, 3, 1, 5, "#C2185B", "", "left"), ("arrow", 1, 5, 2, 5, "#E65100"), ("pt", 2, 5, "#C2185B", "(2, 5)", "r")],
     [("line", 2, 1, "#2E7D32", 5), ("pt", 0, 1, "#1565C0", "(0, 1)", "l"), ("pt", 1, 3, "#C2185B", "(1, 3)", "r"), ("pt", 2, 5, "#C2185B", "(2, 5)", "r")]]
says = ["Let us draw one together. f of x equals two x plus one. The number in front of x is two, so the slope m is two. The number on its own is one, so b is one.",
        "Step one. Start with b. b is one, so we put a dot on the y axis at one. That is the point zero comma one.",
        "Step two. Use the slope. The slope is two. We can write two as two over one. So from our dot, we go up two, and then right one. Put a new dot. That is the point one comma three.",
        "Step three. Do it again. Up two, right one. Now we are at the point two comma five.",
        "Step four. Take a ruler and join the dots. And that is our straight line. Well done!"]
S.append(("Let's graph f(x) = 2x + 1", [(main(rows_html(L, i + 1), grid(-3, 4, -2, 7, G[i], w=760, font=24)), says[i]) for i in range(5)]))
# 5 negative slope
L = [f'f(x) = <span class="c-m">−{F(3,4)}</span>x + <span class="c-b">2</span>',
     '<span class="step">1</span>Plot <span class="c-b">b</span>: (0, <span class="c-b">2</span>)',
     f'<span class="step">2</span>Slope {F("−3","4")}: <b>down</b> 3, right 4',
     '<span class="step">3</span>Join the dots. The line goes <b>down</b> ↘']
G = [[], [("pt", 0, 2, "#1565C0", "(0, 2)", "l")],
     [("pt", 0, 2, "#1565C0", "(0, 2)", "l"), ("arrow", 0, 2, 0, -1, "#C2185B", "down 3", "left"), ("arrow", 0, -1, 4, -1, "#E65100", "right 4", "below"), ("pt", 4, -1, "#C2185B", "(4, −1)", "ur")],
     [("line", -0.75, 2, "#2E7D32", 5), ("pt", 0, 2, "#1565C0", "(0, 2)", "ur"), ("pt", 4, -1, "#C2185B", "(4, −1)", "ur")]]
says = ["Now a harder one. f of x equals negative three quarters x plus two. The slope m is negative three over four. And b is two.",
        "Step one. Start at b. Put a dot at zero comma two.",
        "Step two. The slope is negative three over four. Negative means we go down. So we go down three, then right four. Our new dot is at four comma negative one.",
        "Step three. Join the dots. See how the line goes down from left to right? A negative slope always goes downhill. A positive slope goes uphill."]
S.append(("A negative slope", [(main(rows_html(L, i + 1), grid(-3, 6, -3, 5, G[i], w=760, font=24)), says[i]) for i in range(4)]))
# 6 real-world
L = ['Start <b>1200 mi</b> from home · <b>60 mi per hour</b>',
     'd(x) = <span class="c-b">1200</span> − <span class="c-m">60</span>x',
     '<span class="c-m">slope −60</span> · <span class="c-b">start (0, 1200)</span>',
     'Home: 1200 − 60x = 0 → x = 20 h',
     'Domain 0 ≤ x ≤ 20<br>Range 0 ≤ d(x) ≤ 1200']
g = lambda items: grid(0, 22, 0, 1400, items, w=800, h=640, xstep=2, ystep=200, xname="x", yname="d", font=22, axis_titles=("Time (hours)", "Distance (miles)"))
G = [[], [], [("pt", 0, 1200, "#1565C0", "(0, 1200)", "r")],
     [("pt", 0, 1200, "#1565C0", "(0, 1200)", "r"), ("pt", 20, 0, "#C2185B", "(20, 0)", "ul")],
     [("line", -60, 1200, "#2E7D32", 5, 0, 20), ("pt", 0, 1200, "#1565C0", "(0, 1200)", "r"), ("pt", 20, 0, "#C2185B", "(20, 0)", "ul")]]
says = ["Linear functions help us in real life. Tamika is driving home. She starts twelve hundred miles from home. She drives at sixty miles per hour.",
        "Every hour, she gets sixty miles closer. So her distance from home is d of x equals twelve hundred minus sixty x. Here x is the number of hours.",
        "The slope is negative sixty, because the distance goes down by sixty each hour. The y intercept is zero comma twelve hundred. That is where she starts.",
        "When does she get home? When the distance is zero. Twelve hundred minus sixty x equals zero. So x equals twenty. She is home after twenty hours.",
        "So time can only be from zero to twenty hours. That is the domain. And the distance can only be from zero to twelve hundred miles. That is the range. In real life, we only draw the part of the line that makes sense."]
S.append(("Real life: Tamika drives home", [(main(rows_html(L, i + 1), g(G[i])), says[i]) for i in range(5)]))
# 7 summary
summ = ('<div class="card" style="font-size:46px;line-height:1.7;text-align:left">'
        '<span class="step">1</span>Linear = straight line (x has power 1)<br>'
        '<span class="step">2</span>f(x) = <span class="c-m">m</span>x + <span class="c-b">b</span><br>'
        f'<span class="step">3</span>Plot <span class="c-b">b</span>, then use <span class="c-m">slope</span> = {F("rise","run")}<br>'
        '<span class="step">4</span>Real life: domain = the x-values that make sense</div>')
S.append(("Remember", [(center(summ), "Let us remember what we learned. One. A linear function makes a straight line. Two. We write it as f of x equals m x plus b. Three. To graph it, plot b first, then use the slope, rise over run. Four. In real life, the domain is only the x values that make sense. Great work today. Now try the questions in your lesson. You can do it!")]))

if __name__ == "__main__":
    print(build("4.2 Linear Functions - Video Explanation.mp4", "4.2", S, "/home/claude/out/v42"))
