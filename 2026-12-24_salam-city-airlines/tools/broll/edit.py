# Salam Airlines B-roll 9:16. Everything is placed on the beat of mu/bed.wav (129.95 BPM). edit.py pv out.jpg t...  |  edit.py part i n out
import cv2,numpy as np,math,functools,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
R_='/tmp/claude-0/s/000635512905/scratchpad/br/'; W,H,FPS=1080,1920,30; B=60/129.95; T=36.0; N=int(T*FPS)
GOLD=(74,178,236); WHITE=(255,255,255); NAVY=(58,26,13)
f32=np.float32
cl=lambda x,a=0.,b=1.:min(max(x,a),b)
eo=lambda x,p=4:1-(1-cl(x))**p
ei=lambda x,p=3:cl(x)**p
ss=lambda x:cl(x)**2*(3-2*cl(x))
lerp=lambda a,b,x:a+(b-a)*x
# ---------- sources
@functools.lru_cache(40)
def fr(c,i): return cv2.imread(R_+f'fr/{c}/{min(max(i,1),121):03d}.jpg')
G_=np.stack(np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)),-1)
@functools.lru_cache(8)
def flow(c,i):
    a,b=[cv2.cvtColor(cv2.resize(fr(c,k),(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for k in (i,i+1)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    return [cv2.resize(d.calc(x,y,None),(W,H))*2 for x,y in ((a,b),(b,a))]
def clip(c,p):
    i=int(math.floor(p+1e-6)); k=p-i
    if k<.06: return fr(c,i)
    if k>.94: return fr(c,i+1)
    f,b=flow(c,i); A=cv2.remap(fr(c,i),G_-f*k,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); Bb=cv2.remap(fr(c,i+1),G_-b*(1-k),None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(A,1-k,Bb,k,0)
@functools.lru_cache(6)
def im(n):
    a=cv2.imread(R_+n,-1); return a
@functools.lru_cache(4)
def still(n): return cv2.resize(im(f'el/{n}.png')[...,:3],(W,H),interpolation=cv2.INTER_AREA)
def aff(a,s=1.,dx=0.,dy=0.,rot=0.,cx=W/2,cy=H/2,out=(W,H),border=cv2.BORDER_REFLECT,sx=None):
    """scale about (cx,cy) in the frame, then move"""
    M=cv2.getRotationMatrix2D((cx,cy),rot,s); M[0,2]+=dx; M[1,2]+=dy; return cv2.warpAffine(a,M,out,flags=cv2.INTER_LINEAR,borderMode=border)
def push(a,s,cx=.5,cy=.5,dx=0,dy=0,rot=0): return aff(a,s,dx,dy,rot,cx*W,cy*H)
# ---------- living stills: the sky streams, the aircraft floats on its own layer
LV={ # horizon at left/right edge (0..1 of height), heading on screen
'visit':(.300,.165,(-.78,.62),'Musafir','Visit Malaysia'),'hajj':(.555,.745,(-.80,-.60),'Musafir','Hajj & Umrah'),'merah':(.270,.165,(-.80,.60),'Warisan Melayu','Merah Kesuma'),'hitam':(.590,.740,(-.80,-.60),'Warisan Melayu','Hitam Pusaka'),
'palestine':(.345,.155,(-.78,.62),'Palestine','Free Palestine'),'river':(.500,.700,(-.80,-.60),'Palestine','From The River\nTo The Sea'),'city':(.250,.160,(-.78,.62),'Salam Family','Salam City'),'auto':(.500,.700,(-.80,-.60),'Salam Family','Salam Automobile')}
ORD=['visit','hajj','merah','hitam','palestine','river','city','auto']
@functools.lru_cache(5)
def layers(n):
    bg=cv2.resize(im(f'el/p_{n}.png')[...,:3],(W,H),interpolation=cv2.INTER_AREA); a=cv2.resize(im(f'ref/b_{n}.png'),(W,H),interpolation=cv2.INTER_AREA); a=a if a.ndim==2 else a[...,0]
    al=np.clip((a.astype(f32)/255-.06)/.88,0,1); return bg,still(n),al
def sky(bg,h0,h1,hd,k,v=120,s=1.10,oy=0):
    """k 0..1 progress; clouds below the tilted horizon stream against the heading, faster when they are nearer"""
    y0=(h0+(h1-h0)*G_[...,0]/W)*H; d=np.clip((G_[...,1]-y0)/(H*.55),-.25,1.6); q=np.where(d>0,.10+np.maximum(d,0)**1.25,.10*(1+d*2)).astype(f32)*(k-.5)*v
    mx=(G_[...,0]-W/2)/s+W/2+q*hd[0]; my=(G_[...,1]-H/2)/s+H/2+q*hd[1]-oy
    return cv2.remap(bg,mx.astype(f32),my.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def wisp(img,k,hd,seed=0,a=.30):
    c=im('../hf/as/s/cl%d.webp'%(seed%3)).astype(f32); sc=2.0; w,h=int(c.shape[1]*sc),int(c.shape[0]*sc); c=cv2.resize(cv2.resize(c,(w//4,h//4)),(w,h)); 
    x=W/2-hd[0]*(k-.5)*3600-w/2; y=H*(.86 if hd[1]>0 else .80)-hd[1]*(k-.5)*1500-h/2
    M=f32([[1,0,x],[0,1,y]]); c=cv2.warpAffine(c,M,(W,H)); c=cv2.blur(c,(121,1)); al=c[...,3:]/255*a; return img*(1-al)+np.minimum(c[...,:3]*np.array([.86,.97,1.08],f32),255)*al
def livery(n,k,zoom=1.0,cx=.5,cy=.5,wi=True):
    h0,h1,hd,_,_=LV[n]; bg,p,al=layers(n); g=sky(bg,h0,h1,hd,k,v=170).astype(f32)
    s=1.035+.045*k; dx,dy=[v*lerp(-16,20,eo(k,2)) for v in hd]; P=aff(p,s,dx,dy).astype(f32); A=aff(al,s,dx,dy)[...,None]; o=g*(1-A)+P*A
    if wi: o=wisp(o,k,hd,ORD.index(n))
    if zoom!=1: o=push(o,zoom,cx,cy)
    return o
# ---------- engine at full power
@functools.lru_cache(1)
def eng(f='engine'):
    a=im(f'el/{f}.png')[...,:3].astype(f32); y,x=np.mgrid[0:2048,0:1152].astype(f32); cx,cy,rx,ry=412.,1138.,163.,246.; u,v=(x-cx)/rx,(y-cy)/ry; r=np.hypot(u,v); th=np.arctan2(v,u)
    e=((x-384)/129)**2+((y-1136)/234)**2; m=(e<1).astype(f32); hub=(((x-418)/66)**2+((y-1146)/72)**2<1)|(((x-388)/44)**2+((y-1142)/46)**2<1); m[hub]=0; m=cv2.GaussianBlur(m,(0,0),3)
    M=m[...,None]; L=cv2.GaussianBlur(a*M,(0,0),26)/(cv2.GaussianBlur(m,(0,0),26)[...,None]+1e-3); return a,m,r,th,L
def engine(k,t,f='engine'):
    a,m,r,th,L=eng(f); ph=t*61; tw=th*20+r*5.5; p=.5+.5*np.sin(tw-ph); q=.5+.5*np.sin(th*7+r*3-ph*.43); g=L*(.62+.50*p*(.35+.65*r)+.22*q)[...,None].astype(f32); o=a*(1-m[...,None])+np.minimum(g,255)*m[...,None]
    y0,x0=1090,322; pt=o[y0:y0+96,x0:x0+96]; M=cv2.getRotationMatrix2D((50,46),-t*2100%360,1); q=cv2.warpAffine(pt,M,(96,96),borderMode=cv2.BORDER_REFLECT); yy,xx=np.mgrid[0:96,0:96]; mk=np.clip((24-np.hypot(xx-50,yy-46))/5,0,1)[...,None]; o[y0:y0+96,x0:x0+96]=pt*(1-mk)+q*mk
    s=(1.05+.10*k); Mx=f32([[W/1152*s,0,0],[0,H/2048*s,0]]); fx,fy=430,1140; Mx[0,2]=lerp(.44,.5,k)*W-fx*W/1152*s; Mx[1,2]=lerp(.54,.5,k)*H-fy*H/2048*s
    Mx[0,2]=min(Mx[0,2],0); return cv2.warpAffine(o,Mx,(W,H),borderMode=cv2.BORDER_REFLECT)
# ---------- 3D words
@functools.lru_cache(4)
def tx(n,i):
    p=R_+f'tx3/{n}_{i:03d}.png'; a=cv2.imread(p,-1)
    if a is None: a=cv2.imread(R_+f'tx3/d_{n}_{i:03d}.png',-1); a=np.zeros((H,W,4),np.uint8) if a is None else cv2.resize(a,(W,H))
    return a
def over(img,s,al=1.,gain=1.):
    a=s[...,3:].astype(f32)/255*al; return img*(1-a)+np.minimum(s[...,:3].astype(f32)*gain,255)*a
def shade(img,s,al=.45,off=(0,26),b=22):
    m=cv2.resize(s[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA).astype(f32); m=cv2.GaussianBlur(m,(0,0),b/4); m=cv2.warpAffine(cv2.resize(m,(W,H)),f32([[1,0,off[0]],[0,1,off[1]]]),(W,H)); return img*(1-m[...,None]/255*al*np.array([.75,.9,1],f32))
def hero_m(p):
    i=int(cl(p,1,67)); a=(i-1)//3*3+1; k=(p-a)/3; q=lambda j:im(f'fr/hero/m{min(j,67):03d}.png'); A,Bm=q(a),q(a+3); A=A if A.ndim==2 else A[...,0]; Bm=Bm if Bm.ndim==2 else Bm[...,0]
    return cv2.addWeighted(A,1-k,Bm,k,0).astype(f32)[...,None]/255
# ---------- 2D type
FN={w:R_+f'../fonts/Montserrat-{w}.ttf' for w in (300,400,500,600,700,800,900)}
@functools.lru_cache(400)
def txt(s,w,size,col=WHITE,tr=0.,al='l'):
    f=ImageFont.truetype(FN[w],size); ls=s.split('\n'); ad=[[f.getlength(c)+tr*size for c in l] for l in ls]; lh=int(size*1.12); wd=int(max(sum(a) for a in ad)+size*.4); a=Image.new('L',(wd,lh*len(ls)+int(size*.4)),0); d=ImageDraw.Draw(a)
    for j,l in enumerate(ls):
        x=0. if al=='l' else (wd-size*.4-sum(ad[j]))/2
        if tr==0: d.text((x,j*lh),l,fill=255,font=f)
        else:
            for c,q in zip(l,ad[j]): d.text((x,j*lh),c,fill=255,font=f); x+=q
    return np.array(a).astype(f32)/255,col
def put(img,sp,x,y,al=1.,sh=.5,s=1.):
    m,col=sp
    if al<=0: return img
    if s!=1: m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR)
    h,w=m.shape; pad=24; m=np.pad(m,pad); x0,y0=int(round(x))-pad,int(round(y))-pad; fx=x-pad-x0; fy=y-pad-y0; m=cv2.warpAffine(m,f32([[1,0,fx],[0,1,fy]]),(m.shape[1],m.shape[0]))
    X0,Y0=max(x0,0),max(y0,0); X1,Y1=min(x0+m.shape[1],W),min(y0+m.shape[0],H)
    if X1<=X0 or Y1<=Y0: return img
    q=m[Y0-y0:Y1-y0,X0-x0:X1-x0]; r=img[Y0:Y1,X0:X1]
    if sh: b=cv2.GaussianBlur(q,(0,0),7)[...,None]; r=r*(1-b*sh*al)
    a=q[...,None]*al; img[Y0:Y1,X0:X1]=r*(1-a)+np.array(col,f32)*a; return img
def rise(img,sp,x,y,k,al=1.,sh=.5):
    """type rises from behind its own baseline"""
    if k<=0: return img
    m,col=sp; k=eo(k); d=int(round((1-k)*m.shape[0])); q=np.zeros_like(m); 
    if d<m.shape[0]: q[d:]=m[:m.shape[0]-d]
    return put(img,(q,col),x,y,al*min(k*1.5,1),sh)
def bar(img,x,y,w,h,col=GOLD,al=1.):
    if w<1: return img
    x0,x1=int(x),int(min(x+w,W)); img[int(y):int(y+h),x0:x1]=img[int(y):int(y+h),x0:x1]*(1-al)+np.array(col,f32)*al; return img
FOOT=np.clip((np.arange(H,dtype=f32)-1130)/500,0,1)[:,None,None]**1.3; TOP=np.clip((420-np.arange(H,dtype=f32))/420,0,1)[:,None,None]**1.4
def foot(img,a=.55): g=FOOT*a; return img*(1-g)+np.array([46,20,9],f32)*g
# ---------- fleet board
FL=[('A330-300','A330-300',63.7),('A330-900neo','A330-900neo',63.7),('A350-900','A350-900',66.8),('A350-1000','A350-1000',73.8),('777-9','777X',76.7),('787-9','787-9',62.8)]
@functools.lru_cache(6)
@functools.lru_cache(8)
def gearup(n):
    # in the air: wheels, legs and the studio floor shadow are cut away below the belly line
    a=im(f'../hf/as/p/{n}.webp').astype(f32); h,w=a.shape[:2]; low=lambda x0,x1:int(np.where((a[:,int(x0*w):int(x1*w),3]>225).any(1))[0].max()); b=low(.22,.28); e=low(.36,.42); x0,x1=int(.325*w),int(.452*w); a[b+2:,:x0,3]=0; a[b+2:,x1:,3]=0; a[e+2:,x0:x1,3]=0
    for y in (b,b+1): a[y,:x0,3]*=.6-.3*(y-b); a[y,x1:,3]*=.6-.3*(y-b)
    a[...,:3]*=a[...,3:]/255; return a
@functools.lru_cache(8)
def side(n,w): a=gearup(n); return cv2.resize(a,(int(w),int(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA)
def sprite(img,a,x,y,bl=0):
    if bl>2: p=int(bl); a=np.pad(a,((0,0),(p,p),(0,0))); a=cv2.blur(a,(p,1)); x-=p
    c=cv2.warpAffine(a,f32([[1,0,x],[0,1,y]]),(W,H)); return img*(1-c[...,3:]/255)+c[...,:3]
@functools.lru_cache(1)
def board():
    a=cv2.resize(im('el/p_hitam.png')[...,:3],(W,H)); a=aff(a,1.5,0,-140); a=cv2.GaussianBlur(a,(0,0),16).astype(f32); g=np.linspace(.42,.62,H,dtype=f32)[:,None,None]; return a*g+np.array([70,34,16],f32)*(1-g)*.9
def fleet(t,t0,t1):
    o=aff(board(),1.08,0,-60*(t-t0)/(t1-t0)).astype(f32); n=len(FL); st=(t1-t0)/n; row=262; y0=226
    for i,(f,nm,L) in enumerate(FL):
        d=t-t0-i*st+.10; k=d/.34
        if k<=0: continue
        w=960*L/76.7; e=eo(k,4); out=ei((t-(t1-.20)-i*.012)/.20,2); x=64+(1-e)*1250-out*1500+10-max(d,0)*9; v=(1250*4*(1-cl(k))**3/.34+3000*out/.20)/FPS*.55
        y=y0+i*row; a=side(f,w); hit=math.exp(-max(d-.10,0)*9) if d>.10 else 0
        o=sprite(o,a,x,y+36,v); q=eo((d-.12)/.3)*(1-out)
        o=bar(o,64,y+12,54*q,5); o=put(o,txt(nm,800,42),64+72+(1-q)*60-out*900,y-14,q,.45)
    return o
# ---------- runway HUD of the intro
def knots(t): return np.interp(t,[0,.25,3*B,4*B,6*B,7*B,9*B,12*B],[0,0,34,62,132,151,163,178])
def hud(img,t):
    al=1.*(1-ss((t-11.4*B)/.22)); 
    if al<=0: return img
    img=foot(img,.50*al); calls=[(0,'Cleared For Takeoff'),(5.75*B,'V1'),(7*B,'Rotate'),(9.2*B,'Positive Climb')]; j=max(i for i,c in enumerate(calls) if t>=c[0]); t0,s=calls[j]; k=(t-t0)/.26+(1 if j==0 else 0)
    img=rise(img,txt(s,800,58,GOLD),70,1392,k,al); n='%d'%round(knots(t)); f=txt('0',800,190)[0].shape[1]
    x=62.
    for c in n.rjust(3,'0'): img=put(img,txt(c,800,190),x+(f-txt(c,800,190)[0].shape[1])/2,1446,al*(1 if True else .3),.45); x+=124
    img=put(img,txt('Knots',600,46),x+26,1584,al*.95,.4)
    # runway line: rolls, then lifts
    p=np.interp(t,[0,.25,7*B,12*B],[0,.01,.62,1.0]); X=lambda q:70+q*940; Y=lambda q:1716-(max(q-.62,0)/.38)**1.7*104; ov=img[1580:1740].copy()
    P=lambda q0,q1:np.round(np.array([[X(q)*16,(Y(q)-1580)*16] for q in np.linspace(q0,q1,60)])).astype(np.int32); ov=np.ascontiguousarray(ov)
    cv2.line(ov,(70,136),(1010,136),(210,200,190),2,cv2.LINE_AA)
    for i in range(0,33): cv2.line(ov,(70+int(i*940/32),136),(70+int(i*940/32),146 if i%4 else 153),(210,200,190),2,cv2.LINE_AA)
    cv2.polylines(ov,[P(0,max(p,.002))],False,GOLD,7,cv2.LINE_AA,4); qx,qy=X(p),Y(p)-1580; an=math.atan2(Y(min(p+.01,1))-Y(p),9.4)
    g=np.array([(30,0),(20,-5),(4,-6),(-8,-24),(-15,-24),(-8,-6),(-20,-5),(-26,-13),(-31,-13),(-27,0),(-31,13),(-26,13),(-20,5),(-8,6),(-15,24),(-8,24),(4,6),(20,5)],float); g=g@np.array([[math.cos(an),math.sin(an)],[-math.sin(an),math.cos(an)]])+[qx,qy]
    cv2.fillPoly(ov,[np.round(g*16).astype(np.int32)],WHITE,cv2.LINE_AA,4); img[1580:1740]=img[1580:1740]*(1-al)+ov*al; return img
def caption(img,n,t,t0,t1):
    _,_,_,g,nm=LV[n]; img=foot(img,.74); two='\n' in nm; y=1430 if not two else 1372; o=1-ei((t-(t1-.10))/.10); sz=96 if len(nm)<14 else (84 if two else 86)
    img=bar(img,72,y+24,76*eo((t-t0)/.3),6,al=o); img=rise(img,txt(g,700,44,GOLD),166,y-2,(t-t0-.02)/.3,o,.85)
    for i,l in enumerate(nm.split('\n')): img=rise(img,txt(l,800,sz),68,y+66+i*98,(t-t0-.05-i*.05)/.32,o)
    return img
# ---------- transitions
def whip(A,Bf,p,dx=1,dy=0):
    if p<.5: q=ei(p*2,2.4); a=A(); s=q*.62; sp=2.4*2*(p*2)**1.4*.62
    else: q=1-eo(p*2-1,2.4); a=Bf(); s=-q*.62; sp=2.4*2*(2-p*2)**1.4*.62
    a=aff(np.asarray(a,f32),1.0+.10*(1-abs(p*2-1)),-dx*s*W,-dy*s*H); L=int(max(sp*(W if dx else H)*.10,1)); 
    if L>3: a=cv2.blur(a,(L,1) if dx else (1,L)); a=cv2.blur(a,(L//2+1,1) if dx else (1,L//2+1))
    return a
def zoom(A,Bf,p,cx=.5,cy=.5):
    first=p<.5; a=np.asarray(A() if first else Bf(),f32); q=ei(p*2,2.2) if first else 1-eo(p*2-1,2.6); s=1+1.3*q if first else 1+.85*q; b=.34*q; sm=cv2.resize(a,(W//2,H//2),interpolation=cv2.INTER_AREA); acc=np.zeros_like(sm)
    n=9 if q>.03 else 1
    for i in range(n): z=s*(1+b*(i/max(n-1,1)-.5)); acc+=cv2.warpAffine(sm,cv2.getRotationMatrix2D((cx*W/2,cy*H/2),(6*q if first else -5*q),z),(W//2,H//2),borderMode=cv2.BORDER_REFLECT)
    if q<.03: return a
    return cv2.resize(acc/n,(W,H),interpolation=cv2.INTER_LINEAR)
RG=np.random.default_rng(11); TL=RG.random((16,9)).astype(f32)
def tiles(A,Bf,p,d=(1,.6)):
    a=np.asarray(A(),f32); b=np.asarray(Bf(),f32); yy,xx=np.mgrid[0:16,0:9].astype(f32); o=(xx/8*d[0]+yy/15*d[1])/(abs(d[0])+abs(d[1])); o=(o*.62+TL*.38); o=(o-o.min())/(o.max()-o.min())*.72; k=np.clip((p-o)/.28,0,1); K=cv2.resize(k,(W,H),interpolation=cv2.INTER_NEAREST)
    u=np.abs((G_[...,0]%120)-60)/60; v=np.abs((G_[...,1]%120)-60)/60; e=np.maximum(u,v); m=(e<=K*1.02).astype(f32)[...,None]; ed=((e<=K*1.02)&(e>K*1.02-.10)&(K<.999)&(K>0)).astype(f32)[...,None]; gl=(np.sin(np.clip(K,0,1)*math.pi)*.38)[...,None]
    o=a*(1-m)+b*m; o=o+(np.array([150,215,255],f32)-o)*gl*m; return o*(1-ed)+np.array(GOLD,f32)*ed
@functools.lru_cache(1)
def fogtex():
    r=np.random.default_rng(5); o=np.zeros((960,540),f32)
    for i,s in enumerate((5,9,17,33,65)): o+=cv2.resize(r.random((s*2,s)).astype(f32),(540,960),interpolation=cv2.INTER_CUBIC)*(.5**i)
    o=(o-o.min())/(o.max()-o.min()); o=cv2.resize(o,(W,H)); return np.vstack([o,o[::-1]])
def fog(A,Bf,p):
    a=np.asarray(A() if p<.5 else Bf(),f32); c=1-abs(p*2-1); f=np.roll(fogtex(),int(-p*1500),0)[:H]; m=np.clip((f-.95+c*1.35)/.5,0,1)[...,None]; s=cv2.GaussianBlur(f,(0,0),14)[...,None]; col=np.array([222,236,250],f32)*(.88+.17*s); return a*(1-m)+col*m
def flash(img,d,a=.8,k=9,col=(200,232,255)):
    g=a*math.exp(-d*k) if d>=0 else 0
    return img if g<.01 else 255-(255-np.minimum(img*(1+1.15*g),255))*(1-np.array([.16,.34,.46],f32)*g)
YY=((G_[...,1]-H/2)/H); XX=((G_[...,0]-W/2)/W)
def leak(img,k,a=.55,y=.35):
    if not 0<k<1: return img
    x=lerp(-.9,.9,k); g=np.exp(-((XX+YY*.35-x)/.22)**2)*a*math.sin(math.pi*k); return 255-(255-img)*(1-g[...,None]*np.array([.18,.52,.95],f32))
# ---------- the shots (each: absolute time -> frame)
def dark(img,a): return img*(1-a)+np.array([40,18,8],f32)*a
def s_line(t): 
    k=t/(3*B); a=clip('lineup',1+k*34).astype(f32); a=push(a,1.03+.05*eo(k,2),.5,.62)
    fl=math.exp(-t*3.2); L=lights(); return 255-(255-a)*(1-np.clip(L*(.30+.75*fl),0,1))
@functools.lru_cache(1)
def lights():
    a=fr('lineup',1).astype(f32); g=a.mean(2); m=np.clip((g-222)/30,0,1); m[:1080]=0; m[1330:]=0; m[:,:250]=0; m[:,830:]=0; b=sum(cv2.GaussianBlur(m,(0,0),s)*w for s,w in ((10,1.5),(34,3.4),(110,9.0))); st=cv2.blur(cv2.GaussianBlur(m,(0,0),3),(801,1))*9; return np.clip((b+st)[...,None]*np.array([.62,.84,1.0],f32),0,1)
def s_eng(t): return engine(cl((t-3*B)/B),t,'engine_rw')
def s_roll(t): k=(t-4*B)/(3*B); return push(clip('lineup',60+44*k),1.03,.5,.6)
def s_rot(t): k=(t-7*B)/(2*B); return push(clip('rotate',2+44*k),1.02+.03*k)
def s_climb(t): k=(t-9*B)/(3*B); return push(clip('climb',1+27*k),1.02+.04*k,.5,.6)
def s_salam(t):
    d=t-12*B; p=1+d/(4*B)*50; a=clip('hero',p).astype(f32); s=tx('salam',int(cl(d*FPS,0,57))); m=hero_m(p)
    o=over(shade(a,s,.30),s); o=o*(1-m)+a*m; return push(o,1.02+.05*d/(4*B),.5,.45)
def s_fin(t,t0=16*B,n=2): k=(t-t0)/(n*B); return push(still('fin'),1.04+.13*k,.52,.40,0,lerp(20,-20,k),lerp(-1.4,1.2,k))
def s_climb2(t): k=(t-18*B)/(2*B); return push(clip('climb',40+30*k),1.14,.55,.60)
def s_fleet(t): return fleet(t,20*B,26*B)
TE=[('visit',(.80,.27),2.0),('palestine',(.50,.62),2.0),('merah',(.62,.45),1.7),('auto',(.62,.66),2.1)]
def s_tease(t):
    j=int(cl((t-26*B)/(B/2),0,3)); d=t-26*B-j*B/2; n,(cx,cy),z=TE[j]; o=push(still(n),z*(1+.16*math.exp(-d*11))+.12*d,cx,cy,(.5-cx)*W*.75,(.5-cy)*H*.75).astype(f32); o=dark(o,.22); w='Special' if j<2 else 'Livery'; dd=t-26*B-(0 if j<2 else B)
    sp=txt(w,900,226); sc=1+.5*math.exp(-dd*13); h,wd=sp[0].shape; return put(o,sp,W/2-(wd-90)*sc/2,H/2-h*sc/2+20,cl(dd/.05+.4),.75,sc)
def s_liv(n,i):
    def f(t): t0=(28+2*i)*B; return livery(n,cl((t-t0)/(2*B),-.1,1.1))
    return f
def s_faith(t):
    d=t-44*B; k=d/(6*B); bg=cv2.resize(im('el/p_hitam.png')[...,:3],(W,H),interpolation=cv2.INTER_AREA); g=sky(bg,.59,.74,(-.8,-.6),k,v=420,s=1.16,oy=170).astype(f32); g=dark(g,.10); s=tx('faith',int(cl(d*FPS,0,86))); o=over(shade(g,s,.40,(0,34),30),s)
    o=wisp(o,cl(k*1.3-.1),(-.9,-.2),1,.40)
    q=(d-4.15*B)/(1.75*B)
    if q>0:
        a=side('A350-1000',2300); x=lerp(1500,-3300,q); o=sprite(o,a,x,640,4800/(1.75*B)/FPS*.5)
    return o
def s_pass(t): k=(t-50*B)/(2*B); return push(clip('rotate',50+46*k),1.03,.5,.55)
def s_hero2(t,t0=52*B,p0=27,n=2): k=(t-t0)/(n*B); return push(clip('hero',p0+31*k),1.05+.06*k,.45,.5)
QC=[('touch',(.5,.40),1.9),('fin',(.62,.42),1.7),('engine',(.36,.55),1.35),('lineup',(.5,.62),1.9),('hero',(.30,.40),1.8),('climb',(.60,.47),1.75)]
def s_quick(t):
    j=int(cl((t-54*B)/(B/3),0,5)); d=t-54*B-j*B/3; n,(cx,cy),z=QC[j]; return flash(push(still(n),z*(1+.14*math.exp(-d*14)),cx,cy,(.5-cx)*W*.6,(.5-cy)*H*.6).astype(f32),d,.35,22)
def s_touch(t): k=(t-56*B)/(6*B); return push(clip('touch',1+76*k),1.02+.05*k,.55,.52)
def s_eng2(t): k=(t-64*B)/B; return push(engine(.6+.4*k,t),1.10,.4,.5)
def s_fin2(t): return s_fin(t,65*B,1)
def s_climb3(t): k=(t-66*B)/(2*B); return push(clip('climb',2+36*k),1.10+.05*k,.3,.55)
ZC={'visit':(.50,.45),'hajj':(.45,.45),'merah':(.50,.40),'hitam':(.45,.42),'palestine':(.50,.45),'river':(.40,.42),'city':(.55,.45),'auto':(.45,.42)}
def s_burst(t):
    j=int(cl((t-68*B)/(B/2),0,7)); d=t-68*B-j*B/2; n=ORD[j]; cx,cy=ZC[n]; return livery(n,.3+d*1.6,1.10+.16*math.exp(-d*12)+.10*d,cx,cy,False)
RP=np.random.default_rng(4); PA=[(RP.uniform(0,2*math.pi),RP.uniform(.35,1.0)**.7,RP.uniform(1.5,4.6),RP.uniform(.5,1.5)) for _ in range(150)]
def s_logo(t):
    d=t-72*B; k=cl(d/(T-72*B)); bg=cv2.resize(im('el/p_hitam.png')[...,:3],(W,H),interpolation=cv2.INTER_AREA); g=sky(bg,.59,.74,(-.8,-.6),k*.6,v=360,s=1.24,oy=430).astype(f32); q=np.clip((1500-G_[...,1])/1500,0,1)[...,None]; g=g*(1-.42*q-.16)+np.array([64,28,12],f32)*(.42*q+.16); g=dark(g,.12)
    r=np.hypot(XX*W,(G_[...,1]-770)); gl=np.exp(-(r/520)**2)*(.16+.50*math.exp(-max(d,0)*3)); g=255-(255-g)*(1-gl[...,None]*np.array([.30,.62,.95],f32)); return g
def logo_over(img,t):
    d=t-72*B; i=int(round((d+.42)*FPS))
    if i<0: return img
    s=tx('logo',int(cl(i,0,96))); img=over(shade(img,s,.42 if d>0 else .0,(0,24),26),s)
    if d>0:
        o=np.zeros((H//2,W//2,3),f32)
        for an,sp,sz,li in PA:
            u=1-math.exp(-d*3.4); r0=(u*sp)*1150; r1=max(r0-90*sp*math.exp(-d*5)-2,0); a=max(1-d/li,0)
            if a<=0: continue
            c,s_=math.cos(an),math.sin(an); y=770+d*d*150; p0=(int((540+c*r1)*8),int((y+s_*r1)*8)); p1=(int((540+c*r0)*8),int((y+s_*r0)*8)); cv2.line(o,p0,p1,tuple(float(v*a) for v in (110,205,255)),max(int(sz*.6),1),cv2.LINE_AA,4)
        o=o+cv2.GaussianBlur(o,(0,0),5)*1.6; img=255-(255-img)*(1-np.clip(cv2.resize(o,(W,H))/255,0,1))
        rr=eo(d/.7,3)*1300; ring=np.exp(-((np.hypot(XX*W,G_[...,1]-770)-rr)/lerp(10,46,cl(d/.7)))**2)*(1-cl(d/.7))*.8; img=255-(255-img)*(1-ring[...,None]*np.array([.45,.80,1.0],f32))
        sp=txt('Fly With Faith',600,60,WHITE,.10); img=rise(img,sp,W/2-(sp[0].shape[1]-30)/2,1432,(d-.95)/.45,1,.45); sp=txt('Visualisasi Konsep',500,28,WHITE,.06); img=put(img,sp,W/2-sp[0].shape[1]/2+4,1700,.62*cl((d-1.2)/.4),.35)
    return img
# ---------- timeline: start beat, shot, transition into it (kind, length in s, options)
Z=lambda f,*a,**k:(f,a,k)
TLN=[(0,s_line,None),(3,s_eng,Z(zoom,.20,cx=.5,cy=.6)),(4,s_roll,Z(zoom,.18,cx=.45,cy=.5)),(7,s_rot,Z(whip,.22,1,0)),(9,s_climb,Z(fog,.50)),(12,s_salam,Z(zoom,.16)),(16,s_fin,Z(whip,.24,-1,0)),(18,s_climb2,Z(tiles,.36,(1,-.6))),(20,s_fleet,Z(whip,.24,1,0)),(26,s_tease,Z(whip,.16,1,0))]
TR=[Z(zoom,.22),Z(whip,.24,-1,0),Z(tiles,.38,(1,.6)),Z(whip,.24,0,1),Z(zoom,.22),Z(whip,.24,-1,0),Z(tiles,.38,(-1,.6)),Z(whip,.24,0,-1)]
TLN+=[(28+2*i,s_liv(n,i),TR[i]) for i,n in enumerate(ORD)]
TLN+=[(44,s_faith,Z(fog,.40)),(50,s_pass,Z(whip,.20,1,0)),(52,s_hero2,Z(tiles,.36,(1,.6))),(54,s_quick,Z(zoom,.14)),(56,s_touch,Z(zoom,.16)),(62,lambda t:s_hero2(t,62*B,1,2),Z(fog,.42)),(64,s_eng2,Z(whip,.20,1,0)),(65,s_fin2,Z(zoom,.18)),(66,s_climb3,Z(whip,.22,-1,0)),(68,s_burst,Z(tiles,.30,(1,.6))),(72,s_logo,Z(zoom,.10))]
TLN=[(b*B,f,tr) for b,f,tr in TLN]
HITS=[(0,.4),(3,.8),(4,1.),(7,.9),(8,.5),(12,1.5),(16,.8),(18,.6),(20,.7),(21,.35),(22,.35),(23,.35),(24,.35),(25,.35),(26,.9),(27,.9)]+[(28+2*i,.8) for i in range(8)]+[(44,1.1),(45,1.0),(46,1.2),(50,.8),(52,.6),(54,.6),(56,1.5),(62,.6),(64,.6),(65,.6),(66,.6)]+[(68+.5*i,.4) for i in range(8)]+[(72,2.0)]
FL_=[(0,.0,6),(4,.35,12),(12,.95,7),(16,.35,12),(26,.45,12),(28,.75,9),(36,.45,10),(44,.55,8),(56,.80,8),(64,.35,14),(68,.55,12),(72,1.0,5.0)]
VG=(1-.30*np.clip(np.hypot(XX*1.05,YY*.92)*1.55-.42,0,1)**1.5)[...,None].astype(f32); GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,1,(H,W)).astype(f32),(0,0),.8)[...,None]*3.0 for i in range(3)]
LUT=np.interp(np.arange(256),[0,18,64,128,200,255],[2,14,58,130,210,255]).astype(np.uint8)
def frame(i):
    t=i/FPS; j=max(k for k,s in enumerate(TLN) if t>=s[0]-1e-6); nx=TLN[j+1] if j+1<len(TLN) else None; o=None
    for a,b in ((j-1,j),(j,j+1)):
        if a<0 or b>=len(TLN) or TLN[b][2] is None: continue
        f,(d,*op),kw=TLN[b][2]; p=(t-TLN[b][0])/d+.5
        if 0<=p<1: o=f(lambda:TLN[a][1](t),lambda:TLN[b][1](t),p,*op,**kw); break
    if o is None: o=TLN[j][1](t)
    o=np.asarray(o,f32)
    # beat energy: little push and shake on the hits
    s=0.;dx=dy=r=0.
    for n,(b,a) in enumerate(HITS):
        d=t-b*B
        if 0<=d<.5: e=a*math.exp(-d*10); s+=.022*e; dx+=9*e*math.sin(d*62+n); dy+=11*e*math.cos(d*71+n*2); r+=.35*e*math.sin(d*50+n)
    if s>.0004: o=aff(o,1+s+abs(r)*.006,dx,dy,r)
    for b,a,k in FL_: o=flash(o,t-b*B,a,k) if a and 0<=t-b*B<.8 else o
    for b0,l in ((12,1.6),(28,1.2),(46,1.4),(62,1.2)): o=leak(o,(t-b0*B)/l,.40)
    # type
    if t<12*B: o=hud(o,t)
    if 28*B-.02<=t<44*B: m=min(int((t-28*B+.02)/(2*B)),7); t0=(28+2*m)*B; o=caption(o,ORD[m],t,t0,t0+2*B)
    if 56*B<=t<62*B:
        d=t-56*B; e=1-ei((d-5.6*B)/.15); o=foot(o,.5*e); o=bar(o,72,1454,76*eo((d-.1)/.3),6,al=e); o=rise(o,txt('Salam City',700,42,GOLD),166,1430,(d-.12)/.3,e); o=rise(o,txt('Touchdown',800,112),66,1490,(d-.15)/.32,e)
    if 0<=t<3*B: o=put(o,txt('Visualisasi Konsep',500,28,WHITE,.06),W/2-150,150,.60*(1-cl((t-2.5*B)/.2)),.35)
    if t>=72*B-.45: o=logo_over(o,t)
    o=o*VG+GR[i%3]; return cv2.LUT(np.clip(o,0,255).astype(np.uint8),LUT)
if __name__=='__main__':
    if sys.argv[1]=='pv':
        r=[cv2.resize(frame(int(round(float(x)*FPS))),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]; c=7; r+=[r[0]*0]*((-len(r))%c); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[q:q+c]) for q in range(0,len(r),c)]),[1,88])
    else:
        a,n,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(a,min(a+n,N)): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait(); print(out,'ok')
