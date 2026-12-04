import sys; sys.path.insert(0, "/home/claude/build")
from video_core import build, rows_html, F, grid

def main(left, right=""):
    return f'<div class="main"><div class="left">{left}</div><div class="right">{right}</div></div>'
def center(h):
    return f'<div class="center">{h}</div>'

FORM = 'y − <span class="c-b">y<sub>1</sub></span> = <span class="c-m">m</span>(x − <span class="c-o">x<sub>1</sub></span>)'
S = []
S.append(("Welcome!", [
    (center('<div class="big">4.4 Point-Slope Form</div><div style="font-size:50px;color:#555">Know <b class="c-m">one slope</b> + <b class="c-b">one point</b> → write the line!</div>'),
     "Hello everyone, and welcome. Today we learn point slope form. It is a very useful tool. If you know the slope of a line, and just one point on the line, you can write the equation of the whole line. Let us go slowly, step by step."),
]))
S.append(("The formula", [
    (center(f'<div class="big">{FORM}</div>'), "Here is the point slope form. y minus y one equals m times, x minus x one. It looks scary, but it only has three parts to fill in."),
    (center(f'<div class="big">{FORM}</div><div class="card" style="font-size:46px;line-height:1.7;text-align:left"><span class="c-m">m</span> = the slope (rate: <i>per, each, every</i>)<br>'
            f'(<span class="c-o">x<sub>1</sub></span>, <span class="c-b">y<sub>1</sub></span>) = one point we know</div>'),
     "m is the slope. In a word problem, the slope is the rate. Look for words like per, each, or every. And x one, y one, is one point that we already know. We put x one and y one in the boxes, and m in front of the bracket. The x and y with no numbers stay as letters."),
]))
L = ['Slope <span class="c-m">3</span>, point (<span class="c-o">2</span>, <span class="c-b">12</span>)',
     '<span class="step">1</span>m = <span class="c-m">3</span>, x<sub>1</sub> = <span class="c-o">2</span>, y<sub>1</sub> = <span class="c-b">12</span>',
     '<span class="step">2</span>y − <span class="c-b">12</span> = <span class="c-m">3</span>(x − <span class="c-o">2</span>)',
     '<span class="step">3</span>y − 12 = 3x − 6 &nbsp;<span style="font-size:34px;color:#666">(distribute)</span>',
     '<span class="step">4</span>y = 3x + 6 &nbsp;<span style="font-size:34px;color:#666">(add 12)</span>']
says = ["Example one. A line has slope three, and passes through the point two comma twelve.",
        "Step one. Name the parts. m is three. x one is two. y one is twelve.",
        "Step two. Put them into the formula. y minus twelve equals three times, x minus two. That is the point slope form. Done!",
        "Step three. If we want slope intercept form, we open the bracket. Three times x is three x. Three times negative two is negative six. So y minus twelve equals three x minus six.",
        "Step four. Add twelve to both sides. Negative six plus twelve is six. So y equals three x plus six. The slope is three and the line crosses the y axis at six."]
G = [[], [("pt", 2, 12, "#E65100", "(2, 12)", "r")], [("pt", 2, 12, "#E65100", "(2, 12)", "r")],
     [("pt", 2, 12, "#E65100", "(2, 12)", "r")],
     [("line", 3, 6, "#2E7D32", 5), ("pt", 2, 12, "#E65100", "(2, 12)", "r"), ("pt", 0, 6, "#1565C0", "(0, 6)", "lr")]]
S.append(("Example 1: slope and a point", [(main(rows_html(L, i + 1), grid(-2, 5, -2, 16, G[i], w=640, h=700, ystep=2, font=24)), says[i]) for i in range(5)]))
L = ['Sara saves <b>AED 50 each week</b>.<br>After <b>4 weeks</b> she has <b>AED 350</b>.',
     '<span class="step">1</span>Slope: <span class="c-m">m = 50</span> ("each week")',
     '<span class="step">2</span>Point: (<span class="c-o">4</span>, <span class="c-b">350</span>)',
     '<span class="step">3</span>y − <span class="c-b">350</span> = <span class="c-m">50</span>(x − <span class="c-o">4</span>)',
     '<span class="step">4</span>y − 350 = 50x − 200<br>y = 50x + 150',
     'At the start (x = 0) Sara had <b class="c-g">AED 150</b>']
says = ["Now a real life problem. Sara saves fifty dirhams each week. After four weeks, she has three hundred and fifty dirhams. Let us write an equation.",
        "Step one. Find the slope. The word each tells us the rate. Fifty dirhams each week. So m is fifty.",
        "Step two. Find a point. After four weeks, she has three hundred and fifty. So x is four and y is three hundred and fifty. The point is four comma three hundred and fifty.",
        "Step three. Fill in the formula. y minus three hundred and fifty equals fifty times, x minus four.",
        "Step four. Simplify. Fifty times x is fifty x. Fifty times negative four is negative two hundred. Add three hundred and fifty to both sides. y equals fifty x plus one hundred and fifty.",
        "And look what the one hundred and fifty means. When x is zero, at the very start, Sara already had one hundred and fifty dirhams in her savings. The equation tells a story!"]
g = lambda it: grid(0, 8, 0, 600, it, w=700, h=640, xstep=1, ystep=100, font=22, xname="x", yname="y", axis_titles=("Weeks", "Savings (AED)"))
G = [[], [], [("pt", 4, 350, "#E65100", "(4, 350)", "ul")], [("pt", 4, 350, "#E65100", "(4, 350)", "ul")],
     [("line", 50, 150, "#2E7D32", 5, 0, 8), ("pt", 4, 350, "#E65100", "(4, 350)", "ul")],
     [("line", 50, 150, "#2E7D32", 5, 0, 8), ("pt", 4, 350, "#E65100", "(4, 350)", "ul"), ("pt", 0, 150, "#1565C0", "(0, 150)", "r")]]
S.append(("Example 2: Sara's savings", [(main(rows_html(L, i + 1), g(G[i])), says[i]) for i in range(6)]))
L = ['A water tank: after <b>2 min</b> → <b>70 L</b>, after <b>5 min</b> → <b>40 L</b>',
     f'<span class="step">1</span>m = {F("40 − 70","5 − 2")} = {F("−30","3")} = <span class="c-m">−10</span>',
     '<span class="step">2</span>y − <span class="c-b">70</span> = <span class="c-m">−10</span>(x − <span class="c-o">2</span>)',
     '<span class="step">3</span>y − 70 = −10x + 20 → y = −10x + 90',
     '<span class="step">4</span>Empty: 0 = −10x + 90 → <b class="c-g">x = 9 min</b>']
says = ["Example three. Sometimes we get two points and no slope. A water tank is draining. After two minutes, it has seventy litres. After five minutes, it has forty litres. Our two points are two comma seventy, and five comma forty.",
        "Step one. Find the slope. Slope is the change in y over the change in x. Forty minus seventy is negative thirty. Five minus two is three. Negative thirty over three is negative ten. The tank loses ten litres every minute.",
        "Step two. Choose one point. Let us use two comma seventy. y minus seventy equals negative ten times, x minus two.",
        "Step three. Simplify. Negative ten times x is negative ten x. Negative ten times negative two is positive twenty. Add seventy. y equals negative ten x plus ninety. The tank started with ninety litres.",
        "Step four. When is the tank empty? When y is zero. Zero equals negative ten x plus ninety. So ten x equals ninety, and x equals nine. The tank is empty after nine minutes."]
g = lambda it: grid(0, 10, 0, 100, it, w=700, h=640, xstep=1, ystep=10, font=22, xname="x", yname="y", axis_titles=("Minutes", "Water (L)"))
P = [("pt", 2, 70, "#E65100", "(2, 70)", "r"), ("pt", 5, 40, "#7030A0", "(5, 40)", "r")]
G = [P, P + [("arrow", 2, 70, 2, 40, "#C2185B", "−30", "left"), ("arrow", 2, 40, 5, 40, "#E65100", "3", "below")], P,
     [("line", -10, 90, "#2E7D32", 5, 0, 9)] + P + [("pt", 0, 90, "#1565C0", "(0, 90)", "r")],
     [("line", -10, 90, "#2E7D32", 5, 0, 9)] + P + [("pt", 9, 0, "#2E7D32", "(9, 0)", "ur")]]
S.append(("Example 3: two points", [(main(rows_html(L, i + 1), g(G[i])), says[i]) for i in range(5)]))
summ = ('<div class="card" style="font-size:46px;line-height:1.7;text-align:left">'
        f'<div style="text-align:center;font-size:60px;margin-bottom:10px">{FORM}</div>'
        '<span class="step">1</span>Find the slope <span class="c-m">m</span> (rate, or ' + F("change in y", "change in x") + ')<br>'
        '<span class="step">2</span>Find one point (<span class="c-o">x<sub>1</sub></span>, <span class="c-b">y<sub>1</sub></span>)<br>'
        '<span class="step">3</span>Substitute, then simplify to y = mx + b</div>')
S.append(("Remember", [(center(summ), "Let us remember the three steps. One. Find the slope m. It is the rate, or change in y over change in x. Two. Find one point, x one and y one. Three. Put them into y minus y one equals m times x minus x one. Then simplify to slope intercept form if you need to. Excellent work today. Now you are ready to try it yourself!")]))

if __name__ == "__main__":
    print(build("4.4 Point-Slope Form - Video Explanation.mp4", "4.4", S, "/home/claude/out/v44"))
