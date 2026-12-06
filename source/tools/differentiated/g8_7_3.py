"""7.3 Solve Systems by Substitution (Grade 8, 8.EE.C.8.b): differentiated-task worksheets.
Grade 8 has no main 7.3 worksheet yet, so a Grade 8 base page is made from the 4.4 page first (same look and engine).
Run: python3 source/tools/differentiated/g8_7_3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from diff_ws import make

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
LESSON = '7.3 Solve Systems by Substitution'
OLD = '4.4 Linear Models and Point-Slope Form'
BASE = '_g8-7-3-base.html'

GROUPS = [
dict(file='g8-math-7-3-group-a-reteach', id='g8-math-7-3-a', key='subst73-groupA',
 label='Group A: Reteach', short='Reteach', sub='Small steps. Read the hint if you are stuck.',
 parts=[('A', 'Check a solution', 'Put x and y into <b>both</b> equations. Both must be true.'),
        ('B', 'Substitute', 'y = 2x means: where you see y, write <b>2x</b>.'),
        ('C', 'Solve the system', 'Make the two y-parts equal. Solve for x. Then find y.'),
        ('D', 'Real life', 'Write the answer with words: how many, how much.')],
 Q=r"""
 {p:'A',id:'a1',kind:'pick',opts:['Yes','No'],ans:'Yes',t:'Is <b>(2, 6)</b> a solution of <b>y = 3x</b> and <b>y = x + 4</b>?',d:{k:'card',rows:[['x = 2 · y = 6','big'],['y = 3x → 6 = 3(2) ?','l'],['y = x + 4 → 6 = 2 + 4 ?','l']]},hint:'Put x = 2 and y = 6 into each equation. Are both true?',steps:['3(2) = 6 ✓','2 + 4 = 6 ✓','Both true → Yes']},
 {p:'A',id:'a2',kind:'pick',opts:['Yes','No'],ans:'No',t:'Is <b>(1, 5)</b> a solution of <b>y = 2x + 3</b> and <b>y = x + 3</b>?',d:{k:'card',rows:[['x = 1 · y = 5','big'],['y = 2x + 3 → 5 = 2 + 3 ?','l'],['y = x + 3 → 5 = 1 + 3 ?','l']]},hint:'Check BOTH equations. One false answer means No.',steps:['2(1) + 3 = 5 ✓','1 + 3 = 4, not 5 ✗','Not true in both → No']},
 {p:'B',id:'b1',kind:'pick',opts:['x + 2x = 9','x + y = 2x','2 + x = 9'],ans:'x + 2x = 9',t:'<b>y = 2x</b> and <b>x + y = 9</b>. Replace y with 2x. Which equation do you get?',d:{k:'card',rows:[['y = 2x','big'],['x + y = 9','big'],['y → 2x','l']]},hint:'Take out y in x + y = 9 and write 2x in its place.',steps:['x + y = 9','x + 2x = 9']},
 {p:'B',id:'b2',t:'Solve <b>x + 2x = 9</b>. What is <b>x</b>?',ans:3,tol:.01,d:{k:'card',rows:[['x + 2x = 9','big'],['3x = 9','l'],['divide by 3','sm']]},hint:'x + 2x = 3x. Then divide 9 by 3.',steps:['x + 2x = 3x','3x = 9','x = 3']},
 {p:'B',id:'b3',t:'<b>y = 2x</b> and <b>x = 3</b>. What is <b>y</b>?',ans:6,tol:.01,d:{k:'card',rows:[['y = 2x','big'],['x = 3','l'],['y = 2 × 3','l']]},hint:'Put 3 in place of x.',steps:['y = 2(3)','y = 6','Solution (3, 6)']},
 {p:'C',id:'c1',t:'<b>y = x + 1</b> and <b>y = 3x − 5</b>. Find <b>x</b>.',ans:3,tol:.01,d:{k:'plot',x0:0,x1:5,y0:-5,y1:8,lx:1,gy:1,ly:2,lines:[[[0,1],[5,6]],[[0,-5],[4.3,7.9]]],pts:[[3,4,'(?, ?)']]},hint:'Both are "y =". So x + 1 = 3x − 5. Move x to one side.',steps:['x + 1 = 3x − 5','1 + 5 = 3x − x','6 = 2x → x = 3']},
 {p:'C',id:'c2',t:'Same system: <b>y = x + 1</b> and <b>x = 3</b>. Find <b>y</b>.',ans:4,tol:.01,d:{k:'card',rows:[['y = x + 1','big'],['x = 3','l'],['y = 3 + 1','l']]},hint:'Put x = 3 into y = x + 1.',steps:['y = 3 + 1','y = 4','Solution (3, 4)']},
 {p:'C',id:'c3',kind:'pick',opts:['(2, 8)','(8, 2)','(2, 6)'],ans:'(2, 8)',t:'Solve <b>y = 4x</b> and <b>y = x + 6</b>. Which ordered pair is the solution?',d:{k:'card',rows:[['4x = x + 6','big'],['3x = 6','l'],['x first, then y','sm']]},hint:'4x = x + 6. Find x. Then y = 4x.',steps:['4x = x + 6 → 3x = 6 → x = 2','y = 4(2) = 8','Solution (2, 8)']},
 {p:'D',id:'d1',t:'🍎 Ali buys <b>10 fruits</b>: apples (a) and oranges (o). He buys <b>2 more apples than oranges</b>: a = o + 2. How many <b>apples</b>?',unit:'apples',ans:6,tol:.01,d:{k:'card',rows:[['a + o = 10','big'],['a = o + 2','big'],['(o + 2) + o = 10','l']]},hint:'Replace a with o + 2 in a + o = 10. Find o first.',steps:['o + 2 + o = 10','2o = 8 → o = 4','a = 4 + 2 = 6 apples']},
 {p:'D',id:'d2',t:'🚕 Taxi A: <b>y = 2x + 10</b>. Taxi B: <b>y = 4x</b> (x = km, y = AED). For how many <b>km</b> do they cost the same?',unit:'km',ans:5,tol:.01,d:{k:'plot',x0:0,x1:8,y0:0,y1:32,gy:4,ly:8,lines:[[[0,10],[8,26]],[[0,0],[8,32]]],pts:[[5,20,'same cost']],xl:'km',yl:'AED'},hint:'Same cost: 4x = 2x + 10.',steps:['4x = 2x + 10','2x = 10','x = 5 km']},
"""),
dict(file='g8-math-7-3-ell', id='g8-math-7-3-ell', key='subst73-ell',
 label='ELL: Words and pictures', short='ELL', sub='Short sentences, pictures and key words. Use the word bank.',
 parts=[('A', 'Key words', 'Word bank: <b>system</b> = two equations together · <b>substitute</b> = replace · <b>solution</b> = the point (x, y) that works in both.'),
        ('B', 'Read and solve', 'Step 1: replace y. Step 2: solve for x. Step 3: find y.'),
        ('C', 'Real life', 'Read slowly. Same cost → make the two equations equal.')],
 Q=r"""
 {p:'A',id:'a1',kind:'pick',opts:['two equations together','one number','one graph'],ans:'two equations together',t:'A <b>system of equations</b> is ___ .',d:{k:'card',rows:[['y = 2x','big'],['y = x + 3','big'],['2 equations = 1 system','l']]},hint:'Look at the card. How many equations?',steps:['A system = two (or more) equations together']},
 {p:'A',id:'a2',kind:'pick',opts:['replace','add','divide'],ans:'replace',t:'<b>Substitute</b> means ___ .',d:{k:'card',rows:[['y = 2x','big'],['x + y = 9 → x + 2x = 9','l'],['y is replaced by 2x','sm']]},hint:'We take y out and put 2x in.',steps:['Substitute = replace']},
 {p:'A',id:'a3',kind:'pick',opts:['where the lines cross','the slope','the y-intercept'],ans:'where the lines cross',t:'The <b>solution</b> of a system is the point ___ .',d:{k:'plot',x0:0,x1:6,y0:0,y1:8,lines:[[[0,2],[6,8]],[[0,6],[6,0]]],pts:[[2,4,'(2, 4)']]},hint:'Look at the picture. Where do the two lines meet?',steps:['The lines cross at (2, 4)','(2, 4) is the solution']},
 {p:'A',id:'a4',kind:'pick',opts:['Yes','No'],ans:'Yes',t:'Is <b>(2, 4)</b> a solution of <b>y = x + 2</b> and <b>y = −x + 6</b>?',d:{k:'card',rows:[['x = 2 · y = 4','big'],['2 + 2 = 4 ?','l'],['−2 + 6 = 4 ?','l']]},hint:'Put x = 2 into both. Do you get 4 both times?',steps:['2 + 2 = 4 ✓','−2 + 6 = 4 ✓','Yes']},
 {p:'B',id:'b1',kind:'pick',opts:['x + 3x = 8','x + y = 3x','3 + x = 8'],ans:'x + 3x = 8',t:'<b>y = 3x</b> and <b>x + y = 8</b>. Replace y with 3x.',d:{k:'card',rows:[['y = 3x','big'],['x + y = 8','big'],['y → 3x','l']]},hint:'Write 3x where you see y.',steps:['x + y = 8','x + 3x = 8']},
 {p:'B',id:'b2',t:'<b>x + 3x = 8</b>. x = ?',ans:2,tol:.01,d:{k:'card',rows:[['x + 3x = 8','big'],['4x = 8','l'],['8 ÷ 4 = ?','l']]},hint:'x + 3x = 4x. Then 8 ÷ 4.',steps:['4x = 8','x = 2']},
 {p:'B',id:'b3',t:'<b>y = 3x</b> and <b>x = 2</b>. y = ?',ans:6,tol:.01,d:{k:'card',rows:[['y = 3x','big'],['x = 2','l'],['y = 3 × 2','l']]},hint:'3 × 2 = ?',steps:['y = 3(2) = 6','Solution (2, 6)']},
 {p:'C',id:'c1',t:'🚌 Bus: <b>y = 5x</b>. Metro: <b>y = 3x + 4</b>. Same cost after how many <b>trips</b>?',unit:'trips',ans:2,tol:.01,d:{k:'plot',x0:0,x1:4,y0:0,y1:20,gy:2,ly:4,lines:[[[0,0],[4,20]],[[0,4],[4,16]]],pts:[[2,10,'same cost']],xl:'trips',yl:'AED'},hint:'Same cost: 5x = 3x + 4.',steps:['5x = 3x + 4','2x = 4','x = 2 trips']},
 {p:'C',id:'c2',t:'🚌 After <b>2 trips</b>, the bus costs <b>y = 5 × 2</b>. How much?',unit:'AED',ans:10,tol:.01,d:{k:'card',rows:[['y = 5x','big'],['x = 2','l'],['y = 5 × 2','l']]},hint:'5 × 2 = ?',steps:['y = 5(2)','y = AED 10']},
 {p:'C',id:'c3',kind:'pick',opts:['(2, 10)','(10, 2)'],ans:'(2, 10)',t:'x = 2 and y = 10. Write the <b>ordered pair</b>.',d:{k:'card',rows:[['( x , y )','big'],['x first','l'],['y second','l']]},hint:'x comes first, then y.',steps:['(x, y) = (2, 10)']},
"""),
dict(file='g8-math-7-3-group-b-practice', id='g8-math-7-3-b', key='subst73-groupB',
 label='Group B: Practice', short='Practice', sub='On-level practice. Try first, then use the hint.',
 parts=[('A', 'Solve by substitution', 'Substitute, solve for one variable, then find the other.'),
        ('B', 'Isolate first', 'Get x or y alone first (choose the easy one). Use brackets when you substitute.'),
        ('C', 'Special cases', 'False statement (like 2 = −1) → no solution. True statement (like 8 = 8) → infinitely many.'),
        ('D', 'Real life', 'Write two equations. Then substitute.')],
 Q=r"""
 {p:'A',id:'a1',kind:'pick',opts:['(4, 7)','(7, 4)','(4, 3)'],ans:'(4, 7)',t:'Solve <b>y = 2x − 1</b> and <b>y = x + 3</b>.',d:{k:'plot',x0:0,x1:6,y0:-1,y1:11,gy:1,ly:2,lines:[[[0,-1],[6,11]],[[0,3],[6,9]]],pts:[[4,7,'?']]},hint:'2x − 1 = x + 3. Solve for x, then find y.',steps:['2x − 1 = x + 3 → x = 4','y = 4 + 3 = 7','Solution (4, 7)']},
 {p:'A',id:'a2',kind:'pick',opts:['(3, 2)','(2, 3)','(3, 8)'],ans:'(3, 2)',t:'Solve <b>y = −x + 5</b> and <b>y = 2x − 4</b>.',d:{k:'card',rows:[['−x + 5 = 2x − 4','big'],['9 = 3x','l'],['then find y','sm']]},hint:'−x + 5 = 2x − 4. Add x and add 4 to both sides.',steps:['−x + 5 = 2x − 4','9 = 3x → x = 3','y = −3 + 5 = 2 → (3, 2)']},
 {p:'A',id:'a3',t:'Solve <b>x = y + 2</b> and <b>2x + y = 10</b>. What is <b>y</b>?',ans:2,tol:.01,d:{k:'card',rows:[['2(y + 2) + y = 10','big'],['2y + 4 + y = 10','l'],['3y = ?','l']]},hint:'Replace x with (y + 2). Use brackets!',steps:['2(y + 2) + y = 10','3y + 4 = 10 → 3y = 6','y = 2 (and x = 4)']},
 {p:'B',id:'b1',t:'Solve <b>x + y = 7</b> and <b>y = 2x + 1</b>. What is <b>y</b>?',ans:5,tol:.01,d:{k:'card',rows:[['x + (2x + 1) = 7','big'],['3x + 1 = 7','l'],['x = 2 → y = ?','l']]},hint:'Replace y with 2x + 1. Find x, then y.',steps:['x + 2x + 1 = 7','3x = 6 → x = 2','y = 2(2) + 1 = 5']},
 {p:'B',id:'b2',kind:'pick',opts:['(2, 4)','(4, 2)','(1, 5)'],ans:'(2, 4)',t:'Solve <b>x + y = 6</b> and <b>3x − y = 2</b>.',d:{k:'card',rows:[['y = 6 − x','big'],['3x − (6 − x) = 2','l'],['Watch the minus!','sm']]},hint:'From x + y = 6: y = 6 − x. Put it in brackets: 3x − (6 − x) = 2.',steps:['3x − 6 + x = 2','4x = 8 → x = 2','y = 6 − 2 = 4 → (2, 4)']},
 {p:'B',id:'b3',kind:'pick',opts:['x in the first equation','y in the second equation','x in the second equation'],ans:'x in the first equation',t:'<b>x + 4y = 9</b> and <b>3x − 2y = 13</b>. Which variable is <b>easiest</b> to get alone?',d:{k:'card',rows:[['x + 4y = 9','big'],['3x − 2y = 13','big'],['Look for a variable with no number in front','sm']]},hint:'Which letter has no number in front of it?',steps:['x has no number in front in x + 4y = 9','x = 9 − 4y (no fractions)']},
 {p:'C',id:'c1',kind:'pick',opts:['No solution','One solution','Infinitely many solutions'],ans:'No solution',t:'Solve <b>y = 3x + 2</b> and <b>y = 3x − 1</b>.',d:{k:'plot',x0:-2,x1:3,y0:-6,y1:10,gy:2,ly:2,lines:[[[-2,-4],[2.6,9.8]],[[-1.6,-5.8],[3,8]]]},hint:'3x + 2 = 3x − 1. What happens to x?',steps:['3x + 2 = 3x − 1','2 = −1 → false','Parallel lines → no solution']},
 {p:'C',id:'c2',kind:'pick',opts:['Infinitely many solutions','No solution','One solution'],ans:'Infinitely many solutions',t:'Solve <b>y = 2x + 4</b> and <b>2y = 4x + 8</b>.',d:{k:'card',rows:[['2(2x + 4) = 4x + 8','big'],['4x + 8 = 4x + 8','l'],['8 = 8 ?','sm']]},hint:'Replace y with 2x + 4 in the second equation.',steps:['2(2x + 4) = 4x + 8','4x + 8 = 4x + 8 → 8 = 8 true','Same line → infinitely many']},
 {p:'D',id:'d1',t:'🎟️ A class buys <b>12 tickets</b>: adult (a) and child (c). There are <b>4 more adult</b> tickets than child tickets. How many <b>adult</b> tickets?',unit:'tickets',ans:8,tol:.01,d:{k:'card',rows:[['a + c = 12','big'],['a = c + 4','big'],['(c + 4) + c = 12','l']]},hint:'Replace a with c + 4. Find c, then a.',steps:['c + 4 + c = 12','2c = 8 → c = 4','a = 4 + 4 = 8']},
 {p:'D',id:'d2',t:'🏋️ Gym A: <b>AED 100</b> to join + <b>AED 50</b> a month. Gym B: <b>AED 75</b> a month, no joining fee. After how many <b>months</b> is the cost the same?',unit:'months',ans:4,tol:.01,d:{k:'plot',x0:0,x1:6,y0:0,y1:450,gy:50,ly:100,lines:[[[0,100],[6,400]],[[0,0],[6,450]]],pts:[[4,300,'same cost']],xl:'months',yl:'AED'},hint:'A: y = 50x + 100. B: y = 75x. Make them equal.',steps:['75x = 50x + 100','25x = 100','x = 4 months (AED 300)']},
"""),
dict(file='g8-math-7-3-group-c-challenge', id='g8-math-7-3-c', key='subst73-groupC',
 label='Group C: Challenge', short='Challenge', sub='Think deeper. Explain your answer in your notebook too.',
 parts=[('A', 'Think deeper', 'Isolate first, use brackets, and check your answer in both equations.'),
        ('B', 'Find the error', 'Check the work. What went wrong?'),
        ('C', 'UAE real world', 'Name the variables. Write two equations. Substitute and solve.')],
 Q=r"""
 {p:'A',id:'a1',kind:'pick',opts:['(3, 2)','(2, 3)','(5, 2)'],ans:'(3, 2)',t:'Solve <b>2x + 3y = 12</b> and <b>x = 2y − 1</b>.',d:{k:'card',rows:[['2(2y − 1) + 3y = 12','big'],['7y − 2 = 12','l'],['find y, then x','sm']]},hint:'Replace x with (2y − 1). Use brackets.',steps:['4y − 2 + 3y = 12','7y = 14 → y = 2','x = 2(2) − 1 = 3 → (3, 2)']},
 {p:'A',id:'a2',t:'Solve <b>3x − 2y = 4</b> and <b>x + y = 8</b>. What is <b>x</b>?',ans:4,tol:.01,d:{k:'card',rows:[['x = 8 − y','big'],['3(8 − y) − 2y = 4','l'],['24 − 5y = 4','l']]},hint:'Isolate x in x + y = 8. Substitute with brackets.',steps:['3(8 − y) − 2y = 4','24 − 5y = 4 → y = 4','x = 8 − 4 = 4']},
 {p:'A',id:'a3',t:`Solve <b>y = ${fr(1,2)}x + 3</b> and <b>y = −x + 9</b>. What is <b>y</b>?`,ans:5,tol:.01,d:{k:'plot',x0:0,x1:9,y0:0,y1:10,lines:[[[0,3],[9,7.5]],[[0,9],[9,0]]],pts:[[4,5,'?']]},hint:`${fr(1,2)}x + 3 = −x + 9. Add x to both sides.`,steps:[`${fr(1,2)}x + x = 9 − 3`,`${fr(3,2)}x = 6 → x = 4`,'y = −4 + 9 = 5']},
 {p:'A',id:'a4',t:'<b>y = 3x + 2</b> and <b>y = kx − 5</b>. For which value of <b>k</b> is there <b>no solution</b>?',ans:3,tol:.01,d:{k:'card',rows:[['no solution','big'],['= parallel lines','l'],['parallel = same slope','sm']]},hint:'No solution means the lines never meet. What must be the same?',steps:['No solution → parallel lines','Parallel lines have the same slope','k = 3']},
 {p:'B',id:'b1',kind:'pick',opts:['Omar is right','Wrong: 4x + 2 = 10 gives 4x = 8, so x = 2','Wrong: it should be 3x + 2 = 10'],ans:'Wrong: 4x + 2 = 10 gives 4x = 8, so x = 2',t:'Omar solves <b>y = x + 2</b> and <b>3x + y = 10</b>: 3x + x + 2 = 10 → 4x = 12 → x = 3. What is wrong?',d:{k:'card',rows:[['Omar: 3x + x + 2 = 10','l'],['4x = 12 ✗ ?','big'],['x = 3','l']]},hint:'To remove + 2 you must subtract 2 from 10.',steps:['3x + x + 2 = 10 → 4x + 2 = 10','4x = 8 → x = 2','y = 2 + 2 = 4 → (2, 4)']},
 {p:'B',id:'b2',kind:'pick',opts:['Layla is right','Wrong: she needs brackets, 2x − (5 − x) = 4, so x = 3','Wrong: y should be 5 + x'],ans:'Wrong: she needs brackets, 2x − (5 − x) = 4, so x = 3',t:'Layla solves <b>x + y = 5</b> and <b>2x − y = 4</b>: y = 5 − x, then 2x − 5 − x = 4 → x = 9. What is wrong?',d:{k:'card',rows:[['Layla: y = 5 − x','l'],['2x − 5 − x = 4 ✗ ?','big'],['x = 9','l']]},hint:'The minus sign must go to BOTH parts of (5 − x).',steps:['2x − (5 − x) = 4 → 2x − 5 + x = 4','3x = 9 → x = 3','y = 5 − 3 = 2 → (3, 2)']},
 {p:'C',id:'c1',t:'🚕 In Dubai, Taxi A costs <b>AED 12 + AED 2 per km</b>. Taxi B costs <b>AED 5 + AED 3 per km</b>. For how many <b>km</b> is the cost the same?',unit:'km',ans:7,tol:.01,d:{k:'plot',x0:0,x1:10,y0:0,y1:40,gy:5,ly:10,lines:[[[0,12],[10,32]],[[0,5],[10,35]]],pts:[[7,26,'?']],xl:'km',yl:'AED'},hint:'A: y = 2x + 12. B: y = 3x + 5. Make them equal.',steps:['3x + 5 = 2x + 12','x = 7 km','Both cost AED 26']},
 {p:'C',id:'c2',t:'🚕 Same taxis. What is the <b>cost</b> when both are the same (x = 7 km)?',unit:'AED',ans:26,tol:.01,d:{k:'card',rows:[['y = 2x + 12','big'],['x = 7','l'],['y = 2(7) + 12','l']]},hint:'Put x = 7 into either equation.',steps:['y = 2(7) + 12 = 26','Check B: 3(7) + 5 = 26 ✓']},
 {p:'C',id:'c3',t:'🎡 Global Village sells <b>20 tickets</b> for <b>AED 360</b>. Adult tickets cost <b>AED 25</b>, child tickets <b>AED 15</b>. How many <b>adult</b> tickets?',unit:'tickets',ans:6,tol:.01,d:{k:'card',rows:[['a + c = 20 → a = 20 − c','big'],['25a + 15c = 360','big'],['25(20 − c) + 15c = 360','l']]},hint:'a = 20 − c. Substitute into 25a + 15c = 360.',steps:['500 − 25c + 15c = 360','−10c = −140 → c = 14','a = 20 − 14 = 6 adult tickets']},
 {p:'C',id:'c4',t:'📱 Phone plan A: <b>AED 80 + AED 5 per GB</b>. Plan B: <b>AED 20 + AED 11 per GB</b>. For how many <b>GB</b> do the plans cost the same?',unit:'GB',ans:10,tol:.01,d:{k:'plot',x0:0,x1:14,y0:0,y1:180,gx:1,gy:20,lx:2,ly:40,lines:[[[0,80],[14,150]],[[0,20],[14,174]]],pts:[[10,130,'?']],xl:'GB',yl:'AED'},hint:'A: y = 5x + 80. B: y = 11x + 20. Make them equal.',steps:['11x + 20 = 5x + 80','6x = 60','x = 10 GB (AED 130)']},
"""),
]


def make_base():
    src = open(f'{REPO}/source/worksheets/g9-algebra-4-4-point-slope-form.html', encoding='utf-8').read()
    src = src.replace(OLD, LESSON)
    src = src.replace('worksheets.html#grade-9', 'worksheets.html#grade-8')
    src = src.replace("grade:'9'", "grade:'8'")
    import re
    src = re.sub(r'<div class="kick">.*?</div>', '<div class="kick">Grade 8 Mathematics · Module 7</div>', src, count=1)
    src = re.sub(r'\(LO, standards [^)]*\)', '(LO "I can solve systems of equations by substitution", standard 8.EE.C.8.b)', src, count=1)
    open(f'{REPO}/source/worksheets/{BASE}', 'w', encoding='utf-8').write(src)


def add_catalog():
    p = f'{REPO}/source/worksheets-catalog.js'
    s = open(p, encoding='utf-8').read()
    old = '{id:"8",name:"Grade 8",course:"Mathematics",terms:[]},'
    if old not in s:
        print('catalog: Grade 8 already has items, skipped'); return
    items = ',\n        '.join(
        f'{{code:"7.3",ws:"{g["id"]}",title:"Solve Systems by Substitution – {g["label"]}",'
        f'sub:"Differentiated task · 10 questions with hints and worked steps",file:"worksheets/{g["file"]}.html"}}' for g in GROUPS)
    new = ('{id:"8",name:"Grade 8",course:"Mathematics",terms:[\n'
           '    {name:"Term 2",modules:[\n'
           '      {name:"Module 7",topic:"Systems of Equations",items:[\n        ' + items + ']}]}]},')
    open(p, 'w', encoding='utf-8').write(s.replace(old, new, 1))


if __name__ == '__main__':
    make_base()
    try:
        make(REPO, BASE, LESSON, GROUPS)
    finally:
        os.remove(f'{REPO}/source/worksheets/{BASE}')
    add_catalog()
