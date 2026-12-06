"""7.4 Solve Systems by Elimination (Grade 8, 8.EE.C.8.b): differentiated-task worksheets (add/subtract only).
Grade 8 has no main 7.4 worksheet, so a Grade 8 base page is made from the 4.4 page first (same look and engine).
Run: python3 source/tools/differentiated/g8_7_4.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from diff_ws import make

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
LESSON = '7.4 Solve Systems by Elimination'
OLD = '4.4 Linear Models and Point-Slope Form'
BASE = '_g8-7-4-base.html'
RULE = '<b>Opposite</b> coefficients (+3y and −3y) → <b>ADD</b>. <b>Same</b> coefficients (8x and 8x) → <b>SUBTRACT</b>.'

GROUPS = [
dict(file='g8-math-7-4-group-a-reteach', id='g8-math-7-4-a', key='elim74-groupA',
 label='Group A: Reteach', short='Reteach', sub='Small steps. Read the hint if you are stuck.',
 parts=[('A', 'Add or subtract?', RULE),
        ('B', 'Add the equations', 'Add each column: x + x, y + y, number + number.'),
        ('C', 'Subtract the equations', 'Subtract each column. Be careful with the signs.'),
        ('D', 'Real life', 'Line up the equations. Same number → subtract.')],
 Q=r"""
 {p:'A',id:'a1',kind:'pick',opts:['ADD','SUBTRACT'],ans:'ADD',t:'<b>3x + 2y = 7</b> and <b>5x − 2y = 9</b>. Do you add or subtract?',d:{k:'card',rows:[['+2y and −2y','big'],['opposite numbers','l'],['opposite → ADD','sm']]},hint:'Look at +2y and −2y. Are they opposite or the same?',steps:['+2y and −2y are opposite','Opposite → ADD','2y + (−2y) = 0']},
 {p:'A',id:'a2',kind:'pick',opts:['ADD','SUBTRACT'],ans:'SUBTRACT',t:'<b>4x + y = 9</b> and <b>2x + y = 5</b>. Do you add or subtract?',d:{k:'card',rows:[['+y and +y','big'],['the same','l'],['same → SUBTRACT','sm']]},hint:'Look at the y terms. Are they the same?',steps:['+y and +y are the same','Same → SUBTRACT','y − y = 0']},
 {p:'A',id:'a3',kind:'pick',opts:['x','y','no letter'],ans:'x',t:'<b>x + 3y = 10</b> and <b>−x + y = 2</b>. You ADD them. Which letter is <b>eliminated</b>?',d:{k:'card',rows:[['x + (−x) = 0','big'],['3y + y = 4y','l'],['which one is 0?','sm']]},hint:'Add the x terms. Add the y terms. Which one makes 0?',steps:['x + (−x) = 0','x is eliminated','4y = 12 is left']},
 {p:'B',id:'b1',t:'<b>x + y = 8</b> and <b>x − y = 2</b>. Add the equations: 2x = <b>?</b>',ans:10,tol:.01,d:{k:'card',rows:[['  x + y = 8','l'],['+ x − y = 2','l'],['2x + 0 = ?','big']]},hint:'Add the numbers on the right: 8 + 2.',steps:['x + x = 2x','y + (−y) = 0','8 + 2 = 10, so 2x = 10']},
 {p:'B',id:'b2',t:'<b>2x = 10</b>. What is <b>x</b>?',ans:5,tol:.01,d:{k:'card',rows:[['2x = 10','big'],['divide by 2','l'],['x = ?','l']]},hint:'Divide both sides by 2.',steps:['2x = 10','x = 10 ÷ 2','x = 5']},
 {p:'B',id:'b3',t:'<b>x + y = 8</b> and <b>x = 5</b>. What is <b>y</b>?',ans:3,tol:.01,d:{k:'card',rows:[['x + y = 8','big'],['5 + y = 8','l'],['y = ?','l']]},hint:'Put 5 in place of x. Then subtract 5.',steps:['5 + y = 8','y = 8 − 5','y = 3 → solution (5, 3)']},
 {p:'C',id:'c1',t:'<b>3x + 2y = 12</b> and <b>3x + y = 9</b>. Subtract the equations. What is <b>y</b>?',ans:3,tol:.01,d:{k:'card',rows:[['  3x + 2y = 12','l'],['− (3x + y = 9)','l'],['0 + y = ?','big']]},hint:'3x − 3x = 0. 2y − y = y. 12 − 9 = ?',steps:['3x − 3x = 0','2y − y = y','12 − 9 = 3, so y = 3']},
 {p:'C',id:'c2',t:'<b>3x + y = 9</b> and <b>y = 3</b>. What is <b>x</b>?',ans:2,tol:.01,d:{k:'card',rows:[['3x + 3 = 9','big'],['subtract 3','l'],['3x = 6','l']]},hint:'Put 3 in place of y. Then solve 3x = 6.',steps:['3x + 3 = 9','3x = 6','x = 2 → solution (2, 3)']},
 {p:'C',id:'c3',kind:'pick',opts:['(2, 3)','(3, 2)','(2, 4)'],ans:'(2, 3)',t:'Solve <b>5x + 2y = 16</b> and <b>3x + 2y = 12</b>.',d:{k:'card',rows:[['2y and 2y → SUBTRACT','l'],['2x = 4','big'],['x first, then y','sm']]},hint:'Subtract: 5x − 3x = 2x and 16 − 12 = 4. Then find y.',steps:['2x = 4 → x = 2','3(2) + 2y = 12 → 2y = 6','y = 3 → (2, 3)']},
 {p:'D',id:'d1',t:'🍦 2 ice creams + 1 juice cost <b>AED 13</b>. 2 ice creams + 3 juices cost <b>AED 23</b>. How much is <b>one juice</b>?',unit:'AED',ans:5,tol:.01,d:{k:'card',rows:[['2i + 3j = 23','l'],['2i + j = 13','l'],['subtract → 2j = 10','big']]},hint:'2i and 2i are the same, so subtract. 23 − 13 = 10.',steps:['(2i + 3j) − (2i + j) = 2j','23 − 13 = 10','2j = 10 → one juice = AED 5']},
"""),
dict(file='g8-math-7-4-ell', id='g8-math-7-4-ell', key='elim74-ell',
 label='ELL: Words and pictures', short='ELL', sub='Short sentences, pictures and key words. Use the word bank.',
 parts=[('A', 'Key words', 'Word bank: <b>eliminate</b> = remove · <b>coefficient</b> = the number in front of a letter · <b>opposite</b> = +3 and −3 · <b>same</b> = 3 and 3.'),
        ('B', 'Read and solve', 'Step 1: add or subtract. Step 2: find one letter. Step 3: find the other letter.'),
        ('C', 'Real life', 'Read slowly. The same number → subtract.')],
 Q=r"""
 {p:'A',id:'a1',kind:'pick',opts:['remove','add','multiply'],ans:'remove',t:'<b>Eliminate</b> means ___ .',d:{k:'card',rows:[['+5y and −5y','big'],['+5y + (−5y) = 0','l'],['y is gone!','sm']]},hint:'The y is gone. It is removed.',steps:['Eliminate = remove']},
 {p:'A',id:'a2',kind:'pick',opts:['coefficient','variable','solution'],ans:'coefficient',t:'In <b>4x</b>, the number <b>4</b> is the ___ .',d:{k:'card',rows:[['4x','big'],['4 = coefficient','l'],['x = variable','l']]},hint:'The number in front of the letter.',steps:['4 is the coefficient','x is the variable']},
 {p:'A',id:'a3',kind:'pick',opts:['opposite','the same'],ans:'opposite',t:'<b>+3y</b> and <b>−3y</b> are ___ .',d:{k:'card',rows:[['+3y  and  −3y','big'],['plus and minus','l'],['same number 3','sm']]},hint:'One is plus, one is minus.',steps:['+3y and −3y are opposite']},
 {p:'A',id:'a4',kind:'pick',opts:['add','subtract'],ans:'add',t:'Opposite coefficients → we ___ the equations.',d:{k:'card',rows:[['Opposite → ADD','big'],['Same → SUBTRACT','l'],['3y + (−3y) = 0','sm']]},hint:'Look at the card.',steps:['Opposite → add']},
 {p:'B',id:'b1',t:'<b>x + y = 6</b> and <b>x − y = 2</b>. Add: 2x = 8. x = ?',ans:4,tol:.01,d:{k:'card',rows:[['x + y = 6','l'],['x − y = 2','l'],['2x = 8','big']]},hint:'8 ÷ 2 = ?',steps:['2x = 8','x = 4']},
 {p:'B',id:'b2',t:'<b>x + y = 6</b> and <b>x = 4</b>. y = ?',ans:2,tol:.01,d:{k:'card',rows:[['x + y = 6','big'],['4 + y = 6','l'],['y = ?','l']]},hint:'6 − 4 = ?',steps:['4 + y = 6','y = 2']},
 {p:'B',id:'b3',kind:'pick',opts:['(4, 2)','(2, 4)'],ans:'(4, 2)',t:'x = 4 and y = 2. Write the <b>ordered pair</b>.',d:{k:'plot',x0:0,x1:6,y0:0,y1:7,lines:[[[0,6],[6,0]],[[2,0],[6,4]]],pts:[[4,2,'(?, ?)']]},hint:'x comes first, then y.',steps:['(x, y) = (4, 2)']},
 {p:'C',id:'c1',kind:'pick',opts:['subtract','add'],ans:'subtract',t:'🍎 2 apples + 1 banana = AED 8. 2 apples + 3 bananas = AED 12. <b>2a</b> and <b>2a</b> are the same. We ___ .',d:{k:'card',rows:[['2a + 3b = 12','l'],['2a + b = 8','l'],['2a and 2a → ?','big']]},hint:'Same → ?',steps:['2a and 2a are the same','Same → subtract']},
 {p:'C',id:'c2',t:'🍌 Subtract: <b>2b = 4</b>. One banana costs ___ AED.',unit:'AED',ans:2,tol:.01,d:{k:'card',rows:[['2b = 4','big'],['4 ÷ 2 = ?','l']]},hint:'4 ÷ 2 = ?',steps:['2b = 4','b = 2 → one banana = AED 2']},
 {p:'C',id:'c3',t:'🍎 2 apples + 1 banana = AED 8, and a banana is AED 2. <b>2a + 2 = 8</b>. One apple costs ___ AED.',unit:'AED',ans:3,tol:.01,d:{k:'card',rows:[['2a + 2 = 8','big'],['2a = 6','l'],['a = ?','l']]},hint:'8 − 2 = 6. Then 6 ÷ 2.',steps:['2a = 6','a = 3 → one apple = AED 3']},
"""),
dict(file='g8-math-7-4-group-b-practice', id='g8-math-7-4-b', key='elim74-groupB',
 label='Group B: Practice', short='Practice', sub='On-level practice. Try first, then use the hint.',
 parts=[('A', 'Solve by adding', 'The coefficients are opposite. Add the equations.'),
        ('B', 'Solve by subtracting', 'The coefficients are the same. Subtract the equations. Watch the signs!'),
        ('C', 'Check', 'A solution must work in BOTH equations.'),
        ('D', 'Real life', 'Write two equations. Then add or subtract.')],
 Q=r"""
 {p:'A',id:'a1',kind:'pick',opts:['(3, 2)','(2, 3)','(3, −2)'],ans:'(3, 2)',t:'Solve <b>2x + 3y = 12</b> and <b>4x − 3y = 6</b>.',d:{k:'plot',x0:0,x1:6,y0:-2,y1:5,lines:[[[0,4],[6,0]],[[1.5,0],[4.5,4]]],pts:[[3,2,'?']]},hint:'+3y and −3y → add. 6x = 18.',steps:['6x = 18 → x = 3','2(3) + 3y = 12 → 3y = 6','y = 2 → (3, 2)']},
 {p:'A',id:'a2',t:'Solve <b>−x + 2y = 4</b> and <b>x + 5y = 17</b>. What is <b>x</b>?',ans:2,tol:.01,d:{k:'card',rows:[['−x and +x → ADD','l'],['7y = 21','big'],['y = 3, then x = ?','sm']]},hint:'Add: 7y = 21, so y = 3. Then −x + 6 = 4.',steps:['7y = 21 → y = 3','−x + 2(3) = 4 → −x = −2','x = 2']},
 {p:'A',id:'a3',t:'Solve <b>5x − 4y = 2</b> and <b>3x + 4y = 14</b>. What is <b>y</b>?',ans:2,tol:.01,d:{k:'card',rows:[['−4y and +4y → ADD','l'],['8x = 16','big'],['x = 2, then y = ?','sm']]},hint:'Add: 8x = 16. Then put x = 2 into 3x + 4y = 14.',steps:['8x = 16 → x = 2','3(2) + 4y = 14 → 4y = 8','y = 2']},
 {p:'B',id:'b1',kind:'pick',opts:['(2, 3)','(3, 2)','(2, −3)'],ans:'(2, 3)',t:'Solve <b>6x + 5y = 27</b> and <b>6x + 2y = 18</b>.',d:{k:'card',rows:[['6x and 6x → SUBTRACT','l'],['3y = 9','big'],['then find x','sm']]},hint:'Subtract: 5y − 2y = 3y and 27 − 18 = 9.',steps:['3y = 9 → y = 3','6x + 2(3) = 18 → 6x = 12','x = 2 → (2, 3)']},
 {p:'B',id:'b2',t:'Solve <b>2x − 3y = 0</b> and <b>5x − 3y = 9</b>. What is <b>x</b>?',ans:3,tol:.01,d:{k:'card',rows:[['−3y and −3y → SUBTRACT','l'],['(5x − 3y) − (2x − 3y)','l'],['3x = 9','big']]},hint:'Subtract the first equation from the second: −3y − (−3y) = 0.',steps:['5x − 2x = 3x','9 − 0 = 9','3x = 9 → x = 3 (and y = 2)']},
 {p:'B',id:'b3',t:'Solve <b>−4x + y = −5</b> and <b>−4x + 3y = 1</b>. What is <b>y</b>?',ans:3,tol:.01,d:{k:'card',rows:[['−4x and −4x → SUBTRACT','l'],['2y = 6','big'],['1 − (−5) = 6','sm']]},hint:'Subtract the first from the second: 3y − y = 2y and 1 − (−5) = 6.',steps:['2y = 6','y = 3','−4x + 3 = −5 → x = 2']},
 {p:'C',id:'c1',kind:'pick',opts:['Yes','No'],ans:'Yes',t:'Is <b>(3, 1)</b> a solution of <b>x + y = 4</b> and <b>x − y = 2</b>?',d:{k:'card',rows:[['3 + 1 = 4 ?','l'],['3 − 1 = 2 ?','l'],['both true?','big']]},hint:'Put x = 3 and y = 1 into both equations.',steps:['3 + 1 = 4 ✓','3 − 1 = 2 ✓','Yes']},
 {p:'C',id:'c2',kind:'pick',opts:['(3, 2)','(2, 3)','(3, 4)'],ans:'(3, 2)',t:'Solve <b>x + 2y = 7</b> and <b>3x − 2y = 5</b>, then check.',d:{k:'card',rows:[['+2y and −2y → ADD','l'],['4x = 12','big'],['check in both','sm']]},hint:'Add: 4x = 12. Then 3 + 2y = 7.',steps:['4x = 12 → x = 3','3 + 2y = 7 → y = 2','Check: 9 − 4 = 5 ✓']},
 {p:'D',id:'d1',t:'🎬 2 adult + 3 child cinema tickets cost <b>AED 120</b>. 2 adult + 1 child cost <b>AED 80</b>. How much is <b>one adult</b> ticket?',unit:'AED',ans:30,tol:.01,d:{k:'card',rows:[['2a + 3c = 120','l'],['2a + c = 80','l'],['subtract → 2c = 40','big']]},hint:'Subtract to find c. Then put c into 2a + c = 80.',steps:['2c = 40 → c = 20','2a + 20 = 80 → 2a = 60','a = AED 30']},
 {p:'D',id:'d2',t:'🔢 Two numbers add up to <b>25</b>. Their difference is <b>7</b>. What is the <b>larger</b> number?',ans:16,tol:.01,d:{k:'card',rows:[['x + y = 25','l'],['x − y = 7','l'],['ADD → 2x = 32','big']]},hint:'Add the equations: +y and −y cancel.',steps:['2x = 32 → x = 16','16 + y = 25 → y = 9','Larger number: 16']},
"""),
dict(file='g8-math-7-4-group-c-challenge', id='g8-math-7-4-c', key='elim74-groupC',
 label='Group C: Challenge', short='Challenge', sub='Think deeper. Explain your answer in your notebook too.',
 parts=[('A', 'Think deeper', 'Negative numbers, missing coefficients and harder checks.'),
        ('B', 'Find the error', 'Check the work. What went wrong?'),
        ('C', 'UAE real world', 'Name the variables. Write two equations. Add or subtract.')],
 Q=r"""
 {p:'A',id:'a1',t:'Solve <b>7x + 2y = 24</b> and <b>8x + 2y = 30</b>. What is <b>y</b>?',ans:-9,tol:.01,d:{k:'card',rows:[['2y and 2y → SUBTRACT','l'],['x = 6','big'],['then find y','sm']]},hint:'Subtract the first from the second: x = 6. Then 7(6) + 2y = 24.',steps:['(8x + 2y) − (7x + 2y) = x','30 − 24 = 6 → x = 6','42 + 2y = 24 → 2y = −18 → y = −9']},
 {p:'A',id:'a2',kind:'pick',opts:['(−2, 2)','(2, −2)','(−2, −2)'],ans:'(−2, 2)',t:'Solve <b>3x − 5y = −16</b> and <b>−3x + 2y = 10</b>.',d:{k:'card',rows:[['3x and −3x → ADD','l'],['−3y = −6','big'],['then find x','sm']]},hint:'Add: −5y + 2y = −3y and −16 + 10 = −6.',steps:['−3y = −6 → y = 2','3x − 10 = −16 → 3x = −6','x = −2 → (−2, 2)']},
 {p:'A',id:'a3',t:'<b>4x + ky = 10</b> and <b>2x − 6y = 3</b>. When you ADD them, y is eliminated. What is <b>k</b>?',ans:6,tol:.01,d:{k:'card',rows:[['ky + (−6y) = 0','big'],['opposite coefficients','l'],['k = ?','l']]},hint:'For y to cancel when you add, k must be the opposite of −6.',steps:['ky − 6y = 0','k = 6']},
 {p:'A',id:'a4',t:'Solve <b>−2x + 5y = 18</b> and <b>2x + 3y = 14</b>. What is <b>x</b>?',ans:1,tol:.01,d:{k:'card',rows:[['−2x and 2x → ADD','l'],['8y = 32','big'],['y = 4, then x = ?','sm']]},hint:'Add: 8y = 32. Then 2x + 12 = 14.',steps:['8y = 32 → y = 4','2x + 3(4) = 14 → 2x = 2','x = 1']},
 {p:'B',id:'b1',kind:'pick',opts:['Sara is right','Wrong: 2y and 2y are the same, so she must SUBTRACT: 2x = 2, x = 1','Wrong: she should add the y terms only'],ans:'Wrong: 2y and 2y are the same, so she must SUBTRACT: 2x = 2, x = 1',t:'Sara solves <b>5x + 2y = 9</b> and <b>3x + 2y = 7</b> by ADDING: 8x = 16, so x = 2. What is wrong?',d:{k:'card',rows:[['Sara: 8x + 4y = 16','l'],['“8x = 16” ✗ ?','big'],['Did y disappear?','sm']]},hint:'When she adds, 2y + 2y = 4y. Did y cancel?',steps:['Adding gives 8x + 4y = 16 (y is still there)','Same coefficients → subtract: 2x = 2 → x = 1','5 + 2y = 9 → y = 2 → (1, 2)']},
 {p:'B',id:'b2',kind:'pick',opts:['Ali is right','Wrong: −y − (−y) = 0, so 2x = 6 and x = 3','Wrong: he should add, 6x = 8'],ans:'Wrong: −y − (−y) = 0, so 2x = 6 and x = 3',t:'Ali subtracts <b>4x − y = 7</b> and <b>2x − y = 1</b> and writes <b>2x − 2y = 6</b>. What is wrong?',d:{k:'card',rows:[['Ali: 2x − 2y = 6','l'],['−y − (−y) = ?','big'],['minus a minus is plus','sm']]},hint:'−y − (−y) = −y + y.',steps:['−y − (−y) = −y + y = 0','2x = 6 → x = 3','2(3) − y = 1 → y = 5 → (3, 5)']},
 {p:'C',id:'c1',t:'💰 Ahmed and Khalid have <b>AED 80</b> together. Ahmed has <b>AED 20 more</b> than Khalid. How much does <b>Ahmed</b> have?',unit:'AED',ans:50,tol:.01,d:{k:'card',rows:[['a + k = 80','l'],['a − k = 20','l'],['ADD → 2a = 100','big']]},hint:'+k and −k are opposite, so add.',steps:['2a = 100','a = AED 50','k = 80 − 50 = AED 30']},
 {p:'C',id:'c2',t:'🎡 At Global Village, 3 adult + 2 child tickets cost <b>AED 105</b>. 3 adult + 5 child tickets cost <b>AED 150</b>. How much is <b>one adult</b> ticket?',unit:'AED',ans:25,tol:.01,d:{k:'card',rows:[['3a + 5c = 150','l'],['3a + 2c = 105','l'],['SUBTRACT → 3c = 45','big']]},hint:'Subtract to find c. Then 3a + 2c = 105.',steps:['3c = 45 → c = 15','3a + 30 = 105 → 3a = 75','a = AED 25']},
 {p:'C',id:'c3',t:'✈️ A plane flies at <b>600 km/h</b> with the wind and <b>500 km/h</b> against the wind. Let p = plane speed and w = wind speed. What is the <b>wind speed</b>?',unit:'km/h',ans:50,tol:.01,d:{k:'card',rows:[['p + w = 600','l'],['p − w = 500','l'],['SUBTRACT → 2w = 100','big']]},hint:'Subtract the equations: p − p = 0 and w − (−w) = 2w.',steps:['2w = 100 → w = 50 km/h','p + 50 = 600','p = 550 km/h']},
 {p:'C',id:'c4',t:'☕ 4 karak teas + 3 samosas cost <b>AED 24</b>. 2 karak teas + 3 samosas cost <b>AED 18</b>. How much is <b>one samosa</b>?',unit:'AED',ans:4,tol:.01,d:{k:'card',rows:[['4k + 3s = 24','l'],['2k + 3s = 18','l'],['SUBTRACT → 2k = 6','big']]},hint:'Subtract to find k first. Then put k into 2k + 3s = 18.',steps:['2k = 6 → k = 3','2(3) + 3s = 18 → 3s = 12','s = AED 4']},
"""),
]


def make_base():
    src = open(f'{REPO}/source/worksheets/g9-algebra-4-4-point-slope-form.html', encoding='utf-8').read()
    src = src.replace(OLD, LESSON)
    src = src.replace('worksheets.html#grade-9', 'worksheets.html#grade-8')
    src = src.replace("grade:'9'", "grade:'8'")
    src = re.sub(r'<div class="kick">.*?</div>', '<div class="kick">Grade 8 Mathematics · Module 7</div>', src, count=1)
    src = re.sub(r'\(LO, standards [^)]*\)', '(LO "I can solve systems of equations by elimination", standard 8.EE.C.8.b)', src, count=1)
    open(f'{REPO}/source/worksheets/{BASE}', 'w', encoding='utf-8').write(src)


def add_catalog():
    p = f'{REPO}/source/worksheets-catalog.js'
    s = open(p, encoding='utf-8').read()
    anchor = 'file:"worksheets/g8-math-7-3-group-c-challenge.html"}'
    assert s.count(anchor) == 1
    add = ''
    for g in GROUPS:
        if f'worksheets/{g["file"]}.html' in s:
            continue
        add += (f',\n        {{code:"7.4",ws:"{g["id"]}",title:"Solve Systems by Elimination – {g["label"]}",'
                f'sub:"Differentiated task · 10 questions with hints and worked steps",file:"worksheets/{g["file"]}.html"}}')
    open(p, 'w', encoding='utf-8').write(s.replace(anchor, anchor + add))


if __name__ == '__main__':
    make_base()
    try:
        make(REPO, BASE, LESSON, GROUPS)
    finally:
        os.remove(f'{REPO}/source/worksheets/{BASE}')
    add_catalog()
