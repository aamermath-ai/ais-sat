/* Omega service worker (written by source/perf.py): keeps the main pages on the device so they open instantly.
   Pages and files are shown from the device at once and refreshed in the background; a new build changes V, which
   downloads the new pages and clears the old ones. Private pages, other websites and videos always use the network. */
const V="omega-1114f1011acb",PRE=["./", "index.html", "worksheets.html", "act.html", "careers.html", "future.html", "favicon.svg"],SKIP=/\/(admin|build)\.html$|\.mp4$/;
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>Promise.all(PRE.map(u=>fetch(new Request(u,{cache:"reload"})).then(r=>{if(r.ok&&!r.redirected)return c.put(u,r);}).catch(()=>{})))).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith("omega-")).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{
  const r=e.request;if(r.method!=="GET"||r.headers.has("range"))return;
  const u=new URL(r.url);if(u.origin!==location.origin||SKIP.test(u.pathname))return;
  const nav=r.mode==="navigate",key=nav?u.origin+u.pathname:r;
  e.respondWith(caches.open(V).then(async c=>{
    const hit=await c.match(key,{ignoreSearch:nav});
    const net=fetch(r).then(res=>{if(res.ok&&res.type==="basic"&&!res.redirected)c.put(key,res.clone());return res;});
    if(hit){e.waitUntil(net.catch(()=>{}));return hit;}
    return net;
  }));
});
