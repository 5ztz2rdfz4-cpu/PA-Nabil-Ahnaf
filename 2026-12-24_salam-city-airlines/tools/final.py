import sys; W='/tmp/claude-0/s/000635512905/scratchpad'; sys.path.insert(0,W+'/logo')
from geo import *
import cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FD=W+'/npm/x_fontsource-montserrat-5.3.1/package/files/montserrat-latin-%d-normal.woff2'
_f={}
def text(s,x0,x1,ybase,size,wt=500):
    """tracked text fitted exactly between x0 and x1"""
    f=_f.setdefault(wt,TTFont(FD%wt)); gs=f.getGlyphSet(); cm=f.getBestCmap(); k=size/f['head'].unitsPerEm
    adv=[gs[cm[ord(c)]].width*k for c in s]; tr=((x1-x0)-sum(adv))/(len(s)-1); out='' ; x=x0
    for c,a in zip(s,adv):
        p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'); gs[cm[ord(c)]].draw(TransformPen(p,(k,0,0,-k,x,ybase))); out+=p.getCommands(); x+=a+tr
    return out
GAP=9
def mirror(pts,cx): return pts+[(2*cx-x,y) for x,y in reversed(pts)]
base=367.5
# ---------- CITY mark
cx=607
def dome(hw,ytop,ysh,cx=cx):
    r=cub((cx,ytop),(cx+12,ytop+58),(cx+hw*1.07,ytop+52),(cx+hw*1.07,ysh))+cub((cx+hw*1.07,ysh),(cx+hw*1.07,ysh+26),(cx+hw,ysh+34),(cx+hw,ysh+64))+[(cx+hw,base)]
    return Polygon(r+[(2*cx-x,y) for x,y in reversed(r)]).buffer(0)
def crescent(x,y,r): return affinity.rotate(Point(x,y).buffer(r,64).difference(Point(x+r*.40,y).buffer(r*.80,64)),-38,origin=(x,y))
inn=[(cx,130)]+cub((cx,130),(cx+46,150),(cx+84,196),(cx+84,262))+[(cx+84,base+5)]
arch=dome(150,40,192).difference(Polygon(mirror(inn,cx)).buffer(0))
fin=unary_union([box(cx-2.4,14,cx+2.4,50),crescent(cx,-3,15)])
def minaret(x,w,top):
    m=[box(x-w/2,top+66,x+w/2,base),box(x-w*.80,top+60,x+w*.80,top+69),box(x-w*.34,top+34,x+w*.34,top+62),
       Polygon(mirror(cub((x,top),(x+1.5,top+14),(x+w*.66,top+16),(x+w*.42,top+37)),x)).buffer(0),box(x-w*.70,top+146,x+w*.70,top+154)]
    return unary_union(m)
tow=unary_union([minaret(796,21,72),Polygon([(822,base),(822,176),(847,150),(847,base)]),Polygon([(858,base),(858,238),(881,214),(881,base)])])
CITY=clean(unary_union([arch,fin,tow]).difference(unary_union([RIB,SWO,FOOT]).buffer(GAP)))
CITYG=unary_union([RIB,SWO,FOOT])
# ---------- AIRLINES mark
def plane():
    L=100; f=mirror(cub((0,-50),(4.5,-48),(6.2,-40),(6.2,-31))+[(6.2,14)]+cub((6.2,14),(6,32),(2.6,44),(0,50)),0)
    w=[(0,-24),(6.2,-20),(47,17)]+cub((47,17),(49.5,19.5),(50,22),(50,27))+[(20,14.5),(6.2,11),(0,11)]
    e=[Polygon([(20,-14),(24.5,-14),(24.5,4),(20,2)]).buffer(1.2)]
    t=[(0,34),(17,45),(17.6,51),(0,46.5)]
    m=lambda p:unary_union([Polygon(p),Polygon([(-x,y) for x,y in p])]).buffer(0)
    return unary_union([Polygon(f).buffer(0),m(w),m(t)])
up=cub((331,155.5),(470,163),(690,196),(958,52),120)
lo0=np.array(cub((331,155.5),(560,240),(735,252),(958,52),400))
ex=np.array(RIB.exterior.coords)
def stop(x):
    ln=LineString([(x,0),(x,700)]).intersection(RIB); gs=ln.geoms if hasattr(ln,'geoms') else [ln]
    ys=sorted(g.bounds[1] for g in gs if g.bounds[3]>150 and g.bounds[1]>120); return ys[0] if ys else 1e9
def ss(a,b,x): t=min(max((x-a)/(b-a),0),1); return t*t*(3-2*t)
lo=[]
for x,y in lo0:
    lim=stop(x)-9.5*ss(338,455,x) if x<606 else 1e9
    lo.append((x,min(y,lim)))
lo=lo[::-1]
SW=clean(Polygon(up+lo).buffer(0),60)
PL=affinity.translate(affinity.rotate(affinity.scale(plane(),1.18,1.18,origin=(0,0)),59,origin=(0,0)),1000,28)
A0=Polygon([(365,base),(451,base),(597,112),(744,base),(834,base),(597,16)])
AIR=clean(A0.difference(unary_union([RIB,FOOT,SW]).buffer(GAP)),120)
AIRG=unary_union([RIB,FOOT,SW,PL])
GG='<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="96" y1="20" x2="1000" y2="400"><stop offset="0" stop-color="#EBBE66"/><stop offset=".5" stop-color="#D2A049"/><stop offset="1" stop-color="#B6841F"/></linearGradient>'
GL='<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="96" y1="20" x2="1000" y2="400"><stop offset="0" stop-color="#C9954F"/><stop offset=".5" stop-color="#C39455"/><stop offset="1" stop-color="#B98A43"/></linearGradient>'
def rr(x0,y0,x1,y1,r,left=True,right=True):
    b=box(x0,y0,x1,y1); c=box(x0,y0,x1,y1).buffer(-r).buffer(r,32)
    if not left: c=c.union(box(x0,y0,(x0+x1)/2,y1))
    if not right: c=c.union(box((x0+x1)/2,y0,x1,y1))
    return c
_S=unary_union([rr(16.5,434,167,500.5,31,True,False).difference(rr(49,458.5,200,475.5,8,True,False)).difference(box(142,475.4,200,520)),rr(16.5,475.5,174,544,31,False,True).difference(rr(0,500.5,141,519.5,8,False,True))])
_S=_S.difference(box(0,500.5,16.6,520)).difference(box(167,430,200,475.4))
_L=Polygon([(452.5,434),(480.5,434),(480.5,519.5),(589,519.5),(573,544),(452.5,544)])
lam=lambda x:Polygon([(x,544),(x+88.5,434),(x+106,434),(x+194.5,544),(x+148.5,544),(x+97.2,480-10),(x+46,544)])
_M=Polygon([(852.5,544),(852.5,434),(885,434),(938.2,501),(991.5,434),(1024,434),(1024,544),(996,544),(996,470),(938.2,542),(880.5,470),(880.5,544)])
SALAM=unary_union([_S,_L,lam(214),lam(617.5),_M])
sd=d(SALAM)
def rules(a,b): return f'<path fill="url(#g)" d="M16.5 599.2H{a}V604.8H16.5ZM{b} 599.2H1023.5V604.8H{b}Z"/>'
def full(kind,ink,dark,tag=True):
    G,L=(CITYG,CITY) if kind=='city' else (AIRG,AIR)
    word,x0,x1=('CITY',400,640) if kind=='city' else ('AIRLINES',300,740)
    tg=('LIVE WITH BARAKAH',190,850) if kind=='city' else ('FLY WITH FAITH',240,800)
    s=f'<path fill="url(#g)" fill-rule="evenodd" d="{d(G)}"/><path fill="{ink}" fill-rule="evenodd" d="{d(L)}"/><path fill="{ink}" fill-rule="evenodd" d="{sd}"/>'
    s+=f'<path fill="{ink}" d="{text(word,x0,x1,621,55,500)}"/>'+rules(x0-40,x1+40)
    if tag: s+=f'<path fill="{ink}" d="{text(tg[0],tg[1],tg[2],684.5,28,500)}"/>'
    return s
def svg(inner,vb,dark,bg=None):
    x,y,w,h=vb; r=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"><defs>{GG if dark else GL}</defs>{r}{inner}</svg>'
C={'city':{'light':'#0F4335','dark':'#FFFFFF','bg':'#07281F'},'airlines':{'light':'#101F45','dark':'#FFFFFF','bg':'#0A1733'}}
OUT=W+'/out/logo/'
def horiz(kind,ink):
    # one-line fuselage wordmark: SALAM + sub word
    pass
if __name__=='__main__':
    for k in ('city','airlines'):
        for v in ('light','dark'):
            ink=C[k][v]; dk=v=='dark'
            G,L=(CITYG,CITY) if k=='city' else (AIRG,AIR)
            vb=(-30,-50,1100,770)
            s=svg(full(k,ink,dk),vb,dk); n=f'{OUT}salam-{k}_{"on-dark" if dk else "on-light"}'
            open(n+'.svg','w').write(s); cairosvg.svg2png(bytestring=s.encode(),write_to=n+'.png',output_width=2400)
            s=svg(full(k,ink,dk),(-130,-130,1300,930),dk,C[k]['bg'] if dk else '#F9F5EA'); cairosvg.svg2png(bytestring=s.encode(),write_to=n+'_bg.png',output_width=2400)
            u=unary_union([G,L]).bounds; m=svg(f'<path fill="url(#g)" fill-rule="evenodd" d="{d(G)}"/><path fill="{ink}" fill-rule="evenodd" d="{d(L)}"/>',(u[0]-10,u[1]-10,u[2]-u[0]+20,u[3]-u[1]+20),dk)
            open(n+'_mark.svg','w').write(m); cairosvg.svg2png(bytestring=m.encode(),write_to=n+'_mark.png',output_width=2000)
    from PIL import Image
    im=Image.new('RGB',(2000,1430))
    for i,(k,v) in enumerate([('city','light'),('city','dark'),('airlines','light'),('airlines','dark')]):
        q=Image.open(f'{OUT}salam-{k}_on-{v}_bg.png').convert('RGB').resize((1000,715)); im.paste(q,((i%2)*1000,(i//2)*715))
    im.save(W+'/logo/final_sheet.png')
