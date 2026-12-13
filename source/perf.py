"""Speed pass, run at the end of build.py over every built page:
1. Fonts are served from this site (source/vendor/fonts, copied to /fonts) instead of Google Fonts:
   no extra connections and nothing blocks the first paint (text shows at once, the font swaps in).
2. Inline <script> and <style> code is minified with esbuild (tools/minify.mjs) and the CSP script hashes are recomputed.
3. A service worker (sw.js) keeps the main pages on the device, so repeat visits open instantly and still update.
"""
import os,re,json,hashlib,base64,shutil,subprocess,urllib.parse

PRIVATE=('admin.html','build.html')                     # never cached, no service worker
PRECACHE=['./','index.html','worksheets.html','mastery.html','act.html','careers.html','future.html','favicon.svg']

def _faces(db,families,root):
    css=[];first=None
    for fam in families:
        for f in db.get(fam,[]):
            css.append("@font-face{font-family:'%s';font-style:normal;font-display:swap;font-weight:%s;src:url(%sfonts/%s) format('woff2');unicode-range:%s}"%(fam,f['w'],root,f['f'],f['u']))
            if first is None and '-latin-' in f['f'] and '-latin-ext-' not in f['f']: first=f['f']
    return ''.join(css),first

def _families(query):
    q=urllib.parse.parse_qs(query.replace('&amp;','&'))
    return [v.split(':')[0].replace('+',' ') for v in q.get('family',[])]

def _minify(items,repo):
    """items: list of (kind, code). Returns minified codes (original kept on any failure)."""
    tool=os.path.join(repo,'tools')
    if not os.path.isdir(os.path.join(tool,'node_modules','esbuild')):
        try: subprocess.run(['npm','install','--prefix',tool,'--no-save','--no-audit','--no-fund','esbuild@0.28.2'],check=True,capture_output=True,timeout=300)
        except Exception as e: print('speed: esbuild not available, pages not minified'); return [c for _,c in items]
    try:
        r=subprocess.run(['node',os.path.join(tool,'minify.mjs')],input=json.dumps([{'k':k,'c':c} for k,c in items]),capture_output=True,text=True,check=True,timeout=600)
        out=json.loads(r.stdout)
    except Exception as e:
        print('speed: minify failed, pages not minified',e); return [c for _,c in items]
    res=[]
    for (k,c),m in zip(items,out):
        bad=m is None or re.search(r'</(script|style)',m,re.I) or len(m)>len(c)
        res.append(c if bad else m)
    return res

def _sw_snippet(root):
    return ('<script>(function(){var n=navigator;if(!("serviceWorker"in n)||location.protocol!=="https:")return;'
            'var had=!!n.serviceWorker.controller,used=false,t0=Date.now();'
            '["pointerdown","keydown","touchstart"].forEach(function(e){addEventListener(e,function(){used=true},{once:true,passive:true})});'
            'n.serviceWorker.addEventListener("controllerchange",function(){if(had&&!used&&Date.now()-t0<8000)location.reload()});'
            'addEventListener("load",function(){n.serviceWorker.register("'+root+'sw.js").catch(function(){})})})();</script>')

SW='''/* Omega service worker (written by source/perf.py): keeps the main pages on the device so they open instantly.
   Pages and files are shown from the device at once and refreshed in the background; a new build changes V, which
   downloads the new pages and clears the old ones. Teacher, join and exam pages always load the newest version first. Private pages, other websites and videos always use the network. */
const V="omega-@@V@@",PRE=@@PRE@@,SKIP=/\\/(admin|build)\\.html$|\\.mp4$/,FRESH=/\\/(teacher|join|exam|exam-print|live|play)\\.html$/;
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>Promise.all(PRE.map(u=>fetch(new Request(u,{cache:"reload"})).then(r=>{if(r.ok&&!r.redirected)return c.put(u,r);}).catch(()=>{})))).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith("omega-")).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{
  const r=e.request;if(r.method!=="GET"||r.headers.has("range"))return;
  const u=new URL(r.url);if(u.origin!==location.origin||SKIP.test(u.pathname))return;
  const nav=r.mode==="navigate",key=nav?u.origin+u.pathname:r;
  if(FRESH.test(u.pathname)){e.respondWith(fetch(r).then(res=>{if(res.ok&&!res.redirected){const cp=res.clone();caches.open(V).then(c=>c.put(key,cp));}return res;}).catch(()=>caches.match(key,{ignoreSearch:true})));return;}   // teacher/live pages: always the newest version (device copy only when offline)
  e.respondWith(caches.open(V).then(async c=>{
    const hit=await c.match(key,{ignoreSearch:nav});
    const net=fetch(r).then(res=>{if(res.ok&&res.type==="basic"&&!res.redirected)c.put(key,res.clone());return res;});
    if(hit){e.waitUntil(net.catch(()=>{}));return hit;}
    return net;
  }));
});
'''

def optimise(out,src):
    db=json.load(open(os.path.join(src,'vendor','fonts','fonts.json')))
    os.makedirs(os.path.join(out,'fonts'),exist_ok=True)
    for f in os.listdir(os.path.join(src,'vendor','fonts')):
        if f.endswith('.woff2') or f=='OFL.txt': shutil.copyfile(os.path.join(src,'vendor','fonts',f),os.path.join(out,'fonts',f))
    pages=[]
    for d in ('','worksheets'):
        for f in sorted(os.listdir(os.path.join(out,d) if d else out)):
            if f.endswith('.html'): pages.append(os.path.join(d,f) if d else f)
    docs={}
    for p in pages:
        h=open(os.path.join(out,p),encoding='utf-8').read()
        root='../'*p.count('/')
        # 1. fonts from this site
        h=re.sub(r'<link rel="preconnect" href="https://fonts\.(?:googleapis|gstatic)\.com"[^>]*>\n?','',h)
        fams=[]
        def links(m):
            for fam in _families(m.group(1)):
                if fam not in fams: fams.append(fam)
            return ''
        h=re.sub(r'<link[^>]*href="https://fonts\.googleapis\.com/css2\?([^"]+)"[^>]*>\n?',links,h)
        if fams:
            css,first=_faces(db,fams,root)
            h=h.replace('</head>','<style>'+css+'</style>\n</head>',1)   # no preload: it would compete with the page itself on slow networks
        h=h.replace('font-src https://fonts.gstatic.com',"font-src 'self' https://fonts.gstatic.com",1)
        # 3. service worker on public pages
        if os.path.basename(p) not in PRIVATE and 'Content-Security-Policy' in h:
            h=h.replace("worker-src 'none'","worker-src 'self'",1)
            i=h.rfind('</body>')
            if i>0: h=h[:i]+_sw_snippet(root)+h[i:]
        docs[p]=h
    # 2. minify inline code (one esbuild run for the whole site)
    pat=re.compile(r'<(script|style)>(.*?)</\1>',re.S)
    items=[];where=[]
    for p,h in docs.items():
        for m in pat.finditer(h):
            if m.group(2).strip(): items.append(('js' if m.group(1)=='script' else 'css',m.group(2))); where.append(p)
    mins=iter(_minify(items,os.path.dirname(src)))
    for p,h in docs.items():
        def rep(m):
            if not m.group(2).strip(): return m.group(0)
            return '<'+m.group(1)+'>'+next(mins)+'</'+m.group(1)+'>'
        h=pat.sub(rep,h)
        # recompute the CSP hashes of inline scripts (pages that use hashes rather than 'unsafe-inline')
        m=re.search(r'(script-src )((?:\'sha256-[^\']+\' ?)+)',h)
        if m:
            hs=" ".join("'sha256-"+base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()+"'" for s in re.findall(r"<script>(.*?)</script>",h,re.S))
            h=h[:m.start(2)]+hs+(' ' if m.group(2).endswith(' ') else '')+h[m.end(2):]
        open(os.path.join(out,p),'w',encoding='utf-8').write(h)
    # service worker, versioned by the content of every page
    v=hashlib.sha256(''.join(docs[p] for p in sorted(docs)).encode()).hexdigest()[:12]
    open(os.path.join(out,'sw.js'),'w').write(SW.replace('@@V@@',v).replace('@@PRE@@',json.dumps(PRECACHE)))
    print('speed: %d pages, %d inline blocks minified, fonts local, sw %s'%(len(docs),len(items),v))
