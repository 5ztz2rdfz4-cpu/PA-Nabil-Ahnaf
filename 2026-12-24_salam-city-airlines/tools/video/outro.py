import sys; W='/tmp/claude-0/s/000635512905/scratchpad'; sys.path.insert(0,W+'/logo')
from final import *
GS=open(W+'/npm/x_gsap/package/dist/gsap.min.js').read()
def html(kind,t1,t2):
    ink=C[kind]['light']; word,x0,x1=('CITY',400,640) if kind=='city' else ('AIRLINES',300,740); tg=('LIVE WITH BARAKAH',190,850) if kind=='city' else ('FLY WITH FAITH',240,800)
    gold=CITYG if kind=='city' else unary_union([RIB,FOOT,SW]); let=CITY if kind=='city' else AIR
    P=lambda g,f:f'<path fill="{f}" fill-rule="evenodd" d="{d(g)}"/>'
    lay=lambda i,inner:f'<svg class="l" id="{i}" viewBox="-30 -50 1100 770"><defs>{GL.replace(chr(34)+"g"+chr(34),chr(34)+"g_"+i+chr(34))}</defs>{inner.replace("url(#g)","url(#g_"+i+")")}</svg>'
    G='url(#g)'
    if kind=='city':
        cut=lambda a,b:let.intersection(box(a,-60,b,400)); letters=lay('la',P(cut(-50,776),ink))+lay('lb',P(cut(776,820),ink))+lay('lc',P(cut(820,853),ink))+lay('ld',P(cut(853,1100),ink)); plane=''
    else: letters=lay('la',P(let,ink)); plane=lay('pl',P(PL,G))
    fullsvg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -50 1100 770"><defs>{GL}</defs>{full(kind,ink,False)}</svg>'
    import base64; mask='data:image/svg+xml;base64,'+base64.b64encode(fullsvg.encode()).decode()
    fonts=''.join(f"@font-face{{font-family:M;font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(open(W+f'/fonts/Montserrat-{w}.ttf','rb').read()).decode()})}}" for w in (600,800))
    return f'''<!doctype html><meta charset=utf-8><style>{fonts}
*{{margin:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;overflow:hidden;background:transparent;font-family:M}}
#cream{{position:absolute;inset:0;background:radial-gradient(1300px 900px at 50% 42%,#fdfaf3 0%,#f4ede1 55%,#e9dfcc 100%);clip-path:circle(0% at 50% 50%)}}
#pat{{position:absolute;left:0;top:-40px;width:1920px;height:1200px;opacity:.09}} #arcs{{position:absolute;left:0;bottom:0;width:1920px;height:360px}}
#logo{{position:absolute;left:490px;top:96px;width:940px;height:658px}} .l{{position:absolute;inset:0;width:940px;height:658px;overflow:visible}}
#shine{{position:absolute;inset:0;-webkit-mask-image:url({mask});mask-image:url({mask});-webkit-mask-size:100% 100%;mask-size:100% 100%;background:linear-gradient(105deg,rgba(255,255,255,0) 40%,rgba(255,250,230,.95) 50%,rgba(255,255,255,0) 60%);background-size:300% 100%;background-position:100% 0}}
#raya{{position:absolute;left:0;top:806px;width:1920px;text-align:center}} #r1{{font-weight:800;font-size:30px;letter-spacing:.24em;color:#a77a35;padding-left:.24em}} #orn{{display:block;margin:18px auto 0;width:420px;height:24px}} #r2{{margin-top:12px;font-weight:600;font-size:26px;letter-spacing:.06em;color:#6d6455}}
</style><div id=cream><svg id=pat viewBox="0 0 1920 1200"><defs><pattern id=s width=120 height=120 patternUnits=userSpaceOnUse><path d="M60 4L116 60L60 116L4 60Z" fill=none stroke=#b8873c stroke-width=2 /><path d="M60 30L90 60L60 90L30 60Z" fill=none stroke=#b8873c stroke-width=1.5 /><circle cx=60 cy=60 r=5 fill=#b8873c /></pattern><radialGradient id=f cx=.5 cy=.42 r=.62><stop offset=.38 stop-color=#000 /><stop offset=1 stop-color=#fff /></radialGradient><mask id=m><rect width=1920 height=1200 fill=url(#f) /></mask></defs><rect width=1920 height=1200 fill=url(#s) mask=url(#m) /></svg>
<svg id=arcs viewBox="0 0 1920 360"><path d="M-40 300C460 170 1240 380 1980 200" fill=none stroke="rgba(184,135,60,.35)" stroke-width=2 /><path d="M-40 344C520 240 1340 400 1980 260" fill=none stroke="rgba(184,135,60,.2)" stroke-width=2 /></svg></div>
<div id=logo>{letters}{lay('gold',P(gold,G))}{plane}{lay('salam',f'<path fill="{ink}" fill-rule="evenodd" d="{sd}"/>')}{lay('rules',rules(x0-40,x1+40))}{lay('word',f'<path fill="{ink}" d="{text(word,x0,x1,621,55,500)}"/>')}{lay('tag',f'<path fill="{ink}" d="{text(tg[0],tg[1],tg[2],684.5,28,500)}"/>')}<div id=shine></div></div>
<div id=raya><div id=r1>{t1}</div><svg id=orn viewBox="0 0 420 24"><path d="M0 12H176M244 12H420" stroke=#c0913f stroke-width=2 /><path d="M210 2L220 12L210 22L200 12Z" fill=#c0913f /><circle cx=186 cy=12 r=3 fill=#c0913f /><circle cx=234 cy=12 r=3 fill=#c0913f /></svg><div id=r2>{t2}</div></div>
<script>{GS}</script><script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cream",{{clipPath:"circle(0% at 50% 52%)"}},{{clipPath:"circle(120% at 50% 52%)",duration:.5,ease:"power3.inOut"}},0);
tl.fromTo("#pat",{{y:0}},{{y:-40,duration:5.2,ease:"none"}},0);
tl.fromTo("#gold",{{clipPath:"inset(-10% 110% -10% -10%)",x:-30}},{{clipPath:"inset(-10% -10% -10% -10%)",x:0,duration:.55,ease:"power3.out"}},.24);
{"".join(f'tl.fromTo("#{i}",{{clipPath:"inset(-10% -10% 46% -10%)",opacity:0,y:{h}}},{{opacity:1,y:0,duration:.46,ease:"back.out(1.3)"}},{t});' for i,h,t in (("la",70,.34),("lb",120,.44),("lc",120,.52),("ld",120,.58))) if kind=="city" else 'tl.fromTo("#la",{opacity:0,y:40,scale:.9},{opacity:1,y:0,scale:1,duration:.42,ease:"back.out(1.6)",transformOrigin:"60% 40%"},.36);tl.fromTo("#pl",{x:-560,y:190,rotation:14,scale:.35,opacity:0,transformOrigin:"94% 10%"},{x:0,duration:.8,ease:"power2.out"},.24);tl.to("#pl",{y:0,duration:.8,ease:"power1.in"},.24);tl.to("#pl",{rotation:0,scale:1,duration:.8,ease:"power2.inOut"},.24);tl.to("#pl",{opacity:1,duration:.15},.24);'}
tl.fromTo("#salam",{{clipPath:"inset(0% 50% 0% 50%)",opacity:0}},{{clipPath:"inset(0% 0% 0% 0%)",opacity:1,duration:.45,ease:"power3.out"}},.58);
tl.fromTo("#logo",{{scale:1}},{{scale:1.025,duration:.14,yoyo:true,repeat:1,ease:"power2.out"}},.62);
tl.fromTo("#rules",{{clipPath:"inset(0% 50% 0% 50%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.45,ease:"power3.out"}},.76);
tl.fromTo("#word",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.38,ease:"power3.out"}},.8);
tl.fromTo("#tag",{{opacity:0}},{{opacity:1,duration:.4,ease:"power2.out"}},.98);
tl.fromTo("#r1",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},1.2);
tl.fromTo("#orn",{{opacity:0,scaleX:.2}},{{opacity:1,scaleX:1,duration:.4,ease:"power3.out"}},1.25);
tl.fromTo("#r2",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},1.3);
tl.fromTo("#shine",{{backgroundPosition:"100% 0"}},{{backgroundPosition:"-50% 0",duration:.9,ease:"power2.inOut"}},2.25);
tl.fromTo("#logo",{{y:0}},{{y:-8,duration:1.8,ease:"sine.inOut",immediateRender:false}},1.5);
tl.seek(0);window.go=t=>{{tl.seek(t,false);return 1}};</script>'''
open(W+'/vid/outro_city.html','w').write(html('city','ISLAMIK &nbsp;·&nbsp; MODEN &nbsp;·&nbsp; MELAYU','Visualisasi konsep &nbsp;·&nbsp; Labu, Negeri Sembilan'))
open(W+'/vid/outro_air.html','w').write(html('airlines','ENAM JENIS PESAWAT &nbsp;·&nbsp; SATU IDENTITI','Visualisasi konsep'))
