/* Omega Live: a tiny Firebase client (anonymous sign-in + Realtime Database over REST and server-sent events).
   No Firebase SDK is loaded: every update arrives as a push from Firebase, usually in well under a second. */
const FB=@@FBCONF@@;
const FB_ON=!!(FB.apiKey&&FB.databaseURL);
const FB_AUTH=FB.authURL||"https://identitytoolkit.googleapis.com", FB_TOK=FB.tokenURL||"https://securetoken.googleapis.com";
const LIVE_AUTH="omega-live-auth";
let authP=null;
function authSave(s){try{localStorage.setItem(LIVE_AUTH,JSON.stringify(s));}catch(e){}return s;}
async function fbAuth(force){
  if(authP)return authP;
  authP=(async()=>{
    let s=null;try{s=JSON.parse(localStorage.getItem(LIVE_AUTH)||"null");}catch(e){}
    if(s&&!force&&s.exp>Date.now()+120000)return s;
    if(s&&s.refresh){
      try{const r=await fetch(FB_TOK+"/v1/token?key="+FB.apiKey,{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:"grant_type=refresh_token&refresh_token="+encodeURIComponent(s.refresh)});
        if(r.ok){const j=await r.json();return authSave({uid:j.user_id,token:j.id_token,refresh:j.refresh_token,exp:Date.now()+(+j.expires_in)*1000});}}catch(e){}
    }
    const r=await fetch(FB_AUTH+"/v1/accounts:signUp?key="+FB.apiKey,{method:"POST",headers:{"Content-Type":"application/json"},body:'{"returnSecureToken":true}'});
    const j=await r.json();if(!r.ok)throw new Error((j.error&&j.error.message)||"sign-in");
    return authSave({uid:j.localId,token:j.idToken,refresh:j.refreshToken,exp:Date.now()+(+j.expiresIn)*1000});
  })();
  try{return await authP;}finally{authP=null;}
}
async function fb(method,path,body){
  const a=await fbAuth();
  const r=await fetch(FB.databaseURL.replace(/\/$/,"")+"/"+path+".json?auth="+encodeURIComponent(a.token),{method,body:body===undefined?undefined:JSON.stringify(body)});
  if(r.status===401){const e=new Error("denied");e.denied=true;throw e;}
  if(!r.ok)throw new Error("Firebase "+r.status);
  return r.json();
}
// Keeps a live copy of the data at `path`; onChange(tree) runs after every change. Reconnects by itself.
function fbListen(path,onChange,onState){
  let tree=null,es=null,stopped=false,retry=0,renew=0;
  const set=(p,v)=>{
    const ks=p.split("/").filter(Boolean);
    if(!ks.length){tree=v;return;}
    if(!tree||typeof tree!=="object")tree={};
    let o=tree;for(let i=0;i<ks.length-1;i++){if(!o[ks[i]]||typeof o[ks[i]]!=="object")o[ks[i]]={};o=o[ks[i]];}
    if(v===null)delete o[ks[ks.length-1]];else o[ks[ks.length-1]]=v;};
  async function open(force){
    if(stopped)return;
    let a;try{a=await fbAuth(force);}catch(e){onState&&onState("off");setTimeout(open,2000);return;}
    es&&es.close();
    es=new EventSource(FB.databaseURL.replace(/\/$/,"")+"/"+path+".json?auth="+encodeURIComponent(a.token));
    es.onopen=()=>{retry=0;onState&&onState("on");};
    es.addEventListener("put",e=>{const d=JSON.parse(e.data);set(d.path,d.data);onChange(tree);});
    es.addEventListener("patch",e=>{const d=JSON.parse(e.data);const b=d.path==="/"?"":d.path;for(const k in d.data)set(b+"/"+k,d.data[k]);onChange(tree);});
    const again=f=>{es&&es.close();onState&&onState("off");if(!stopped)setTimeout(()=>open(f),Math.min(4000,300*++retry));};
    es.addEventListener("auth_revoked",()=>again(true));
    es.addEventListener("cancel",()=>again(true));
    es.onerror=()=>{if(es.readyState===2)again(false);else onState&&onState("off");};
    clearTimeout(renew);renew=setTimeout(()=>again(true),Math.max(60000,a.exp-Date.now()-240000));   // new token before the old one runs out
  }
  open(false);
  return {stop(){stopped=true;clearTimeout(renew);es&&es.close();},get data(){return tree;}};
}
// maths: $…$ is typeset by KaTeX; plain fractions like 3/4 become stacked fractions
function texify(el){
  if(!el)return;
  const walk=n=>{for(const c of [...n.childNodes]){
    if(c.nodeType===3&&/\d\s*\/\s*\d/.test(c.nodeValue)&&!/\$/.test(c.nodeValue))c.nodeValue=c.nodeValue.replace(/(^|[^\w.\/$])(-?\d+)\s*\/\s*(\d+)(?![\w\/])/g,(m,a,b,d)=>a+"$\\dfrac{"+b+"}{"+d+"}$");
    else if(c.nodeType===1&&!/^(SVG|svg|SCRIPT|STYLE)$/.test(c.tagName))walk(c);}};
  walk(el);
  const go=()=>{try{window.renderMathInElement(el,{delimiters:[{left:"$$",right:"$$",display:true},{left:"$",right:"$",display:false}],throwOnError:false});}catch(e){}};
  if(window.renderMathInElement)go();else window.addEventListener("load",go,{once:true});
}
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const LETTERS=["A","B","C","D","E","F"];
// points for a right answer: 600, plus up to 400 for speed
function points(ok,ms,dur){if(!ok)return 0;const lim=(dur||30)*1000;return Math.round(600+400*Math.max(0,1-(ms||lim)/lim));}
