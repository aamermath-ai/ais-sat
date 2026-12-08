"""Makes the 5-question versions of the 4.2 Linear Functions group worksheets (for slide 12 of the 4.2 lesson deck)."""
import re,sys,os
sys.path.insert(0,'/tmp/live')
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def balanced(s,i):
    d=0;q=None;j=i
    while j<len(s):
        c=s[j]
        if q:
            if c=='\\': j+=2; continue
            if c==q: q=None
        elif c in "'\"`": q=c
        elif c in '{[(': d+=1
        elif c in '}])':
            d-=1
            if d==0: return j+1
        j+=1
PICK={'group-a-reteach':('a',['a1','a2','b1','c1','c2']),
      'ell':('ell',['a1','a2','b1','b3','c1']),
      'group-b-practice':('b',['a1','b1','b2','c1','d1']),
      'group-c-challenge':('c',['a1','a3','b1','c1','c3'])}
for g,(short,ids) in PICK.items():
    src=os.path.join(ROOT,'source/worksheets/g9-algebra-4-2-%s.html'%g)
    s=open(src,encoding='utf-8').read()
    a=s.index('const Q=[')+len('const Q=[')-1;e=balanced(s,a);arr=s[a:e]
    keep={};k=1
    while True:
        k=arr.find("{p:'",k)
        if k<0:break
        e2=balanced(arr,k);o=arr[k:e2];i=re.match(r"\{p:'\w',id:'(\w+)'",o).group(1)
        if i in ids:keep[i]=o
        k=e2
    assert len(keep)==5,(g,keep.keys())
    s=s[:a]+'[\n'+',\n'.join(keep[i] for i in ids)+'\n]'+s[e:]
    s=s.replace('10 questions','5 questions').replace('0 / 10','0 / 5')
    old="window.AISWS={id:'g9-algebra-4-2-%s'"%short
    assert old in s,g
    s=s.replace(old,"window.AISWS={id:'g9-algebra-4-2-%s-5'"%short)
    s=re.sub(r"(window\.AISWS=\{id:'[^']+',title:')([^']*)'",lambda m:m.group(1)+m.group(2)+" (5 questions)'",s,count=1)
    s=s.replace(' – Omega Worksheets</title>',' (5 questions) – Omega Worksheets</title>',1)
    s=re.sub(r"const KEY='([^']+)'",lambda m:"const KEY='"+m.group(1)+"-5q'",s,count=1)   # its own saved answers, separate from the 10-question page
    out=os.path.join(ROOT,'source/worksheets/g9-algebra-4-2-%s-5q.html'%g)
    open(out,'w',encoding='utf-8').write(s);print('wrote',os.path.relpath(out,ROOT))
