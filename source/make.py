# Builds the Pixtresor website. Edit the settings below, then run: python3 make.py
BASE="https://mokdad-dev7.github.io/Pixtresor/"  # the site's final address
ENDPOINT="https://formspree.io/f/xaejlkyw"                                       # sign-up form link
NAME="Pixtresor"
LISTED=True   # True lets Google list the site; switch on once the name is final
import html,json,math,os,shutil
from text import L
from guide2 import G2
from guide3 import G3
import hashlib
e=html.escape; N=18
A="https://support.apple.com/"; K="https://support.getkeepsafe.com/hc/en-us/articles/"
# each guide: web folder, photo, sources, text by language
GUIDES=[("new-iphone/","08",[(A+"104987","Apple: Hidden album"),(A+"108770","Apple: iCloud Backup"),(A+"102325","Apple: Missing information")],{k:dict(t=d["gt"],d=d["gd"],i=d["gi"],s=d["gs"],n="") for k,d in L.items()}),
 ("keepsafe-photos-not-opening/","09",[(A+"119876","Apple: App won’t open"),(K+"210730763-What-is-Space-Saver","Keepsafe: Space Saver"),(K+"209134126-How-do-I-transfer-photos-to-a-new-phone","Keepsafe: New phone"),(K+"360034346972-Not-Receiving-Access-Codes","Keepsafe: Access codes"),(K+"210730823--Is-there-a-real-person-who-can-help-me","Keepsafe: Support")],G2),
 ("export-keepsafe-photos/","03",[(K+"360035023472-Exporting-Photos-from-Photo-Vault","Keepsafe: Exporting photos"),(K+"209134146-How-do-I-turn-Space-Saver-off","Keepsafe: Space Saver off"),(A+"104987","Apple: Hidden album")],G3)]
CSS="""@font-face{font-family:DMS;src:url(dm.woff) format('woff');font-weight:100 1000;font-display:swap}
:root{color-scheme:dark;--bg:#0c0e10;--ink:#f3f6f6;--dim:#a9b3b5;--line:#2a3033;--lake:#62d5cd}
*{box-sizing:border-box;min-width:0}html{background:var(--bg)}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 DMS,"Hiragino Sans","Noto Sans JP","Geeza Pro","Noto Sans Arabic",system-ui,sans-serif;overflow-x:clip}
[hidden]{display:none!important}img{display:block}h1,h2,h3,p,ol{margin:0}h1,h2{font-weight:600;letter-spacing:-.025em;text-wrap:balance}h1{font-size:clamp(38px,5.2vw,68px);line-height:1.04}h2{font-size:clamp(30px,4.2vw,52px);line-height:1.1}h3{font-size:20px;line-height:1.35;font-weight:600}
:lang(ar) :is(h1,h2),:lang(ja) :is(h1,h2){letter-spacing:0;line-height:1.28}:lang(ja) h1{font-size:clamp(32px,4.2vw,54px)}:lang(ja) :is(h1,h2,h3){word-break:auto-phrase}:lang(de) h1{font-size:clamp(35px,4.6vw,60px)}
.w{max-width:1240px;margin:auto;padding-inline:22px}.dim{color:var(--dim)}a{color:inherit;text-underline-offset:4px}
button,.btn{font:inherit;font-weight:600;min-height:48px;padding:10px 22px;border:0;border-radius:10px;background:#fff;color:#0c0e10;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;gap:10px}button.q{background:#1c2124;color:#fff}button svg{flex:none}
:focus-visible{outline:3px solid var(--lake);outline-offset:3px}
.see{display:block;background:var(--lake);color:#0c0e10;text-align:center;padding:10px;font-weight:600}
.top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:2px 20px;padding-block:14px}.logo{font-weight:700;font-size:21px;letter-spacing:-.03em;text-decoration:none;display:flex;gap:9px;align-items:center;min-height:44px}.langs{display:flex;flex-wrap:wrap;gap:0 16px;font-size:15px}.langs a{color:var(--dim);text-decoration:none;min-height:44px;display:flex;align-items:center}.langs a[aria-current]{color:#fff;font-weight:600}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.12fr);gap:24px;align-items:center;padding-block:12px 72px}.hero p{font-size:19px;margin:22px 0 30px;max-width:31em}
.stage{text-align:center}.globe{aspect-ratio:1;container-type:size;position:relative;perspective:1300px;touch-action:pan-y;cursor:grab;user-select:none;-webkit-user-select:none;max-width:620px;margin:auto}.globe:active{cursor:grabbing}
.spin{position:absolute;inset:0;transform-style:preserve-3d}.k{position:absolute;left:50%;top:50%;width:32cqw;height:24cqw;margin:-12cqw 0 0 -16cqw;border-radius:6px;overflow:hidden;background:#1a1f21 var(--noise);background-size:cover;transform:rotateY(var(--y)) translateY(calc(var(--r)*25cqw)) translateZ(34.6cqw)}.k img{filter:grayscale(1)}
.k img,.focus img{width:100%;height:100%;object-fit:cover;transition:opacity .5s;transition-delay:var(--d,0s);pointer-events:none}.shut .k img,.shut .focus img{opacity:0}
.focus{position:absolute;left:33%;top:27.5%;width:34%;height:45%;border-radius:10px;overflow:hidden;background:#1a1f21 var(--noise);background-size:cover;box-shadow:0 18px 70px #000d}.focus svg{position:absolute;inset:0;margin:auto;opacity:0;transition:opacity .4s .3s;filter:drop-shadow(0 2px 14px #000)}.shut .focus svg{opacity:1}
.stage .cap{font-weight:600;margin:6px auto 0}.stage small{display:block;margin-bottom:14px}small{font-size:15px;color:var(--dim)}
section.s{padding-block:88px;border-top:1px solid var(--line)}.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:56px;align-items:center}.s p{margin-top:18px;max-width:34em}.s .btn,.s button{margin-top:26px}
.pile{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}.dr{display:none;grid-template-columns:9.4em 1fr;gap:14px;align-items:center;border-top:1px solid var(--line);padding-block:14px;font-weight:600}.dr:first-of-type{border:0}.dr>div{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}.on .dr{display:grid}.on .pile{display:none}.demo{min-height:330px;align-content:center;display:grid}
.t{aspect-ratio:3/4;border-radius:7px;overflow:hidden;position:relative;background:#222}.t>*{width:100%;height:100%;object-fit:cover;display:block}.t i{position:absolute;inset:0;margin:auto;width:34px;height:34px;border-radius:50%;background:#fff}.t i::after{content:"";position:absolute;left:13px;top:10px;border:7px solid transparent;border-left:11px solid #0c0e10;border-right:0}
.strip{display:grid;grid-template-columns:repeat(10,1fr);gap:12px;margin-top:40px}.strip .t img{filter:grayscale(1) brightness(.5);transition:filter .35s}.strip .ok img{filter:none}.strip .ok::after{content:"";position:absolute;right:8px;bottom:8px;width:24px;height:24px;border-radius:50%;background:var(--lake) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230c0e10' stroke-width='3'%3E%3Cpath d='m7 12.5 3.5 3.5L17 9'/%3E%3C/svg%3E")}
.row{display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center;margin-top:26px}.row button{margin:0}.row p{margin:0;font-weight:600;font-size:20px;color:var(--lake)}
.river{border-radius:12px;width:100%;height:auto}.keep{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)}.keep .river{order:-1}
.light{background:#eef4f4;color:#0c0e10}.light .w{padding-block:84px}.pr{display:flex;flex-wrap:wrap;gap:12px 60px;align-items:end;justify-content:space-between;padding-bottom:52px}.big{font-size:clamp(34px,5.6vw,72px);line-height:1.08;font-weight:600;letter-spacing:-.035em;margin-top:8px}:lang(ar) .big,:lang(ja) .big{letter-spacing:0}
.fg{display:grid;grid-template-columns:repeat(3,1fr);gap:36px;border-top:1px solid #c3d0d0;padding-top:40px}.fg p{margin-top:8px;color:#3b4749}
.guide+.guide{margin-top:44px}.srcs+.srcs{margin-top:14px}.guide{display:grid;grid-template-columns:minmax(0,260px) minmax(0,1fr);gap:36px;align-items:center;text-decoration:none}.guide .t{aspect-ratio:4/3}.guide b{display:block;font-weight:600;font-size:clamp(23px,2.8vw,34px);line-height:1.2;text-decoration:underline;text-decoration-thickness:2px;margin-bottom:10px}
.join{padding-block:96px}form{display:flex;flex-wrap:wrap;gap:12px;margin:28px 0 10px;align-items:end}form button{margin:0!important}label{display:grid;gap:8px;font-weight:600;flex:1 1 280px;max-width:440px}input{font:inherit;min-height:48px;padding:10px 14px;border:1px solid #667376;border-radius:10px;background:#15191b;color:#fff}.msg{font-weight:600;min-height:1.6em;margin:0!important;color:var(--lake)}
.stick{position:fixed;z-index:9;inset-inline-end:24px;bottom:calc(20px + env(safe-area-inset-bottom,0px));background:var(--lake);min-height:54px;padding-inline:26px;box-shadow:0 8px 34px #000c;visibility:hidden;opacity:0;transform:translateY(24px);transition:opacity .25s,transform .25s,visibility .25s}.stick.show{visibility:visible;opacity:1;transform:none}
.gp footer{padding-bottom:100px}
footer{border-top:1px solid var(--line);padding-block:26px;color:var(--dim);font-size:15px}
.art{max-width:760px;margin:auto;padding:40px 22px 90px}.art h1{font-size:clamp(34px,5vw,54px)}.art>p{font-size:19px;margin-top:20px}.art ol{list-style:none;padding:0;margin:44px 0;counter-reset:n}.art li{counter-increment:n;display:grid;grid-template-columns:46px minmax(0,1fr);border-top:1px solid var(--line);padding-block:24px}.art li::before{content:counter(n);font-size:26px;font-weight:600;color:var(--lake);line-height:1.1}.art li p{margin-top:6px;color:#cbd3d4}.art .btn{margin-top:26px}.srcs{font-size:15px;color:var(--dim)}
@media(max-width:860px){.stick{inset-inline:16px;text-align:center}.hero{grid-template-columns:1fr;padding-bottom:52px;gap:26px}.hero p{font-size:18px;margin:16px 0 22px}.two,.keep{grid-template-columns:1fr;gap:34px}section.s,.light .w,.join{padding-block:60px}.strip{grid-template-columns:repeat(5,1fr);gap:8px}.fg{grid-template-columns:1fr;gap:26px}.guide{grid-template-columns:1fr;gap:20px}.dr{grid-template-columns:1fr;gap:10px}.demo{min-height:0}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""
PAD='<svg width="{0}" height="{0}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
def globe(a):
    out=[];n=0
    for row in (-1,0,1):
        for j in range(7):
            i=n*5%(N-1)+2; n+=1
            out.append(f'<div class="k" data-i="{i}" data-o="{360/7*j:.2f}" style="--y:{360/7*j:.2f}deg;--r:{row};--d:{n%7*.06:.2f}s"><img src="{a}img/{i:02}.jpg" alt="" width="240" height="320"></div>')
    return "".join(out)
def shot(i):
    if i%3==0: b="".join(f'<rect x="{8 if j%2 else 20}" y="{16+j*12}" width="{32 if j%2 else 32}" height="8" rx="4" fill="{"#dfe4e6" if j%2 else "#2e8bff"}"/>' for j in range(5)); c="#fff"
    elif i%3==1: c="#dcebd8"; b='<path d="M0 30 60 14M18 80 34 8M0 62 60 48" stroke="#fff" stroke-width="5"/><path d="M12 80 27 45 47 40 52 12" stroke="#2e8bff" stroke-width="3" fill="none"/><circle cx="52" cy="13" r="5" fill="#e5483b"/>'
    else: c="#f6f6f3"; b='<rect x="14" y="12" width="32" height="5" fill="#333"/>'+"".join(f'<rect x="10" y="{25+j*8}" width="{20+j*5%9}" height="3" fill="#999"/><rect x="42" y="{25+j*8}" width="8" height="3" fill="#555"/>' for j in range(5))+'<rect x="10" y="67" width="40" height="6" fill="#333"/>'
    return f'<svg viewBox="0 0 60 80" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="60" height="80" fill="{c}"/><path d="M6 6h12M46 6h8" stroke="#555" stroke-width="2"/>{b}</svg>'
def pile(a):
    im=iter((4,10,3,14,2,7,11)); o=""
    for i,k in enumerate("ph sc vi sc ph sc ph vi sc ph sc ph".split()):
        o+=f'<div class="t" data-k="{k}">'+(shot(i) if k=="sc" else f'<img src="{a}img/{next(im):02}.jpg" alt="" loading="lazy" width="240" height="320">'+("<i></i>" if k=="vi" else ""))+"</div>"
    return o
def top(k,home,link,g=""): return f'<header class="w top"><a class="logo" href="{home}" data-go="{k}">{PAD.format(20)}{NAME}</a><nav class="langs" data-g="{g}">'+"".join(f'<a href="{link(x)}" lang="{x}" hreflang="{x}" data-go="{x}"{" aria-current=page" if x==k else ""}>{L[x]["label"]}</a>' for x in L)+'</nav></header>'
def foot(d): return f'<footer><div class="w">{NAME} · <a href="https://unsplash.com/license">{e(d["cr"])}</a></div></footer>'
def landing(k,a,link,guide):
    d=L[k]; card=lambda q:"".join(f"<div><h3>{e(x)}</h3><p>{e(y)}</p></div>" for x,y in q)
    return f'''<div class="page" id="p-{k}" lang="{k}" dir="{d["dir"]}">{top(k,link(k),link)}
<main><div class="w hero"><div><h1>{e(d["h1"])}</h1><p class="dim">{e(d["sub"])}</p><a class="btn" href="#join-{k}">{e(d["cta"])}</a></div>
<div class="stage"><div class="globe" dir="ltr"><div class="spin">{globe(a)}</div><div class="focus"><img src="{a}img/lake.jpg" alt="" width="660" height="880">{PAD.format(64)}</div></div><p class="cap" role="status" data-o="{e(d["oc"])}" data-c="{e(d["cc"])}">{e(d["oc"])}</p><small>{e(d["drag"])}</small><button type="button" class="q lock" data-a="{e(d["lock"])}" data-b="{e(d["unlock"])}">{PAD.format(20)}<span>{e(d["lock"])}</span></button></div></div>
<section class="s"><div class="w two"><div><h2>{e(d["sh"])}</h2><p class="dim">{e(d["sp"])}</p><button type="button" class="sort" data-a="{e(d["sort"])}" data-b="{e(d["again"])}">{e(d["sort"])}</button></div><div class="demo"><div class="pile">{pile(a)}</div>{"".join(f'<div class="dr" data-d="{x}"><span>{e(d[x])}</span><div></div></div>' for x in ("ph","sc","vi"))}</div></div></section>
<section class="s"><div class="w bk"><h2>{e(d["bh"])}</h2><p class="dim">{e(d["bp"])}</p><div class="strip">{"".join(f'<div class="t"><img src="{a}img/{i:02}.jpg" alt="" loading="lazy" width="240" height="320"></div>' for i in (1,12,5,3,9,15,2,11,18,6))}</div><div class="row"><button type="button" class="test">{e(d["bb"])}</button><p role="status" data-r="{e(d["br"])}"></p></div><p><small>{e(d["bs"])}</small></p></div></section>
<section class="s"><div class="w two keep"><div><h2>{e(d["kh"])}</h2><p class="dim">{e(d["kp"])}</p></div><img class="river" src="{a}img/river.jpg" alt="" loading="lazy" width="773" height="438"></div></section>
<section class="light"><div class="w"><div class="pr"><div><h3>{e(d["ph2"])}</h3><p class="big">{e(d["price"])}</p></div><p>{e(d["alt"])}</p></div><div class="fg">{card(d["faq"])}</div></div></section>
<section class="s guides" style="border:0">{"".join(f'<a class="w guide" href="{guide+sl}" data-go="{k}-g{n}"><span class="t"><img src="{a}img/{im}.jpg" alt="" loading="lazy" width="240" height="320"></span><span><b>{e(T[k]["t"])}</b><span class="dim">{e(T[k]["d"])}</span></span></a>' for n,(sl,im,_,T) in enumerate(GUIDES))}</section>
{join(k)}</main>{foot(d)}<a class="btn stick" href="#join-{k}">{e(d["cta"])}</a></div>'''
def join(k):
    d=L[k]; return f'<section class="s join" id="join-{k}"><div class="w"><h2>{e(d["eh"])}</h2><form data-ok="{e(d["ok"])}" data-bad="{e(d["bad"])}" data-off="{e(d["off"])}"><label>{e(d["el"])}<input id="mail-{k}" type="email" name="email" autocomplete="email" required dir="ltr"></label><button>{e(d["eb"])}</button></form><p class="msg" role="status"></p><small>{e(d["en"])}</small></div></section>'
def guide(k,home,link,n):
    d=L[k]; sl,im,src,T=GUIDES[n]; g=T[k]; sep=" · "
    return f'''<div class="page gp" id="p-{k}-g{n}" lang="{k}" dir="{d["dir"]}">{top(k,home,link,f"-g{n}")}<main class="art"><h1>{e(g["t"])}</h1><p>{e(g["i"])}</p><ol>{"".join(f"<li><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>" for a,b in g["s"])}</ol>{f"<p class='srcs'>{e(g['n'])}</p>" if g["n"] else ""}<p class="srcs">{e(d["src"])}: <span dir="ltr">{sep.join(f'<a href="{u}">{e(x)}</a>' for u,x in src)}</span></p><a class="btn" href="{home}" data-go="{k}">{e(d["home"])}</a></main>{foot(d)}<a class="btn stick" href="{home if home[0]!="#" else ""}#join-{k}" data-go="{k}" data-join="{k}">{e(d["cta"])}</a></div>'''
JS="""{const ENDPOINT=%s,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const c=document.createElement('canvas');c.width=18;c.height=24;const x=c.getContext('2d');for(let i=0;i<432;i++){const v=Math.random();x.fillStyle=`rgb(${20+v*50},${32+v*92},${36+v*92})`;x.fillRect(i%%18,i/18|0,1,1)}
document.documentElement.style.setProperty('--noise',`url(${c.toDataURL()})`);
document.querySelectorAll('.globe').forEach(g=>{const sp=g.querySelector('.spin'),ks=[...g.querySelectorAll('.k')].map(n=>({n,a:n.dataset.a*Math.PI/180,o:+n.dataset.o})),f=g.querySelector('.focus img'),st=g.closest('.stage'),b=st.querySelector('.lock'),cap=st.querySelector('.cap');
let r=0,v=0,drag=null,moved=0,seen=true,last=0;
const draw=()=>{sp.style.transform=`rotateX(-14deg) rotateY(${r}deg)`;for(const k of ks){const z=Math.cos((k.o+r)*Math.PI/180);k.n.style.opacity=(.16+.84*Math.pow((z+1)/2,1.2)).toFixed(2)}};
const loop=t=>{const dt=Math.min(50,t-last);last=t;if(seen&&g.offsetParent&&!drag){r+=dt*(calm?0:.007)+v;v*=.94;if(!calm||Math.abs(v)>.01)draw()}requestAnimationFrame(loop)};
new IntersectionObserver(q=>seen=q[0].isIntersecting).observe(g);draw();requestAnimationFrame(loop);
g.onpointerdown=e=>{drag=e.clientX;moved=0;v=0};addEventListener('pointermove',e=>{if(drag===null)return;const d=e.clientX-drag;drag=e.clientX;moved+=Math.abs(d);r+=v=d*.35;draw()});
addEventListener('pointercancel',()=>drag=null);addEventListener('pointerup',()=>drag=null);
g.onclick=e=>{const k=e.target.closest('.k');if(k&&moved<6)f.src=f.src.replace(/[^/]+$/,k.dataset.i.padStart(2,'0')+'.jpg')};
b.onclick=()=>{const s=st.classList.toggle('shut');b.querySelector('span').textContent=s?b.dataset.b:b.dataset.a;cap.textContent=s?cap.dataset.c:cap.dataset.o}});
document.querySelectorAll('.stick').forEach(b=>{const p=b.closest('.page'),a=p.querySelector('.hero .btn')||p.querySelector('h1'),z=p.querySelector('.join');let past=false,end=false;const set=()=>b.classList.toggle('show',past&&!end);
new IntersectionObserver(q=>{const n=q.at(-1);past=!n.isIntersecting&&n.boundingClientRect.top<0;set()}).observe(a);if(z)new IntersectionObserver(q=>{const n=q.at(-1);end=n.isIntersecting||n.boundingClientRect.top<0&&n.boundingClientRect.height>0;set()}).observe(z)});
document.querySelectorAll('.two:not(.keep)').forEach(s=>{const d=s.querySelector('.demo'),b=s.querySelector('.sort'),pile=d.querySelector('.pile'),all=[...pile.children];
b.onclick=()=>{const at=new Map(all.map(t=>[t,t.getBoundingClientRect()])),on=d.classList.toggle('on');all.forEach(t=>(on?d.querySelector('[data-d='+t.dataset.k+'] div'):pile).append(t));b.textContent=on?b.dataset.b:b.dataset.a;
if(!calm)all.forEach((t,i)=>{const a=at.get(t),z=t.getBoundingClientRect();if(z.width)t.animate([{transformOrigin:'0 0',transform:`translate(${a.x-z.x}px,${a.y-z.y}px) scale(${a.width/z.width})`},{transformOrigin:'0 0',transform:'none'}],{duration:520,delay:i*20,easing:'cubic-bezier(.2,.8,.2,1)',fill:'backwards'})})}});
document.querySelectorAll('.bk').forEach(s=>{const b=s.querySelector('.test'),m=s.querySelector('[data-r]'),t=[...s.querySelectorAll('.strip .t')];b.onclick=()=>{b.disabled=true;m.textContent='';t.forEach(n=>n.classList.remove('ok'));t.forEach((n,i)=>setTimeout(()=>{n.classList.add('ok');if(i===t.length-1){m.textContent=m.dataset.r;b.disabled=false}},calm?0:180*(i+1)))}});
document.querySelectorAll('form').forEach(f=>f.onsubmit=async ev=>{ev.preventDefault();const m=f.nextElementSibling;if(!ENDPOINT){m.textContent=f.dataset.off;return}
try{const r=await fetch(ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({email:f.email.value,language:f.closest('.page').lang})});if(!r.ok)throw 0;m.textContent=f.dataset.ok;f.reset()}catch{m.textContent=f.dataset.bad}});
%s}"""
def write(p,s): os.makedirs(os.path.dirname(p) or ".",exist_ok=True); open(p,"w").write(s)
P=lambda k:"" if k=="en" else k+"/"
shutil.rmtree("site",ignore_errors=True); shutil.copytree("src","site"); write("site/style.css",CSS)
urls=[]
for k,d in L.items():
  for gi,sl in enumerate([""]+[g[0] for g in GUIDES]):
    here=P(k)+sl; a="../"*here.count("/"); link=lambda x:(a+P(x)+sl) or "./"
    t,ds=(d["title"],d["desc"]) if not sl else (GUIDES[gi-1][3][k]["t"]+" | "+NAME,GUIDES[gi-1][3][k]["d"])
    alts="".join(f'<link rel="alternate" hreflang="{x}" href="{BASE}{P(x)}{sl}">' for x in L)+f'<link rel="alternate" hreflang="x-default" href="{BASE}{sl}">'
    see=json.dumps({x:[L[x]["see"],link(x)] for x in L if x!=k},ensure_ascii=False)
    js=JS%(json.dumps(ENDPOINT),"const S="+see+",l=(navigator.languages||[]).map(x=>x.slice(0,2)).find(x=>x==='"+k+"'||S[x]);if(l&&S[l]){const a=document.createElement('a');a.className='see';a.lang=l;a.href=S[l][1];a.textContent=S[l][0];document.body.prepend(a)}")
    b=guide(k,(a+P(k)) or "./",link,gi-1) if sl else landing(k,a,link,a+P(k))
    write(f"site/{here}index.html",f'<!DOCTYPE html><html lang="{k}" dir="{d["dir"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t)}</title><meta name="description" content="{e(ds)}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(ds)}"><meta property="og:image" content="{BASE}img/lake.jpg"><meta name="theme-color" content="#0c0e10">{"" if LISTED else "<meta name=\"robots\" content=\"noindex\">"}<link rel="canonical" href="{BASE}{here}">{alts}<link rel="stylesheet" href="{a}style.css?v={hashlib.md5(CSS.encode()).hexdigest()[:8]}"></head><body>{b}<script>{js}</script></body></html>'); urls.append(BASE+here)
write("site/sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc></url>" for u in urls)+"</urlset>")
write("site/pages.txt","\n".join(urls)+"\n")
shutil.rmtree("preview",ignore_errors=True); shutil.copytree("src","preview")
g="".join(landing(k,"",lambda x:"#p-"+x,"#")+"".join(guide(k,"#p-"+k,lambda x:"#p-"+x,n) for n in range(len(GUIDES))) for k in L)
g=g.replace('<div class="page','<div hidden class="page').replace('<div hidden class="page','<div class="page',1)
sw="const V=[...document.querySelectorAll('.page')];document.querySelectorAll('[data-go]').forEach(a=>a.onclick=ev=>{ev.preventDefault();const k=a.dataset.go+(a.closest('[data-g]')?.dataset.g||'');V.forEach(p=>p.hidden=p.id!=='p-'+k);if(a.dataset.join)document.getElementById('join-'+a.dataset.join).scrollIntoView();else scrollTo(0,0)});"
write("preview/index.html",f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pixtresor site</title><meta name="claude:search" content="Preview of the landing page for Pixtresor, a planned iPhone photo vault app. Dark page with a turning globe of photos that can be locked, a screenshot-sorting demo, a backup test demo, planned price, questions, a sign-up form and a guide to moving photos to a new iPhone. In English, French, German, Japanese and Arabic."><style>{CSS}</style></head><body>{g}<script>{JS%(json.dumps(""),sw)}</script>{open("hot.txt").read() if os.path.exists("hot.txt") else ""}</body></html>')
