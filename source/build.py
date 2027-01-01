"""Builds the public website from source/.
Usage (from the repository root):  python3 source/build.py
Writes index.html, questions.json, data/questions-all.json, logo.png, apple-touch-icon.png into the repository root."""
import json,os,sys,shutil
S=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(S)
qs=[]
for f in sorted(os.listdir(S+'/bank')):
    q=json.load(open(S+'/bank/'+f)); q={'id':f[:-5],**q}
    q['source']=q.get('source','').replace('Emir original item','Omega original item').replace('SAT AIS original','Omega original'); qs.append(q)
gen=os.path.join(S,'generated_math.json')
if os.path.exists(gen): qs+=json.load(open(gen))
gen2=os.path.join(S,'generated_math_hard2.json')   # extra SAT-Hard Math (source/gen_more_math.py)
if os.path.exists(gen2): qs+=json.load(open(gen2))
sys.path.insert(0,S); from figures import figure_for
for q in qs:
    f=figure_for(q)
    if f: q['figure']=f
print('figures:',sum(1 for q in qs if q.get('figure')),'of',sum(1 for q in qs if q.get('domain')=='Geometry and Trigonometry'),'geometry questions')
os.makedirs(OUT+'/data',exist_ok=True)
json.dump(qs,open(OUT+'/data/questions-all.json','w'),ensure_ascii=False,separators=(',',':'))   # full bank (easy, medium, hard) kept for teachers
qs=[q for q in qs if q.get('difficulty')==3]   # the website serves Hard-level questions only
print('served (hard only):',len(qs))
json.dump(qs,open(OUT+'/questions.json','w'),ensure_ascii=False,separators=(',',':'))
shutil.copy(S+'/logo-512.png',OUT+'/logo.png'); shutil.copy(S+'/logo-180.png',OUT+'/apple-touch-icon.png')
shutil.copy(S+'/brand/omega-favicon.svg',OUT+'/favicon.svg')   # Omega logo (source/brand/)
os.makedirs(OUT+'/assets',exist_ok=True)
# (the Night theme no longer uses a background video: it is drawn with CSS)
src=open(S+'/emir.html').read()
a=src.index('/* ---------- boot ---------- */'); b=src.index('})();\n</script>')
src=src[:a]+'''/* ---------- boot (standalone: questions.json + progress in this browser) ---------- */
route(); booted=true;
(async function boot(){
  const l=loadLocal(); if(l)progress=l; saveMode="local"; render();
  try{
    const r=await fetch("questions.json",{cache:"no-cache"});
    if(!r.ok)throw new Error(r.status);
    const data=await r.json();
    bank=onlyHard((Array.isArray(data)?data:[]).filter(q=>q&&q.id&&!validQ(q)));
    bankState=bank.length?"ready":"empty";
    setConn(bank.length?"ok":"warn",bank.length?bank.length+" questions loaded":"Question bank is empty");
  }catch(e){bankState="error";setConn("err","Question bank could not be loaded");}
  if(!S)render();
})();
'''+src[b:]
def R(x,y):
    global src; assert src.count(x)==1,x[:60]; src=src.replace(x,y)
R('saveMode==="local"?"Progress is saved in this browser only."','saveMode==="local"?"Your progress is saved on this device and browser. Use the same device to keep your history."')
R('Department staff with edit access can add items from papers the school is licensed to use.','Department staff can add questions by editing <code>questions.json</code> in the GitHub repository.')
a=src.index('<div class="card" id="editor" hidden>'); b=src.index('</section>',a); src=src[:a]+src[b:]
R('unavailable:"Sign in to claude.ai to load the question bank.",','unavailable:"The question bank could not be loaded.",')
a=src.index('$("imp-go").addEventListener'); b=src.index('/* ---------- formulas events'); src=src[:a]+src[b:]
R('<meta name="claude:viewport-fit-sides" content="cover">\n','')
head='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Omega SAT: free adaptive Digital SAT practice. The last word in math.">
<meta name="theme-color" content="#F5F5F7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Omega">
<meta name="author" content="Aamer Bashir">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" href="logo.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script>try{if(!localStorage.getItem("omega-theme-v1")){localStorage.setItem("ais-theme","omega");localStorage.setItem("omega-theme-v1","1");}var t=localStorage.getItem("ais-theme");if(t==="light"||t==="dark"||t==="omega")document.documentElement.setAttribute("data-theme",t);}catch(e){}</script>
'''
src=head+src.replace('</style>\n','</style>\n</head>\n<body>\n',1)+'</body>\n</html>\n'
# ---- security: strict Content Security Policy (only our own scripts run; only listed services are contacted)
import re, hashlib, base64
def csp(html, connect, frames, referrer, scripts="", styles="", fonts="", imgs="", inline=False):
    # inline=True: Google Translate (worksheet pages) only works when inline scripts are allowed, so those pages use 'unsafe-inline' instead of script hashes
    hashes="'unsafe-inline'" if inline else " ".join("'sha256-"+base64.b64encode(hashlib.sha256(m.encode()).digest()).decode()+"'"
                    for m in re.findall(r"<script>(.*?)</script>", html, re.S))
    pol=("default-src 'self'; script-src "+hashes+(" "+scripts if scripts else "")+"; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com"+(" "+styles if styles else "")+"; "
         "font-src https://fonts.gstatic.com"+(" "+fonts if fonts else "")+"; img-src 'self' data:"+(" "+imgs if imgs else "")+"; media-src 'self'; connect-src 'self' "+connect+"; "
         "frame-src "+(frames or ("'self' https://translate.google.com https://translate.googleapis.com" if inline else "'none'"))+"; worker-src "+("'self' blob:" if inline else "'none'")+"; object-src 'none'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests")
    meta='<meta http-equiv="Content-Security-Policy" content="'+pol+'">\n<meta name="referrer" content="'+referrer+'">\n'
    return html.replace('<meta charset="utf-8">\n','<meta charset="utf-8">\n'+meta,1)
GS="https://script.google.com https://script.googleusercontent.com"
# Omega translate (source/translate.html): Google Translate for ELLs, on every worksheet page. These hosts are only contacted after a student picks a language.
translate_widget=open(S+"/translate.html").read()
GT_JS="https://translate.google.com https://translate.googleapis.com https://translate-pa.googleapis.com https://www.gstatic.com"
GT_CSS="https://translate.googleapis.com https://www.gstatic.com"
GT_IMG="https://translate.google.com https://translate.googleapis.com https://www.gstatic.com https://www.google.com https://fonts.gstatic.com"
GT_NET="https://translate.googleapis.com https://translate-pa.googleapis.com https://translate.google.com"
def add_translate(html):
    i=html.rfind('</body>'); assert i>0
    return html[:i]+translate_widget+html[i:]
def j(*a): return " ".join(x for x in a if x)
calc_widget=open(S+'/calculator.html').read()   # the shared scientific calculator (button + panel + how-to video)
fx_widget=open(S+'/omega-fx.html').read()
def add_fx(html):
    i=html.rfind('</body>'); assert i>0
    fb=open(S+'/feedback.html').read().replace('@@STATS_URL@@',re.search(r'const STATS_URL="([^"]*)"',open(S+'/emir.html').read()).group(1))
    return html[:i]+fx_widget+fb+html[i:]
def add_calc(html, root):
    i=html.rfind('</body>'); assert i>0
    return html[:i]+calc_widget.replace('@@ROOT@@',root)+html[i:]
src=csp(add_fx(add_calc(src,'')), GS, "https://www.youtube-nocookie.com https://www.desmos.com https://sceptrell.github.io", "strict-origin-when-cross-origin")
open(OUT+'/index.html','w').write(src)
# ---- ACT practice site (act.html + act-questions.json), sharing the SAT page's design
sys.path.insert(0,os.path.join(S,'act')); import build_act
print('ACT:',build_act.build(OUT))
act=open(S+'/act.html').read()
css=src[src.index('<style>')+7:src.index('</style>')]
sprite=re.search(r'<svg width="0" height="0" style="position:absolute" aria-hidden="true">.*?</svg>',src,re.S).group(0)
logo=re.search(r'<img class="mark" src="(data:image/[^"]+)"',src).group(1)
act=act.replace('/*@@SHARED_CSS@@*/',css,1).replace('<!--@@SPRITE@@-->',sprite,1).replace('@@LOGO@@',logo)
act=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="Omega ACT: free timed ACT practice').replace('<meta name="apple-mobile-web-app-title" content="Omega">','<meta name="apple-mobile-web-app-title" content="Omega ACT">')+act.replace('</style>\n','</style>\n</head>\n<body>\n',1)+'</body>\n</html>\n'
open(OUT+'/act.html','w').write(csp(add_fx(add_calc(act,'')), GS, "https://www.desmos.com", "strict-origin-when-cross-origin"))
# ---- Worksheets page (worksheets.html, Grades 6-12) + the interactive worksheets in source/worksheets/
grades=open(S+'/worksheets-catalog.js').read()      # the worksheet list (grade → term → module → worksheet)
landing_css=open(S+'/landing.css').read()           # bright landing look for teacher.html (signed out) and join.html
ill=open(S+'/landing-ill.html').read(); ill_l=ill[ill.index('<!--@@ILL_L-->')+14:ill.index('<!--@@ILL_R-->')]; ill_r=ill[ill.index('<!--@@ILL_R-->')+14:]
def landing(h): return h.replace('/*@@LANDING_CSS@@*/',landing_css,1).replace('<!--@@ILL_L@@-->',ill_l,1).replace('<!--@@ILL_R@@-->',ill_r,1)
STATS_URL=re.search(r'const STATS_URL="([^"]*)"',src).group(1)   # the school's Apps Script (source/analytics/Code.gs)
ws=open(S+'/worksheets.html').read().replace('/*@@GRADES@@*/',grades,1).replace('/*@@QRLIB@@*/',open(S+'/vendor/qrcode.js').read(),1)
ws=ws.replace('@@STATS_URL@@',STATS_URL).replace('/*@@SHARED_CSS@@*/',css,1).replace('<!--@@SPRITE@@-->',sprite,1).replace('@@LOGO@@',logo)
ws=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="Omega Worksheets: interactive math class worksheets for Grades 6-12').replace('<meta name="apple-mobile-web-app-title" content="Omega">','<meta name="apple-mobile-web-app-title" content="Omega">')+ws.replace('</style>\n','</style>\n</head>\n<body>\n',1)+'</body>\n</html>\n'
open(OUT+'/worksheets.html','w').write(csp(add_fx(add_calc(ws,'')), GS, None, "strict-origin-when-cross-origin"))   # GS: lists worksheets made with the builder
report=open(S+'/ws-report.html').read().replace('@@STATS_URL@@',STATS_URL)   # "Send to my teacher" on every worksheet
os.makedirs(OUT+'/worksheets',exist_ok=True)
SITE_URL=os.environ.get('OMEGA_SITE_URL','https://aamermath-ai.github.io/ais-sat/')   # public address of the site (worksheet QR codes). Moving host? Change it here, or set OMEGA_SITE_URL
kit=open(S+'/worksheet-kit.html').read()             # City Missions game + QR code, added to every worksheet
os.makedirs(OUT+'/worksheets/qr',exist_ok=True)
try: import segno                                    # pip install segno  (only needed to make new QR codes)
except ImportError: segno=None
for f in sorted(os.listdir(S+'/worksheets')):
    if f.endswith('.html'):
        url=SITE_URL+'worksheets/'+f; qr=OUT+'/worksheets/qr/'+f[:-5]+'.svg'
        if segno: segno.make(url,error='h').save(qr,kind='svg',dark='#062b1c',light='#ffffff',border=2,scale=10,xmldecl=False)
        elif not os.path.exists(qr): print('WARNING: no QR code for',f,'- run: pip install segno')
        w=open(S+'/worksheets/'+f).read()
        i=w.rfind('</body>'); assert i>0
        w=w[:i]+kit.replace('@@QR@@','qr/'+f[:-5]+'.svg').replace('@@URL@@',url)+report+w[i:]
        w=add_translate(add_calc(w,'../'))
        KX="https://cdnjs.cloudflare.com" if "KaTeX" in w else ""   # calculus worksheets typeset maths with KaTeX
        open(OUT+'/worksheets/'+f,'w').write(csp(w, j(GS,GT_NET), None, "strict-origin-when-cross-origin", scripts=j(KX,GT_JS), styles=j(KX,GT_CSS), fonts=KX, imgs=GT_IMG, inline=True))
# ---- Exams in lockdown mode: exam.html (students) and exam-print.html (printable scripts for teachers).
#      The papers themselves are NOT in this repository: they live in the school's Drive/Apps Script.
KXS="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/"
for name,desc,ref in (('exam','Omega exam: type the exam code from your teacher','no-referrer'),('exam-print','Omega exam scripts','no-referrer')):
    ep=open(S+'/'+name+'.html').read().replace('@@STATS_URL@@',STATS_URL)
    ep=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="'+desc)+ep+'</html>\n'
    open(OUT+'/'+name+'.html','w').write(csp(ep, GS, None, ref, scripts=KXS+"katex.min.js", styles=KXS+"katex.min.css", fonts=KXS+"fonts/"))
# ---- Term revision worksheets: worksheets/revision.html?g=9|10 (exam mode, solutions, practice, paper upload).
#      Questions and solutions: source/worksheets/revision/g<grade>-term1.json. The paper worksheets (PDF) are copied next to the page.
import json, shutil
RV=S+'/worksheets/revision'; os.makedirs(OUT+'/worksheets/revision',exist_ok=True)
rev={}
for f in sorted(os.listdir(RV)):
    if f.endswith('.json'): d=json.load(open(RV+'/'+f)); rev[d['grade']]=d
    elif f.endswith('.pdf'): shutil.copyfile(RV+'/'+f, OUT+'/worksheets/revision/'+f)
rp=open(S+'/revision.html').read().replace('/*@@REV@@*/{}',json.dumps(rev,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'),1)
rp=rp.replace('@@STATS_URL@@',STATS_URL).replace('@@LOGO@@',logo)
i=rp.rfind('</body>'); rp=rp[:i]+report+rp[i:]
rp=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="Omega Term 1 revision: real exam practice with step-by-step solutions').replace('href="favicon.svg"','href="../favicon.svg"').replace('href="logo.png"','href="../logo.png"').replace('href="apple-touch-icon.png"','href="../apple-touch-icon.png"')+rp+'</html>\n'
open(OUT+'/worksheets/revision.html','w').write(csp(add_translate(add_calc(rp,'../')), j(GS,GT_NET), None, "strict-origin-when-cross-origin", scripts=j(KXS+"katex.min.js",GT_JS), styles=j(KXS+"katex.min.css",GT_CSS), fonts=KXS+"fonts/", imgs=GT_IMG, inline=True))
# ---- Worksheet builder (contributors upload lessons, edit drafts): build.html
bp=open(S+'/build.html').read().replace('@@STATS_URL@@',STATS_URL).replace('/*@@SHARED_CSS@@*/',css,1).replace('@@LOGO@@',logo)
bp=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="Omega Worksheet builder').replace('<meta name="apple-mobile-web-app-title" content="Omega">','<meta name="apple-mobile-web-app-title" content="Omega">')+bp+'</html>\n'
open(OUT+'/build.html','w').write(csp(bp, GS, None, "no-referrer"))
# ---- Built worksheets (Worksheet builder): one page shows any approved worksheet, worksheets/w.html?id=…
lv=open(S+'/worksheet-live.html').read().replace('@@STATS_URL@@',STATS_URL)
late='<template id="ws-late">'+kit.replace('@@QR@@','').replace('@@URL@@','')+report+'</template>'
lv=lv.replace('<!--@@LATE@@-->',late,1).replace('/*@@QRLIB@@*/',open(S+'/vendor/qrcode.js').read(),1)
open(OUT+'/worksheets/w.html','w').write(csp(add_translate(add_calc(lv,'../')), j(GS,GT_NET), None, "strict-origin-when-cross-origin", scripts=GT_JS, styles=GT_CSS, imgs=GT_IMG, inline=True))
# ---- Teacher sign-in (Sign in with Google) + worksheet results dashboard
qrlib=open(S+'/vendor/qrcode.js').read()   # QR Code Generator by Kazuhiko Arase (MIT licence, header kept), for class-code QR codes
tp=landing(open(S+'/teacher.html').read()).replace('@@STATS_URL@@',STATS_URL).replace('/*@@GRADES@@*/',grades,1)
tp=tp.replace('/*@@SHARED_CSS@@*/',css,1).replace('<!--@@SPRITE@@-->',sprite,1).replace('@@LOGO@@',logo)
tp=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="Omega for teachers: share worksheets and see results').replace('<meta name="apple-mobile-web-app-title" content="Omega">','<meta name="apple-mobile-web-app-title" content="Omega">')+tp.replace('</style>\n','</style>\n</head>\n<body class="signed-out">\n',1).replace('<script>\n(function(){','<script>\n'+qrlib+'\n</script>\n<script>\n(function(){',1)+'</body>\n</html>\n'
open(OUT+'/teacher.html','w').write(csp(add_calc(tp,''), GS, None, "strict-origin-when-cross-origin"))   # login is by emailed code: no third-party scripts
# ---- Join a worksheet (students type or scan a class code)
jp=landing(open(S+'/join.html').read()).replace('/*@@GRADES@@*/',grades,1).replace('@@STATS_URL@@',STATS_URL).replace('@@LOGO@@',logo)
jp=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="Join your class on Omega with the code from your teacher').replace('<meta name="apple-mobile-web-app-title" content="Omega">','<meta name="apple-mobile-web-app-title" content="Omega">')+jp+'</html>\n'
open(OUT+'/join.html','w').write(csp(jp, GS, None, "strict-origin-when-cross-origin"))
print('worksheets:',len([f for f in os.listdir(S+'/worksheets') if f.endswith('.html')]))
# ---- Omega Mastery (mastery.html): adaptive skill practice (HMH lessons, Grade 8/9/Calculus), placement diagnostic, and a teacher
#      dashboard for MAP Growth RIT scores. Everything stays in the browser (localStorage). Code: source/mastery/ (engine.js = question
#      generators and mastery score, i18n.js = Persian/Russian/Arabic/Urdu/Hindi, teacher.js = dashboard + progress codes, app.js = screens).
mj="(function(){\n"+"\n".join(open(S+'/mastery/'+f).read() for f in ('engine.js','i18n.js','mapskills.js','i18n_map.js','model.js','teacher.js','app.js')).replace('</script','<\\/script').replace('@@STATS_URL@@',STATS_URL)+"\n})();"
mp=open(S+'/mastery.html').read().replace('/*@@QRLIB@@*/',open(S+'/vendor/qrcode.js').read(),1).replace('/*@@MASTERY_JS@@*/',mj,1).replace('/*@@SHARED_CSS@@*/',css,1).replace('<!--@@SPRITE@@-->',sprite,1).replace('@@LOGO@@',logo)
mp=head.replace('content="Omega SAT: free adaptive Digital SAT practice','content="Omega Mastery: free adaptive maths practice with a placement diagnostic and a MAP-aligned teacher dashboard')+mp.replace('</style>\n','</style>\n</head>\n<body>\n',1)+'</body>\n</html>\n'
KXM="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/"
open(OUT+'/mastery.html','w').write(csp(add_fx(add_calc(mp,'')), GS, None, "strict-origin-when-cross-origin", scripts=KXM+"katex.min.js https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js", styles=KXM+"katex.min.css", fonts=KXM+"fonts/"))
# ---- home-screen video pop-up: its poster, in assets/popup/
os.makedirs(OUT+'/assets/popup',exist_ok=True)
for f in os.listdir(S+'/media/popup'): shutil.copyfile(S+'/media/popup/'+f, OUT+'/assets/popup/'+f)
# ---- Future Ready (world news, problems, career paths with free courses): future.html + its poster/video in assets/future/
os.makedirs(OUT+'/assets/future',exist_ok=True)
for f in os.listdir(S+'/media/future'): shutil.copyfile(S+'/media/future/'+f, OUT+'/assets/future/'+f)
open(OUT+'/future.html','w').write(csp(open(S+'/future.html').read(), "", None, "strict-origin-when-cross-origin"))
# ---- Careers after Grade 12 (UAE careers, majors, universities, scholarship finder): careers.html, with the Translate button for ELLs
open(OUT+'/careers.html','w').write(csp(add_translate(open(S+'/careers.html').read()), GT_NET, None, "strict-origin-when-cross-origin", scripts=GT_JS, styles=GT_CSS, imgs=GT_IMG, inline=True))
# ---- Omega Live: live quizzes on the board (live.html, teachers) and on phones (play.html, students), in real time through Firebase.
#      Questions: source/live/bank.json (multiple-choice questions of every worksheet; rebuild it with: python3 tools/live_bank.py)
#      Firebase project: source/live/firebase.json (apiKey + databaseURL). Set-up steps: HANDOVER.md → Omega Live.
LV=S+'/live'; fbc=json.load(open(LV+'/firebase.json'))
fbjs=open(LV+'/fb.js').read().replace('@@FBCONF@@',json.dumps({k:v for k,v in fbc.items() if v},separators=(',',':')))
livecss=open(LV+'/live.css').read()
shutil.copyfile(LV+'/bank.json',OUT+'/live-bank.json')
from urllib.parse import urlsplit
def origin(u): x=urlsplit(u); return x.scheme+'://'+x.netloc if x.netloc else ''
FBNET=j(origin(fbc.get('databaseURL','')), fbc.get('authURL') and origin(fbc['authURL']) or "https://identitytoolkit.googleapis.com", fbc.get('tokenURL') and origin(fbc['tokenURL']) or "https://securetoken.googleapis.com")
for name in ('live','play'):
    h=open(LV+'/'+name+'.html').read().replace('/*@@LIVECSS@@*/',livecss,1).replace('/*@@FBJS@@*/',fbjs,1).replace('/*@@QRLIB@@*/',qrlib,1)
    open(OUT+'/'+name+'.html','w').write(csp(h, FBNET, None, "strict-origin-when-cross-origin", scripts=KXS+"katex.min.js "+KXS+"contrib/auto-render.min.js", styles=KXS+"katex.min.css", fonts=KXS+"fonts/"))
adm=open(S+'/admin.html').read()
open(OUT+'/admin.html','w').write(csp(adm, GS, None, "no-referrer"))   # private usage dashboard (needs the admin key)
r=open(OUT+'/README.md').read()
open(OUT+'/README.md','w').write(r)
print('built',len(qs))

# ---- Speed pass over every page: local fonts, minified code, service worker (source/perf.py)
import perf; perf.optimise(OUT,S)
