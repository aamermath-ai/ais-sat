import sys; sys.path.insert(0, "/home/claude/build")
import video_core
from video_core import build, rows_html
video_core.BRAND = "Grade 8 Maths"

def main(left, right=""):
    return f'<div class="main"><div class="left">{left}</div><div class="right">{right}</div></div>'
def center(h):
    return f'<div class="center">{h}</div>'
def work(lines, op=None, res=None, hi=None):
    """column working: lines = [(x, y, c)], op '+' or '−', res=(x, y, c) strings; hi = 'x' or 'y' to cross out"""
    st = 'font-size:56px;padding:6px 18px;text-align:right'
    rows = ""
    for i, (x, y, c) in enumerate(lines):
        sign = f'<td style="{st};color:#C2185B;font-weight:800">{op if (op and i == 1) else ""}</td>'
        hx = ' class="c-r"' if hi == 'x' else ''
        hy = ' class="c-r"' if hi == 'y' else ''
        rows += f'<tr>{sign}<td style="{st}"><span{hx}>{x}</span></td><td style="{st}"><span{hy}>{y}</span></td><td style="{st}">=</td><td style="{st}">{c}</td></tr>'
    if res:
        x, y, c = res
        rows += (f'<tr><td></td><td colspan="4" style="border-top:5px solid #1d2433;padding:0"></td></tr>'
                 f'<tr><td></td><td style="{st}" class="c-m">{x}</td><td style="{st}" class="c-m">{y}</td><td style="{st}">=</td><td style="{st}" class="c-m">{c}</td></tr>')
    return f'<div class="card"><table style="border-collapse:collapse;font-weight:700">{rows}</table></div>'

S = []
S.append(("Welcome!", [
    (center('<div class="big">7.4 Solve Systems by Elimination</div><div style="font-size:50px;color:#555">Make one variable <b class="c-r">disappear</b>!</div>'
            '<div class="card" style="font-size:56px;font-weight:700">+5y &nbsp;and&nbsp; −5y &nbsp;→&nbsp; <span class="c-m">0</span></div>'),
     "Hello everyone, and welcome. Today we will solve systems of equations by elimination. Eliminate means remove, or make disappear. We add or subtract the two equations, so that one letter cancels out. Then only one letter is left, and we already know how to solve that."),
]))
rows = ['<b>Opposite</b> coefficients: <span class="c-b">+3y</span> and <span class="c-b">−3y</span> → <span class="c-g">ADD</span>',
        '<b>Same</b> coefficients: <span class="c-b">8x</span> and <span class="c-b">8x</span> → <span class="c-o">SUBTRACT</span>']
says = ["First, look at the numbers in front of the letters. These numbers are called coefficients. If the same letter has opposite numbers, like plus three y and minus three y, we add the equations. Three y plus negative three y is zero. The y is gone.",
        "If the same letter has the same number, like eight x and eight x, we subtract the equations. Eight x minus eight x is zero. The x is gone."]
S.append(("Add or subtract?", [(main(rows_html(rows, i + 1),
    '<div class="card" style="font-size:46px;line-height:1.7;text-align:center"><b>Opposite → ADD</b><br>3y + (−3y) = 0<br><b>Same → SUBTRACT</b><br>8x − 8x = 0</div>'), says[i]) for i in range(2)]))

E1 = [('2x', '+ 5y', '3'), ('4x', '− 5y', '21')]
L = ['2x + 5y = 3 &nbsp;and&nbsp; 4x − 5y = 21',
     '<span class="step">1</span><span class="c-b">+5y</span> and <span class="c-b">−5y</span> are opposite → <span class="c-g">ADD</span>',
     '<span class="step">2</span>6x = 24 → <b class="c-m">x = 4</b>',
     '<span class="step">3</span>2(4) + 5y = 3 → 5y = −5 → <b class="c-m">y = −1</b>',
     '<span class="step">4</span>Check: 4(4) − 5(−1) = 21 <span class="ok">✔</span> &nbsp; <b>(4, −1)</b>']
R = [work(E1), work(E1, '+', None, 'y'), work(E1, '+', ('6x', '+ 0', '24'), 'y'),
     '<div class="card" style="font-size:52px;line-height:1.6;text-align:center">2x + 5y = 3<br>2(<span class="c-m">4</span>) + 5y = 3<br>8 + 5y = 3<br>5y = −5<br><b class="c-m">y = −1</b></div>',
     '<div class="card" style="font-size:60px;text-align:center"><b>Solution</b><br><span class="c-m" style="font-size:90px;font-weight:800">(4, −1)</span></div>']
says = ["Example one. Two x plus five y equals three. And four x minus five y equals twenty one. First, line them up. x under x, y under y, and the equals signs in a line.",
        "Now look at the y terms. Plus five y and minus five y. They are opposites. So we add the two equations.",
        "Add each column. Two x plus four x is six x. Five y plus negative five y is zero. Three plus twenty one is twenty four. So six x equals twenty four. Divide both sides by six. x equals four.",
        "Now put x equals four back into the first equation. Two times four is eight. Eight plus five y equals three. Subtract eight from both sides. Five y equals negative five. Divide by five. y equals negative one.",
        "Always check in the other equation. Four times four, minus five times negative one. Sixteen plus five is twenty one. It works! The solution is the point four, negative one."]
S.append(("Example 1: ADD", [(main(rows_html(L, i + 1), R[i]), says[i]) for i in range(5)]))

E2 = [('8x', '+ 2y', '12'), ('8x', '+ 4y', '16')]
L = ['8x + 2y = 12 &nbsp;and&nbsp; 8x + 4y = 16',
     '<span class="step">1</span><span class="c-b">8x</span> and <span class="c-b">8x</span> are the same → <span class="c-o">SUBTRACT</span>',
     '<span class="step">2</span>−2y = −4 → <b class="c-m">y = 2</b>',
     '<span class="step">3</span>8x + 2(2) = 12 → 8x = 8 → <b class="c-m">x = 1</b>',
     '<span class="step">4</span>Check: 8(1) + 4(2) = 16 <span class="ok">✔</span> &nbsp; <b>(1, 2)</b>']
R = [work(E2), work(E2, '−', None, 'x'), work(E2, '−', ('0', '− 2y', '−4'), 'x'),
     '<div class="card" style="font-size:52px;line-height:1.6;text-align:center">8x + 2y = 12<br>8x + 2(<span class="c-m">2</span>) = 12<br>8x + 4 = 12<br>8x = 8<br><b class="c-m">x = 1</b></div>',
     '<div class="card" style="font-size:60px;text-align:center"><b>Solution</b><br><span class="c-m" style="font-size:90px;font-weight:800">(1, 2)</span></div>']
says = ["Example two. Eight x plus two y equals twelve. And eight x plus four y equals sixteen. Line them up again.",
        "Look at the x terms. Eight x and eight x. They are the same. So this time we subtract the second equation from the first.",
        "Subtract each column. Eight x minus eight x is zero. Two y minus four y is negative two y. Twelve minus sixteen is negative four. So negative two y equals negative four. Divide by negative two. y equals two.",
        "Put y equals two back into the first equation. Two times two is four. Eight x plus four equals twelve. Subtract four. Eight x equals eight. So x equals one.",
        "Check in the second equation. Eight times one, plus four times two. Eight plus eight is sixteen. Correct! The solution is the point one, two."]
S.append(("Example 2: SUBTRACT", [(main(rows_html(L, i + 1), R[i]), says[i]) for i in range(5)]))

steps = ['<span class="step">1</span>Line up like terms',
         '<span class="step">2</span>Opposite → ADD &nbsp;·&nbsp; Same → SUBTRACT',
         '<span class="step">3</span>Solve for the letter that is left',
         '<span class="step">4</span>Substitute back to find the other letter',
         '<span class="step">5</span>Check in BOTH equations <span class="ok">✔</span>']
S.append(("5 steps for elimination", [
    (main(rows_html(steps, 5), '<div class="card" style="font-size:46px;text-align:center;line-height:1.6">Your turn!<br>x + y = 8<br>x − y = 2<br><span style="color:#777;font-size:38px">Pause the video and try.</span></div>'),
     "So here are the five steps. One. Line up like terms. Two. If the numbers are opposite, add. If they are the same, subtract. Three. Solve for the letter that is left. Four. Put it back in to find the other letter. Five. Check in both equations. Now it is your turn. Try x plus y equals eight, and x minus y equals two. Pause the video and try it in your notebook."),
    (center('<div class="big"><span class="c-m">(5, 3)</span></div><div class="card" style="font-size:50px;line-height:1.6">+y and −y → ADD<br>2x = 10 → x = 5<br>5 + y = 8 → y = 3</div>'),
     "Did you get it? Plus y and minus y are opposites, so we add. Two x equals ten, so x equals five. Then five plus y equals eight, so y equals three. The answer is five, three. Great work, everyone!"),
]))

if __name__ == "__main__":
    print(build("7.4_Elimination_Video.mp4", "7.4", S, "/home/claude/vid74"))
