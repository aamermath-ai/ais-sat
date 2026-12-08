"""Builds source/live/bank.json: the multiple-choice questions of every Omega worksheet, for Omega Live (live.html).
Run it after adding or changing worksheets:   python3 tools/live_bank.py
Needs Playwright with Chromium (pip install playwright && playwright install chromium), because the
pictures (graphs, mapping diagrams, tables, cards) are drawn by each worksheet's own draw() function.
"""
import json,os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WS=os.path.join(ROOT,'source','worksheets'); OUT=os.path.join(ROOT,'source','live','bank.json')

def balanced(s,i):
    d=0;q=None;j=i
    while j<len(s):
        c=s[j]
        if q:
            if c=='\\': j+=2; continue
            if c==q: q=None
        elif c in "'\"`": q=c
        elif c in '{[': d+=1
        elif c in '}]':
            d-=1
            if d==0: return j+1
        j+=1
    return -1

def main():
    from playwright.sync_api import sync_playwright
    cat=open(os.path.join(ROOT,'source','worksheets-catalog.js')).read()
    bank=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page()
        pg.route(lambda u: not u.startswith('file://'), lambda r: r.abort())
        for f in sorted(os.listdir(WS)):
            if not f.endswith('.html'): continue
            h=open(os.path.join(WS,f),encoding='utf-8').read()
            m=re.search(r"window\.AISWS=\{id:'([^']+)'",h); wid=m.group(1) if m else ''
            i=h.find('const L={')
            if i>=0:   # calculus worksheets: one JSON object with the questions (LaTeX in $…$)
                L=json.loads(h[i+8:balanced(h,i+8)])
                qs=[{'t':q['t'],'o':[str(x) for x in q['opts']],'a':q['a'],'p':q.get('p',''),'h':q.get('h','')} for q in L.get('qs',[]) if isinstance(q.get('opts'),list) and isinstance(q.get('a'),int)]
                if qs: bank.append({'ws':L.get('ws') or wid,'file':f,'title':(L.get('code','')+' '+L.get('title','')).strip(),'unit':L.get('unit',''),'tex':1,'qs':qs})
                continue
            lits=[];k=0
            while True:
                k=h.find("kind:'pick'",k)
                if k<0: break
                st=h.rfind('{',0,k)
                while st>0 and balanced(h,st)<=k: st=h.rfind('{',0,st)
                e=balanced(h,st); lits.append(h[st:e]); k=e
            if not lits: continue
            # run the worksheet with its main block opened up, so its constants and draw() are global
            mod=re.sub(r'<script>\n\{\n','<script>\n',h,count=1)
            mod=re.sub(r'\n\}\n</script>','\n</script>',mod,count=1)
            tmp=os.path.join('/tmp','livebank-'+f); open(tmp,'w',encoding='utf-8').write(mod)
            pg.goto('file://'+tmp); pg.wait_for_timeout(150)
            qs=[]
            for lit in lits:
                try:
                    q=pg.evaluate('''lit=>{const q=eval("("+lit+")");let svg="";
                      if(q.d){const fn=typeof draw==="function"?draw:typeof tri==="function"?tri:typeof pic==="function"?pic:null;try{svg=fn?fn(q.d):"";}catch(e){svg="";}if(!svg&&typeof tri==="function"&&fn!==tri){try{svg=tri(q.d);}catch(e){}}if(!svg)return null;}
                      const opts=(q.opts||["Opposite","Adjacent","Hypotenuse"]).map(String),a=opts.indexOf(String(q.ans));if(a<0)return null;
                      return {t:(q.eq?"<b>"+q.eq+"</b><br>":"")+q.t,o:opts,a,p:q.p||"",h:q.hint||"",svg}}''',lit)
                except Exception as ex:
                    print('  skipped a question in',f,':',str(ex).split('\n')[0][:80]); q=None
                if q: qs.append(q)
            os.remove(tmp)
            t=re.search(r'<title>([^<]*)</title>',h); title=(t.group(1) if t else f).split('·')[0].split('|')[0].strip()
            if qs: bank.append({'ws':wid,'file':f,'title':title,'qs':qs})
        b.close()
    # grade and catalogue title from worksheets-catalog.js (same list as the Worksheets page)
    for w in bank:
        m=re.search(r'\{code:"([^"]*)",ws:"([^"]*)",title:"([^"]*)"[^}]*file:"worksheets/'+re.escape(w['file'])+'"',cat)
        if m: w['ws']=m.group(2); w['title']=(m.group(1)+' '+json.loads('"'+m.group(3)+'"')).strip()
        g=re.match(r'g(\d+)',w['file']); w['grade']=g.group(1) if g else ''
    os.makedirs(os.path.dirname(OUT),exist_ok=True)
    json.dump(bank,open(OUT,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print(len(bank),'worksheets,',sum(len(w['qs']) for w in bank),'multiple-choice questions →',os.path.relpath(OUT,ROOT))

if __name__=='__main__': main()
