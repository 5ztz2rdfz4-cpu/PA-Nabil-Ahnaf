import sys; W='/tmp/claude-0/s/000635512905/scratchpad'; sys.path.insert(0,W+'/logo')
import final as F
from geo import *
import cairosvg
NAVY='#101F45'; GOLD='#D2A049'
# metres; x nose->tail, y up from ground (flipped at output)
T={ # L, H(fin top), fus height, belly ground clearance, engine:(x,len,dia,chevron), wing root x, wheels per bogie, doors, winglet style
'A330-300':dict(L=63.66,H=16.79,h=5.64,bc=1.95,eng=(20.6,5.6,3.05,0),wr=(19.8,32.6),tip=(37.4,40.6),ww=2,mx=34.6,nx=6.7,doors=[(5.6,1.07),(17.2,1.07),(39.0,.76),(52.3,1.07)],wl='fence',fin=(50.6,62.3),nose='A330',eng2='mix'),
'A330-900neo':dict(L=63.66,H=16.79,h=5.64,bc=1.95,eng=(19.7,6.1,3.75,0),wr=(19.8,32.6),tip=(38.2,41.2),ww=2,mx=34.6,nx=6.7,doors=[(5.6,1.07),(17.2,1.07),(39.0,.76),(52.3,1.07)],wl='shark',fin=(50.6,62.3),nose='NEO'),
'A350-900':dict(L=66.80,H=17.05,h=6.09,bc=2.0,eng=(20.9,6.6,3.95,0),wr=(20.2,34.8),tip=(40.0,43.0),ww=2,mx=34.0,nx=5.3,doors=[(6.2,1.07),(18.4,1.07),(41.5,1.07),(54.8,1.07)],wl='curl',fin=(53.6,65.2),nose='A350'),
'A350-1000':dict(L=73.79,H=17.08,h=6.09,bc=2.0,eng=(24.7,6.8,4.05,0),wr=(24.0,39.4),tip=(44.4,47.4),ww=3,mx=38.0,nx=5.3,doors=[(6.2,1.07),(20.8,1.07),(46.2,1.07),(61.8,1.07)],wl='curl',fin=(60.6,72.2),nose='A350'),
'777-9':dict(L=76.72,H=19.60,h=6.20,bc=2.15,eng=(25.0,7.4,4.75,0),wr=(24.4,40.6),tip=(46.6,49.4),ww=3,mx=39.6,nx=5.9,doors=[(5.9,1.07),(18.4,1.07),(46.6,1.07),(64.4,1.07)],wl='rake',fin=(61.6,74.3),nose='777'),
'787-9':dict(L=62.81,H=17.02,h=5.95,bc=1.95,eng=(18.9,6.0,3.75,1),wr=(18.4,32.4),tip=(37.8,40.4),ww=2,mx=32.4,nx=5.7,doors=[(5.6,1.07),(16.6,1.07),(38.4,1.07),(51.4,1.07)],wl='rake',fin=(49.6,61.6),nose='787')}
def fus(t):
    L,h,b=t['L'],t['h'],t['bc']; top=b+h; c=b+h/2
    n={'A330':(6.4,-.55,.60),'NEO':(6.6,-.60,.60),'A350':(7.4,-.72,.62),'777':(7.6,-.55,.56),'787':(8.0,-.62,.50)}[t['nose']]
    nl,ny,k=n; tip=(0,c+ny)
    up=cub(tip,(0,c+ny+h*.22),(nl*.30,top-h*.10),(nl*k+nl*.25,top-.02))+[(nl*1.25,top)]
    ts=L-19.5; ye=c+h*.24
    roof=[(L*.72,top)]+cub((L*.72,top),(L*.84,top),(L-6,top-.28),(L-.25,ye+.62))
    end=cub((L-.25,ye+.62),(L+.08,ye+.45),(L+.08,ye+.1),(L-.45,ye-.12),12)
    bel=cub((L-.45,ye-.12),(L-6,c-.05),(ts+6.5,b+.02),(ts-.5,b),40)
    lo=[(nl*1.05,b)]+cub((nl*1.05,b),(nl*.5,b+.02),(0,b+h*.16),tip)
    return Polygon(up+roof+end+bel+lo).buffer(0)
def fin(t):
    L,H=t['L'],t['H']; x0,x1=t['fin']; top=t['bc']+t['h']
    te_top=x1+1.05; le_top=te_top-3.1; r=.5
    p=[(x0-3.6,top-.25)]+cub((x0-3.6,top-.05),(x0-1.2,top+.12),(x0+.1,top+.5),(x0+1.05,top+1.5))+[(le_top-.5,H-.75)]+cub((le_top-.5,H-.75),(le_top-.1,H-.1),(le_top+.3,H),(le_top+.9,H),10)+[(te_top-.1,H),(te_top,H-.35),(x1-1.3,top-.55),(x1-3,top-1.4),(x0,top-1.2)]
    return Polygon(p).buffer(0)
def side(t):
    b,h=t['bc'],t['h']; (a0,a1),(p0,p1)=t['wr'],t['tip']; y=b+.95; yt=y+3.0
    w=[(a0,y-.15)]+cub((a0,y-.15),(a0+.3,y+.35),(a0+1.5,y+.62),(a0+3.4,y+.8))+[(p0,yt+.12)]
    s=t['wl']
    if s=='fence': w+=[(p0+.3,yt+1.15),(p0+1.5,yt+1.35),(p1-.8,yt+.1),(p1-.5,yt-.9),(p1-1.3,yt-.75)]
    if s=='shark': w+=[(p0+1.0,yt+.6),(p0+2.6,yt+2.4),(p0+3.7,yt+2.5),(p1-.2,yt+.35),(p1-.7,yt-.1)]
    if s=='curl': w+=[(p0+1.1,yt+.5),(p0+2.5,yt+1.7),(p0+3.9,yt+2.35),(p0+4.4,yt+2.2),(p1+.2,yt+.5),(p1-.7,yt-.1)]
    if s=='rake': w+=[(p0+1.6,yt+.35),(p1+1.4,yt+.95),(p1+1.7,yt+.8),(p1-.6,yt-.05)]
    w+=cub((p1-.9,yt-.12),(p0-1,y+1.35),(a1+1.2,y+.25),(a1,y-.2))+cub((a1,y-.2),(a1-4,y-.75),(a0+4,y-.95),(a0,y-.15))
    return Polygon(w).buffer(0)
def stab(t):
    L=t['L']; c=t['bc']+t['h']/2; y=c+t['h']*.17
    return Polygon([(L-10.8,y),(L-9.8,y+.28),(L-4.2,y+1.0),(L-2.3,y+1.05),(L-2.2,y+.92),(L-4.9,y-.05),(L-7,y-.22)]).buffer(.05)
def engine(t):
    x,l,D,ch=t['eng']; cy=max(t['bc']+.55-D/2+ .55, D/2+.62)
    n=cub((x,cy-D*.40),(x-.12,cy),(x-.12,cy),(x+.02,cy+D*.44),10)+cub((x+.02,cy+D*.44),(x+.6,cy+D*.53),(x+l*.45,cy+D*.53),(x+l*.86,cy+D*.40),20)
    e=x+l*.86
    if ch: n+=[(e+(.28 if i%2 else 0),cy+D*(.40-.8*i/12)) for i in range(13)]
    n+=cub((e,cy-D*.40),(x+l*.5,cy-D*.52),(x+.7,cy-D*.50),(x,cy-D*.40),20)
    core=Polygon([(e-.4,cy+D*.27),(x+l,cy+D*.17),(x+l+.9,cy+D*.03),(x+l+.9,cy-D*.03),(x+l,cy-D*.17),(e-.4,cy-D*.27)])
    lip=Polygon(n).buffer(0).intersection(box(x-1,0,x+.52,30)); band=Polygon(n).buffer(0).intersection(box(x+.52,0,x+.80,30))
    pyl=Polygon([(x+1.6,cy+D*.40),(x+3.0,t['bc']+1.55),(x+l+3.4,t['bc']+1.0),(x+l+.4,cy+D*.1),(x+l*.7,cy+D*.3)]).buffer(0)
    return Polygon(n).buffer(0),core.buffer(0),lip,band,pyl
def pp(g,fill,extra=''): return f'<path d="{d(g,3)}" fill="{fill}" fill-rule="evenodd" {extra}/>'
def place(geom,x,y,w,flipx=False):
    """logo-space geometry (y down) -> metres (y up), left edge x, bottom y, width w"""
    a,b,c,e=geom.bounds; k=w/(c-a); return affinity.affine_transform(geom,[k,0,0,-k,x-a*k,y+e*k])
def txt(s,x0,x1,y,size,wt=600):
    p=F.text(s,0,(x1-x0)*100,0,size*100,wt); return f'<g transform="translate({x0} {y}) scale(.01 -.01)"><path d="{p}" fill="{NAVY}"/></g>'
def livery(t,fs,fn):
    L,b,h=t['L'],t['bc'],t['h']; c=b+h/2; top=b+h
    xs=L*.60; xe=t['fin'][0]+2.5
    navy=Polygon([(xs-6,b-1)]+cub((xs-6,b-1),(xs+7,b+.2),(xe-7,c-.2),(xe-1.5,top+.6))+[(xe+1.5,top+6),(xe+6,top+14),(L+4,top+14),(L+4,b-1)]).buffer(0)
    def rib(o1,o2,xo=0):
        a=cub((xs-13+o1*2.2,b-1),(xs+6+o1*2,b+.1),(xe-8+o1*1.2,c-.3),(xe-2.2+o1,top+.8)); q=cub((xs-13+o2*2.2,b-1),(xs+6+o2*2,b+.1),(xe-8+o2*1.2,c-.3),(xe-2.2+o2,top+.8))
        return Polygon(a+q[::-1]).buffer(0)
    s=pp(navy.intersection(fs),NAVY)+pp(rib(-2.1,.65).intersection(fs),'url(#gm)')+pp(rib(-3.3,-2.75).intersection(fs),NAVY)
    # titles
    x0=t['doors'][0][0]+2.0; w=min(20.5,L*.315); k=w/(1024-16.5); H=110*k
    ty=c-.22
    s+=pp(place(F.SALAM,x0,ty,w),NAVY)
    s+=txt('AIRLINES',x0+.02,x0+w*.50,ty-1.35,1.12,600)
    s+=f'<rect x="{x0+w*.54}" y="{ty-1.35+.36}" width="{w*.46}" height=".10" fill="{GOLD}"/>'
    # fin
    f=pp(fn,NAVY)
    x0f,x1f=t['fin']; FH=t['H']-top
    m=lambda g:affinity.affine_transform(g,[1,0,0,-1,0,0])
    u=unary_union([F.AIRG,F.AIR]); a,b_,c_,e_=u.bounds; oy=top+FH*.47
    ln=LineString([(0,oy+.9),(99,oy+.9)]).intersection(fn).bounds; W_=(ln[2]-ln[0])*.93; k=W_/(c_-a)
    ox=(ln[0]+ln[2])/2-W_*.52; tf=[k,0,0,-k,ox-a*k,oy-W_*.24+e_*k]
    f+=pp(affinity.affine_transform(F.AIRG,tf).intersection(fn),'url(#gm)')+pp(affinity.affine_transform(F.AIR,tf).intersection(fn),'#fff')
    return s,f
def draw(name,gear=True,plain=False):
    t=T[name]; L,H,h,b=t['L'],t['H'],t['h'],t['bc']; c=b+h/2; top=b+h
    fs,fn=fus(t),fin(t); s=''
    # far-side parts
    s+=pp(affinity.translate(side(t),1.2,.5),'#9aa3b0')
    if gear:
        for gx,n in ((t['nx'],1),(t['mx'],t['ww'])):
            r=.52 if n==1 else .68; sp=1.48
            s+=f'<rect x="{gx-.13}" y="{r}" width=".26" height="{b+.6-r}" fill="#8b919b"/><path d="M{gx} {b*.55+r*.4}L{gx+1.3} {b+.4}" stroke="#8b919b" stroke-width=".13"/>'
            if n>1: s+=f'<rect x="{gx-(n-1)*sp/2-.1}" y="{r-.13}" width="{(n-1)*sp+.2}" height=".26" fill="#7a808a"/>'
            for i in range(n):
                wx=gx+(i-(n-1)/2)*sp; s+=f'<circle cx="{wx}" cy="{r}" r="{r}" fill="#1b1c20"/><circle cx="{wx}" cy="{r}" r="{r*.5}" fill="#b9bec6"/>'
    liv,fl=('','') if plain else livery(t,fs,fn)
    s+=pp(fn,'#eceff3') if plain else fl
    s+=pp(fs,'#fbfbfa')+liv
    # shading overlay on fuselage
    s+=pp(fs,'url(#sh)')
    # windows
    wy=c+.42; xa=t['doors'][0][0]+1.6; xb=t['doors'][-1][0]-.9; x=xa
    dz=[(dx-.9,dx+dw+.7) for dx,dw in t['doors']]
    ws=.30 if '787' in name else .24
    while x<xb:
        if not any(p<x<q for p,q in dz): s+=f'<rect x="{x}" y="{wy-.2}" width="{ws}" height="{.47 if "787" in name else .38}" rx=".1" fill="#26303f" stroke="#cfd4da" stroke-width=".04"/>'
        x+=.533 if '787' not in name else .58
    for dx,dw in t['doors']: s+=f'<rect x="{dx}" y="{c-.95}" width="{dw}" height="1.95" rx=".22" fill="none" stroke="#6f7886" stroke-width=".06"/><rect x="{dx+dw/2-.1}" y="{wy-.12}" width=".2" height=".28" rx=".08" fill="#26303f"/>'
    # cockpit
    n=t['nose']; cy=c+h*.155
    ck={'A330':[[(2.05,.0),(2.75,.75),(3.5,.80),(3.5,.02)],[(3.62,.02),(3.62,.80),(4.35,.74),(4.6,.10)]],
        'NEO':[[(2.05,.0),(2.75,.75),(3.5,.80),(3.5,.02)],[(3.62,.02),(3.62,.80),(4.35,.74),(4.6,.10)]],
        'A350':[[(1.75,.0),(2.55,.85),(3.3,.95),(3.3,.0)],[(3.42,.0),(3.42,.95),(4.3,.86),(4.95,.18),(4.7,.0)]],
        '777':[[(1.95,.0),(2.75,.78),(3.45,.84),(3.45,.04)],[(3.57,.04),(3.57,.84),(4.3,.80),(4.62,.16)]],
        '787':[[(1.75,.0),(2.75,.86),(3.35,.92),(3.35,.02)],[(3.47,.02),(3.47,.92),(4.55,.80),(4.75,.22),(4.4,.06)]]}[n]
    if n in('A350','NEO'): s+=pp(Polygon([(x,cy+y) for q in ck for x,y in q]).convex_hull.buffer(.22).intersection(fs),'#15171c')
    for q in ck: s+=pp(Polygon([(x,cy+y) for x,y in q]).buffer(.03),'#20283a','stroke="#59606d" stroke-width=".04"')
    s+=pp(stab(t),'#e4e8ed','stroke="#aab2be" stroke-width=".05"')
    nac,core,lip,band,pyl=engine(t)
    s+=pp(pyl,'#d5dae1')+pp(core,'#6d6a66')+pp(nac,'#f4f5f6' if plain else NAVY)+pp(nac,'url(#en)')+pp(lip,'#c9ced6')
    if not plain: s+=pp(band,GOLD)
    wg=side(t); s+=pp(wg,'url(#wg)','stroke="#98a1ae" stroke-width=".05"')
    if not plain:
        tp=wg.intersection(box(t['tip'][0]+.8,b+4.35,99,40)); s+=pp(tp,NAVY)
        reg={'A330-300':'9M-SLA','A330-900neo':'9M-SLN','A350-900':'9M-SLF','A350-1000':'9M-SLK','777-9':'9M-SLX','787-9':'9M-SLD'}[name]
        s+=f'<g transform="translate({t["fin"][0]+5.2} {c+1.15}) scale(.01 -.01)"><path d="{F.text(reg,0,250,0,62,600)}" fill="#fff"/></g>'
    return s
def defs(t):
    b,h=t['bc'],t['h']
    return f'''<linearGradient id="gm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F0CB7C"/><stop offset=".5" stop-color="#D2A049"/><stop offset="1" stop-color="#A97818"/></linearGradient>
<linearGradient id="sh" gradientUnits="userSpaceOnUse" x1="0" y1="{b}" x2="0" y2="{b+h}"><stop offset="0" stop-color="#1a2540" stop-opacity=".42"/><stop offset=".22" stop-color="#1a2540" stop-opacity=".16"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset=".84" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#8fa3c4" stop-opacity=".2"/></linearGradient>
<linearGradient id="en" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset=".22" stop-color="#fff" stop-opacity=".38"/><stop offset=".5" stop-color="#fff" stop-opacity=".02"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>
<linearGradient id="wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#aeb7c3"/><stop offset="1" stop-color="#dfe4ea"/></linearGradient>'''
def scene(names,gear=True,bg='#e9edf2',vw=82,row=22.5,scale=30):
    s=''
    for i,n in enumerate(names):
        t=T[n]; ox=(vw-t['L'])/2
        g=draw(n,gear).replace('url(#','url(#p%d'%i); df=defs(t).replace('id="','id="p%d'%i)
        s+=f'<defs>{df}</defs><g transform="translate({ox} {(i+1)*row-1.4}) scale(1 -1)">{g}</g>'
    H_=row*len(names)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {H_}"><rect width="{vw}" height="{H_}" fill="{bg}"/>{s}</svg>',int(vw*scale)
if __name__=='__main__':
    R=W+'/out/refs/'; import os; os.makedirs(R,exist_ok=True)
    sv,w=scene(list(T),vw=82); cairosvg.svg2png(bytestring=sv.encode(),write_to=W+'/logo/fleet2d.png',output_width=1500)
    for nm,l in {'fleet-A':['A330-300','A330-900neo','A350-900'],'fleet-B':['A350-1000','777-9','787-9'],**{n:[n] for n in T}}.items():
        sv,w=scene(l,vw=82,row=22 if len(l)==1 else 15.4*1.0+3.2*1.0 if False else 21,bg='#eef1f5'); cairosvg.svg2png(bytestring=sv.encode(),write_to=R+nm+'.png',output_width=2048)
