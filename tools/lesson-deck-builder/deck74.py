"""Make 7.4 Solve Systems by Elimination from the 7.3 deck: same slides, timers, animations and look; new content."""
import copy, re, subprocess, segno
from pptx import Presentation

SRC = '/home/claude/out/7.3_Solve_Systems_by_Substitution_AIS.pptx'
OUT = '/home/claude/out/7.4_Solve_Systems_by_Elimination_AIS.pptx'
VIDEO = '/home/claude/vid74/7.4_Elimination_Video.mp4'
SITE = 'https://aamermath-ai.github.io/ais-sat/worksheets/'

RUNS = {  # run-level replacements on every slide (footers, LO boxes)
    'system of equations, substitute, solution, ordered pair': 'system of equations, elimination, coefficient, add, subtract',
    'I can solve systems of equations by substitution.': 'I can solve systems of equations by elimination.',
}

T = {
1: {19: '7.4 Solve Systems by Elimination',
    20: 'Grade 8  •  I can solve a system of two equations by adding or subtracting them to remove one variable.',
    21: 'System', 22: '2x + 5y = 3\n4x − 5y = 21',
    24: 'Add', 25: '+5y and −5y cancel:\n6x = 24',
    27: 'Solution', 28: 'x = 4,  y = −1\n(4, −1)',
    29: 'Big question: ¦How can we make one variable DISAPPEAR so only one is left to solve?'},
2: {30: "Write today's date + 7.4"},
3: {20: 'I can ¦solve a system of linear equations by elimination and check my solution.',
    21: 'In simple words: ¦I add or subtract the two equations so one letter cancels, solve for the other letter, then find the point (x, y) that works in BOTH equations.',
    22: 'Standard CCSS 8.EE.C.8.b: ¦Solve systems of two linear equations in two variables algebraically, and estimate solutions by graphing the equations. Solve simple cases by inspection.',
    23: 'Essential Question: ¦How can adding or subtracting two equations help me solve a system?'},
4: {21: 'I can tell when to ADD (opposite coefficients) and when to SUBTRACT (same coefficients).',
    23: 'I can line up like terms and eliminate one variable.',
    25: 'I can solve a system of equations by elimination and check my solution.',
    27: 'I can solve a system by elimination AND explain my steps to others.'},
6: {21: 'Language Objective: ¦Explain how a variable is eliminated by adding or subtracting the two equations.',
    27: '+  −', 28: 'add or subtract',
    33: 'The ___ terms are opposite / the same, so I ___ .',
    35: 'The variable ___ is eliminated.',
    37: 'Then I solve and get ___ = ___.',
    39: 'The solution is ( __ , __ ) because it makes both equations true.'},
7: {141: 'Combine like terms ¦in A and B. Solve the equation in C.',
    143: '2x + 3y + 3x − 2y', 144: '5x + y',
    146: '−5a + 3 − b + 5a', 147: '3 − b',
    149: '2x + 4 = −x + 7', 150: '3x = 3  →  x = 1'},
8: {321: '1. Which variable is eliminated when you ADD these equations?   3x + 2y = 10   and   5x − 2y = 6',
    322: 'A. x\nB. y\nC. both x and y\nD. no variable',
    323: '✓ B.  +2y and −2y are opposites → 2y + (−2y) = 0,  so 8x = 16, x = 2',
    324: '2. System: 4x + y = 11  and  4x − 3y = −1. What do you get when you SUBTRACT the equations?',
    325: 'A. 4y = 12\nB. −2y = 10\nC. 8x = 10\nD. 4y = 10',
    326: '✓ A.  4x − 4x = 0,  y − (−3y) = 4y,  11 − (−1) = 12 → y = 3, x = 2'},
9: {20: 'Solve and check:\n5(x + 4) − 5x = −2x + 4',
    21: 'Distribute', 22: '5x + 20 − 5x = −2x + 4',
    23: 'Combine like terms', 24: '20 = −2x + 4',
    25: 'Subtract 4, divide by −2', 26: 'x = −8',
    27: 'Check', 28: '5(−8 + 4) − 5(−8) = 20   and   −2(−8) + 4 = 20  ✓',
    29: '🔗 Today: see how 5x − 5x = 0? The x terms cancel. That is the idea of elimination!'},
10: {20: 'Why is elimination useful?',
     21: 'Dubai Metro day trip\n3 adult + 2 child tickets = AED 26  →  3a + 2c = 26\n3 adult + 4 child tickets = AED 34  →  3a + 4c = 34\nHow much is each ticket?',
     22: 'Subtract: 2c = 8 → child AED 4, then 3a = 18 → adult AED 6',
     23: '🧾 ¦Shop manager: ¦finds prices from receipts',
     24: '🚇 ¦Transport planner: ¦sets ticket prices',
     25: '📊 ¦Accountant: ¦compares costs and totals'},
11: {21: 'Line up like terms (x under x, y under y, = under =)',
     23: 'Opposite coefficients → ADD.   Same coefficients → SUBTRACT',
     25: 'Solve the one-variable equation',
     27: 'Substitute back to find the other variable',
     29: 'Check in BOTH equations ✓',
     30: 'Opposite coefficients\n+3y and −3y → ADD\n3y + (−3y) = 0',
     31: 'Same coefficients\n8x and 8x → SUBTRACT\n8x − 8x = 0',
     32: 'Explore it: ¦desmos.com/calculator  – type both equations and see where the lines cross'},
12: {13: 'Explore: Watch & Learn (3 min 56 s)'},
13: {21: 'Solve by elimination:\n2x + 5y = 3\n4x − 5y = 21',
     22: '+5y and −5y are opposite → ADD the equations',
     24: '6x + 0 = 24',
     25: 'Divide both sides by 6',
     27: 'x = 4',
     28: 'Substitute x = 4 into 2x + 5y = 3',
     30: '8 + 5y = 3  →  y = −1',
     31: 'Check: 4(4) − 5(−1) = 16 + 5 = 21 ✓',
     32: '(4, −1)'},
14: {21: 'Solve by elimination:\n8x + 2y = 12\n8x + 4y = 16',
     22: '8x and 8x are the same → SUBTRACT',
     24: '0 − 2y = −4',
     25: 'Divide both sides by −2',
     27: 'y = 2',
     28: 'Substitute y = 2 into 8x + 2y = 12',
     30: '8x + 4 = 12 → 8x = 8',
     31: 'Divide both sides by 8',
     33: 'x = 1',
     34: 'Check: 8(1) + 4(2) = 8 + 8 = 16 ✓',
     35: '(1, 2)'},
15: {21: '1. Solve the system by elimination.',
     22: '4x − y = −8\n7x + y = −14',
     23: '−y and +y → ADD:  11x = −22',
     24: 'x = −2',
     25: '4(−2) − y = −8 → y = 0',
     26: '(−2, 0)',
     27: '2. Solve the system by elimination.',
     28: '−6x + 5y = 26\n−6x + 2y = 14',
     29: '−6x and −6x → SUBTRACT:  3y = 12',
     30: 'y = 4',
     31: '−6x + 2(4) = 14 → −6x = 6 → x = −1',
     32: '(−1, 4)'},
16: {21: 'Omar solved  8x − y = −10  and  6x − y = 4  by subtracting:\n    8x − y = −10\n−6x + y = 4\n    2x + 0 = −6   ✗\nFind the mistake and correct it.',
     22: 'He changed the signs on the left but NOT on the right. It must be −4:  2x = −14 → x = −7, y = −46.',
     23: 'Quick check: add or subtract?',
     24: '3x + 2y = 10\n5x − 2y = 6',
     25: '+2y and −2y → ADD\n8x = 16 → x = 2',
     26: '7x + 3y = 23\n2x + 3y = 13',
     27: '3y and 3y → SUBTRACT\n5x = 10 → x = 2'},
17: {201: 'Solve by elimination:\nx + y = −10\n5x + y = −2',
     202: 'y and y are the same → SUBTRACT',
     203: '−4x = −8  →  x = 2',
     204: '2 + y = −10  →  y = −12',
     205: 'Solution: (2, −12)',
     206: 'Explain it! \nI ______ the equations because ______ .   So the solution is ( __ , __ ).'},
18: {322: 'Work with your team. Solve each system by elimination. Pick your level – then TRY TO LEVEL UP!',
     324: 'x − 5y = 10\n2x + 5y = 5', 325: '(5, −1)',
     327: '4x + 10y = 2\n−4x + 8y = 16', 328: '(−2, 1)',
     330: '8x + y = −16\n−3x + y = −5\nAdd or subtract?', 331: 'SUBTRACT → (−1, −8)'},
19: {21: '⚽ At a football match in Al Ain, Saeed buys 6 shirts and 2 flags for AED 114. Later he returns 4 shirts and 2 flags and gets AED 84 back. Let s = price of a shirt and f = price of a flag.',
     22: '6s + 2f = 114\n4s + 2f = 84',
     23: 'With your partner: find the price of one shirt and one flag.',
     24: '💡 Hint: ¦2f and 2f are the same → SUBTRACT the equations',
     25: '2s = 30 → s = 15;   6(15) + 2f = 114 → 2f = 24 → f = 12',
     26: 'A shirt costs AED 15 and a flag costs AED 12.  Check: 4(15) + 2(12) = 84 ✓'},
20: {322: 'Work on your own. Solve each system by elimination. Show every step.',
     324: 'x + y = 9\nx − y = 3', 325: '(6, 3)',
     327: '−x + 4y = 15\n3x + 4y = 3', 328: '(−3, 3)',
     330: '−3x − 7y = 8\n3x − 2y = −44', 331: '(−12, 4)'},
21: {21: '🍹 At a juice shop in Sharjah, 2 mango juices and 3 orange juices cost AED 31. 2 mango juices and 1 orange juice cost AED 21. How much is each juice?',
     22: 'Let m = mango juice, o = orange juice\n2m + 3o = 31\n2m + o = 21',
     23: '💡 Hint: ¦2m and 2m are the same → subtract the equations',
     24: '2o = 10 → o = 5;   2m + 5 = 21 → m = 8',
     25: 'Mango AED 8, orange AED 5.  Check: 16 + 15 = AED 31 ✓'},
22: {201: 'Solve each system by elimination. Write your answer as an ordered pair.',
     203: 'x + y = 8\nx − y = 2', 204: '(5, 3)',
     206: '3x − y = 2\n3x − 2y = 10', 207: '(−2, −8)',
     209: '2x + 3y = 7\n−2x + y = 5', 210: '(−1, 3)'},
24: {27: 'I got it! I can solve by elimination',
     30: 'Almost! I can tell when to add or subtract',
     33: 'I can check a solution – I need more help',
     35: '☐ Group A – Khan Academy practice',
     36: '☐ Group B – Omega Practice worksheet',
     37: '☐ Group C – Omega Challenge worksheet'},
}
TABLE5 = [['Term', 'Simple meaning', 'Example'],
          ['Elimination', 'Remove (cancel) one variable by adding or subtracting the equations', '+5y and −5y → 0'],
          ['Coefficient', 'The number in front of a variable', '4x → coefficient 4'],
          ['Opposite coefficients', 'Same number, different signs → ADD', '3y and −3y'],
          ['Same coefficients', 'Same number, same sign → SUBTRACT', '8x and 8x'],
          ['Solution of a system', 'The ordered pair (x, y) that makes BOTH equations true', '(4, −1)']]
LINKS = {
    'https://www.geogebra.org/m/SmrfHBR8#material/avS24XdX': 'https://www.desmos.com/calculator',
    'khanacademy': 'https://www.khanacademy.org/math/algebra/x2f8bb11595b61c86:systems-of-equations/x2f8bb11595b61c86:solving-systems-elimination/e/systems_of_equations_with_elimination_0.5',
    'thatquiz': SITE + 'g8-math-7-4-group-b-practice.html',
    'quizizz': SITE + 'g8-math-7-4-group-c-challenge.html',
    'g8-math-7-3': None,  # handled on the QR slide
}


def set_tf(tf, text):
    """Lines become paragraphs; '¦' splits a line into runs that reuse the original runs' formatting in order."""
    lines = text.split('\n')
    paras = list(tf.paragraphs)
    while len(paras) < len(lines):
        new = copy.deepcopy(paras[-1]._p); paras[-1]._p.addnext(new)
        paras = list(tf.paragraphs)
    for p in paras[len(lines):]:
        p._p.getparent().remove(p._p)
    for p, line in zip(tf.paragraphs, lines):
        parts = line.split('¦')
        runs = p.runs
        if not runs:
            p.add_run().text = line.replace('¦', ''); continue
        while len(p.runs) < len(parts):
            p.runs[-1]._r.addnext(copy.deepcopy(p.runs[-1]._r))
        runs = p.runs
        for r, t in zip(runs, parts):
            r.text = t
        for r in runs[len(parts):]:
            r._r.getparent().remove(r._r)


def main():
    prs = Presentation(SRC)
    slides = list(prs.slides)
    for n, s in enumerate(slides, 1):
        for sh in s.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        for a, b in RUNS.items():
                            if a in r.text:
                                r.text = r.text.replace(a, b)
        want = T.get(n, {})
        done = set()
        for sh in s.shapes:
            if sh.shape_id in want:
                set_tf(sh.text_frame, want[sh.shape_id]); done.add(sh.shape_id)
        assert done == set(want), (n, set(want) - done)
        # external links (runs and shapes)
        for rel in s.part.rels.values():
            if rel.is_external:
                for k, v in LINKS.items():
                    if k in rel.target_ref and v:
                        rel._target = v; rel.__dict__.pop('target_ref', None)
    # vocabulary table
    tbl = next(sh for sh in slides[4].shapes if sh.has_table).table
    for r, row in enumerate(TABLE5):
        for c, txt in enumerate(row):
            set_tf(tbl.cell(r, c).text_frame, txt)
    # video + poster on Watch & Learn
    s12 = slides[11]
    for rel in s12.part.rels.values():
        if rel.reltype.endswith('/video') or rel.reltype.endswith('/media'):
            rel.target_part._blob = open(VIDEO, 'rb').read()
    vid = next(sh for sh in s12.shapes if sh.shape_type == 16)
    rid = vid._element.xpath('.//a:blip/@r:embed')[0]
    poster = s12.part.related_part(rid)
    ext = 'png' if 'png' in poster.content_type else 'jpg'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '3', '-i', VIDEO, '-frames:v', '1', '-vf', 'scale=1280:-1', f'/tmp/poster.{ext}'], check=True)
    poster._blob = open(f'/tmp/poster.{ext}', 'rb').read()
    # Differentiated Task QR codes
    s23 = slides[22]
    for sh in s23.shapes:
        if sh.shape_type == 13 and sh.click_action.hyperlink.address and 'g8-math-7-3' in sh.click_action.hyperlink.address:
            url = sh.click_action.hyperlink.address.replace('g8-math-7-3', 'g8-math-7-4')
            png = '/tmp/qr-' + url.rsplit('/', 1)[1].replace('.html', '.png')
            segno.make(url, error='m').save(png, scale=12, border=2, dark='#002060')
            rid = sh._element.xpath('.//a:blip/@r:embed')[0]
            s23.part.related_part(rid)._blob = open(png, 'rb').read()
            sh.click_action.hyperlink.address = url
    prs.save(OUT)
    # nothing about substitution left?
    p2 = Presentation(OUT); left = []
    for n, s in enumerate(p2.slides, 1):
        for sh in s.shapes:
            if sh.has_text_frame and re.search(r'ubstitution|7\.3', sh.text_frame.text):
                left.append((n, sh.shape_id, sh.text_frame.text[:60]))
        for rel in s.part.rels.values():
            if rel.is_external and ('7-3' in rel.target_ref or 'substitution' in rel.target_ref):
                left.append((n, 'link', rel.target_ref))
    print('saved', OUT, '| leftovers:', left)


main()
