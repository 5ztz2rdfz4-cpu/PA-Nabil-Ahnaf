from lib import *
import os
G=W+'gen/'; NV=(10,23,51); GOLDD=(190,138,58)
def outro(fr,t):
    i=min(int(round(t*24)),124); a=cv2.imread(V+f'fr/outro_air/{i:04d}.png',-1).astype(np.float32)
    if a.shape[2]==3: return a
    al=a[...,3:]/255; return fr*(1-al)+a[...,:3]*al
# ---- side views: background-normalised ratio image so any light stage works ----
FL=[('A330-300','Airbus','63.66 m','11,750 km','A330-300'),('A330-900neo','Airbus','63.66 m','13,330 km','A330-900neo'),('A350-900','Airbus','66.80 m','15,750 km','A350-900'),('A350-1000','Airbus','73.79 m','16,700 km','A350-1000'),('777-9','Boeing 777X','76.72 m','13,500 km','777-9'),('787-9','Boeing Dreamliner','62.81 m','14,010 km','787-9')]
SP=[('visit','Visit Malaysia','787-9','Bunga raya, Menara Berkembar, wau dan burung enggang',(224,240,246),(176,34,40)),
    ('palestine','Free Palestine','777-9','Kubah as-Sakhrah, merpati, ranting zaitun dan kufiyah',(232,238,233),(12,104,58)),
    ('river','From The River To The Sea','A350-1000','Palestine Will Be Free',(224,238,240),(12,96,100)),
    ('warisan','Warisan Melayu','A350-1000','Songket emas dan pucuk rebung pada merah manggis',(246,234,226),(122,22,46)),
    ('hajj','Hajj & Umrah','A330-900neo','Kubah Hijau, geometri Islam dan jalur kiswah',(232,240,232),(12,84,62)),
    ('city','Salam City','A350-900','Live With Barakah, bandar kita di badan pesawat',(234,242,234),(15,67,53)),
    ('auto','Salam Automobile','A330-300','Hitam berkilat, jalan raya emas dari sayap ke ekor',(240,236,226),(40,34,26))]
R=W+'../'  # unused
REPO='/home/user/PA-Nabil-Ahnaf/2026-12-24_salam-city-airlines/rujukan/'
E9=9999
EDGE={'A330-300':(1890,30,1710,200,60),'A330-900neo':(1868,30,1716,200,60),'A350-900':(1893,52,1747,200,100),'A350-1000':(1846,40,1677,200,60),'777-9':(1862,20,1692,200,60),'787-9':(1785,45,1632,200,60)}
HOLE={'hajj':[(500,1300,200,289)],'A330-300':[(0,1660,0,77),(0,E9,0,16),(1400,E9,532,E9)],'A330-900neo':[(0,1660,0,75),(0,E9,0,14),(1400,E9,532,E9),(1846,E9,484,E9)],'A350-900':[(0,1750,0,92),(0,E9,0,23)],
 'A350-1000':[(0,1660,0,80),(0,E9,0,18),(1500,E9,488,E9)],'777-9':[(0,1700,0,75),(0,E9,0,9),(1500,E9,527,E9)],'787-9':[(0,1700,0,90),(0,E9,0,22)]}
@functools.lru_cache(20)
def ratio(p):
    a=cv2.imread(p).astype(np.float32); H,Wd=a.shape[:2]; yy,xx=np.mgrid[0:H,0:Wd]; g=a.mean(2); 
    # background model: smooth quadratic from pixels that look like studio backdrop
    lum=cv2.GaussianBlur(a,(0,0),2); gy=np.abs(cv2.Sobel(g,cv2.CV_32F,0,1,ksize=5))+np.abs(cv2.Sobel(g,cv2.CV_32F,1,0,ksize=5)); flat=cv2.dilate((gy>60).astype(np.uint8),np.ones((9,9)))==0
    med=np.median(a[:40].reshape(-1,3),0); near=np.abs(lum-med).max(2)<26; ho=np.zeros((H,Wd),np.float32); n_=os.path.basename(p)[:-4].replace('row_','')
    for x0,x1,y0,y1 in HOLE.get(n_,[]): ho[y0:y1,x0:x1]=1
    if n_ in EDGE: xa,ya,xb,yb,yl=EDGE[n_]; ln=xa+(yy-ya)*(xb-xa)/(yb-ya); ho[(xx<ln-2)&(yy<yl)]=1
    sel=(flat&near&(ho<.5)); ys,xs=np.where(sel); k=np.random.default_rng(1).choice(len(ys),min(60000,len(ys)),replace=False); ys,xs=ys[k],xs[k]
    F=lambda x,y:np.stack([np.ones_like(x),x,y,x*x,y*y,x*y,y**3],-1); X=F(xs/Wd,ys/H); co=[np.linalg.lstsq(X,a[ys,xs,c],rcond=None)[0] for c in range(3)]; A=F((xx/Wd).ravel(),(yy/H).ravel()); bg=np.stack([(A@c).reshape(H,Wd) for c in co],-1).astype(np.float32); hs=np.clip(cv2.distanceTransform((ho>0).astype(np.uint8),cv2.DIST_L2,5)/3,0,1)[...,None]; a=a*(1-hs)+bg*hs; return a,bg,med
LEN={'A330-300':63.66,'A330-900neo':63.66,'A350-900':66.8,'A350-1000':73.79,'777-9':76.72,'787-9':62.81}
def silhouette(r):
    """solid aircraft mask: low threshold edge map, then fill every column between its first and last hit"""
    H,Wd=r.shape[:2]; d=np.abs(cv2.GaussianBlur(r,(0,0),1.2)-1).max(2); lo=cv2.morphologyEx((d>.035).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); lo=cv2.morphologyEx(lo,cv2.MORPH_CLOSE,np.ones((17,17))); n,l,st,_=cv2.connectedComponentsWithStats(lo); j=1+np.argmax(st[1:,4]); m=(l==j); f=np.zeros((H,Wd),np.uint8)
    cnt,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(f,cnt,-1,1,-1); xs=np.where(m.any(0))[0]; ys=np.where(m.any(1))[0]; return f,(xs[0],ys[0],xs[-1]-xs[0]+1,ys[-1]-ys[0]+1)
@functools.lru_cache(20)
def plane(p):
    """aircraft / backdrop ratio at output scale; standing on y=640"""
    a,bg,_=ratio(p); r=a/np.maximum(bg,1); H,Wd=r.shape[:2]; sil,(x,y,w,h)=silhouette(r); yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32)
    dist=cv2.distanceTransform(1-sil,cv2.DIST_L2,5); near=np.clip(1-(dist-4)/26,0,1); sh=np.clip((yy-(y+h-34))/16,0,1)*np.clip((y+h+58-yy)/44,0,1)*np.clip(np.minimum(xx,Wd-1-xx)/90,0,1); f=np.maximum(near,sh)*np.clip(np.minimum(xx,Wd-1-xx)/6,0,1)
    if 1:
        nm=os.path.basename(p)[:-4].replace('row_',''); yc={'A330-300':532,'A330-900neo':532,'A350-1000':488,'777-9':527}.get(nm)
        if yc: f=f*np.clip((yc-2-yy)/9,0,1)
        if nm=='A330-900neo': f=f*np.where(yy>470,np.clip((1840-xx)/240,0,1),1)
    q=r-1; soft=np.sign(q)*np.maximum(np.abs(q)-.012,0); bd=np.clip((yy-(y+h-46))/14,0,1); wt=np.maximum((dist>0).astype(np.float32),bd)[...,None]; q=q*(1-wt)+soft*wt; r=1+q*f[...,None]
    n=os.path.basename(p)[:-4].replace('row_',''); L=1740*LEN[n]/76.72 if n in LEN else 1700; s=L/w; M=np.float32([[s,0,960-(x+w/2)*s],[0,s,640-(y+h)*s]]); o=cv2.warpAffine(r,M,(FW,900),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderValue=(1,1,1)); b=cv2.GaussianBlur(o,(0,0),1.1); return (o*1.22-b*.22).astype(np.float32)
def stage(c):
    c=np.array(c[::-1],np.float32); base=np.ones((FH,FW,3),np.float32)*c; v=1.035-.16*np.clip((YY/FH-.16)/.84,0,1)**1.6-.10*((XX/FW-.5)*2)**2*.5; fl=1/(1+np.exp(-(YY-742)/9)); return base*v[...,None]*(1-.055*fl[...,None])
@functools.lru_cache(16)
def stg(c): return stage(c)
OY=92
def comp(stg_,p,dx,z=1.0,blur=0,cx=960,cy=470):
    pl=plane(p); M=np.float32([[z,0,cx-cx*z+dx],[0,z,cy-cy*z+OY]]); o=cv2.warpAffine(pl,M,(FW,FH),flags=cv2.INTER_LINEAR,borderValue=(1,1,1))
    if blur>3: k=int(blur)|1; o=cv2.blur(o,(k,1)); 
    return stg_*o
def ink(fr,s,wt,sz,x,y,col,op=1,clip=None,track=0): return put(fr,text(s,wt,sz,col,track),x-24,y-24,op,clip)
def header(fr,k,s):
    fr=ink(fr,s,700,24,96,70,GOLDD,k,track=.2); L=int(tw(s,700,24,.2)*k)
    if L>2: fr[112:114,96:96+L]=np.array(GOLDD[::-1],np.float32)
    return fr
MK=None
def mark(fr,op=1):
    global MK
    if MK is None:
        a=cv2.imread(W+'out/logo/salam-airlines_on-light_mark.png',-1).astype(np.float32); h=86; a=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_AREA); a[...,3]/=255; MK=a
    return put(fr,MK,FW-96-MK.shape[1],54,op)
def tagd(fr,op=.75): 
    im=text('VISUALISASI KONSEP',600,18,(70,80,96),.16); return put(fr,im,FW-96-im.shape[1]+24,1000-24,op)
FD,SD=1.2,1.8
def pathx(t,D,first=False,last=False):
    """slide in from the right, ease, drift, leave to the left; returns dx, speed px/frame"""
    f=lambda q: (1-outc(clamp(q/.42)))*2050 + (0 if last else -inc(clamp((q-(D-.22))/.42))*2050) - (q-D/2)*26
    return f(t),abs(f(t+.5/FPS)-f(t-.5/FPS))
def fleet(t):
    s=stg((226,233,242)); i=int(clamp(t//FD,0,5)); fr=s
    acc=s.copy()
    for j in (i-1,i,i+1):
        if 0<=j<6:
            q=t-j*FD
            if -0.02<q<FD+.24:
                dx,sp=pathx(q,FD); 
                if abs(dx)<1960: p=G+'row_'+FL[j][4]+'.png'; acc=comp(acc,p,dx,1.0,sp*.55)
    fr=acc; q=t-i*FD; n,mk,ln,rg,_=FL[i]; o=1-seg(q,FD-.12,FD) if i<5 else 1; k=outc(seg(q,.10,.42))
    fr=header(fr,outc(seg(t,.05,.5)),'ARMADA'); fr=mark(fr,outc(seg(t,.1,.5)))
    fr=ink(fr,mk,600,32,96,822,(96,108,130),k*o); fr=ink(fr,n,800,104,92,858,NV,o,clip=k)
    x=1080
    for lb,vl,d in (('PANJANG',ln,.14),('JARAK (ANGGARAN)',rg,.2)):
        k2=outc(seg(q,d,d+.32)); fr=ink(fr,lb,600,22,x,858+10*(1-k2),GOLDD,k2*o,track=.12); fr=ink(fr,vl,700,52,x,892+10*(1-k2),NV,k2*o); x+=300
    # six progress ticks
    for j in range(6):
        c=GOLDD if j<=i else (190,198,210); fr[1008:1012,96+j*58:96+j*58+46]=np.array(c[::-1],np.float32)
    return tagd(fr)
def special(t):
    i=int(clamp(t//SD,0,6)); q=t-i*SD; k=io(clamp(q/.4)); s=stg(SP[i][4]); 
    if i and k<1: s=stg(SP[i-1][4])*(1-k)+s*k
    elif i==0 and k<1: s=stg((226,233,242))*(1-k)+s*k
    acc=s.copy()
    for j in (i-1,i,i+1):
        if 0<=j<7:
            u=t-j*SD
            if -0.02<u<SD+.24:
                dx,sp=pathx(u,SD)
                if abs(dx)<1960: z=1+.075*io(clamp((u-.3)/(SD-.3))); acc=comp(acc,G+'ok/'+SP[j][0]+'.png',dx,z,sp*.55,cx=1180,cy=520)
    fr=acc; key,n,ty,ds,_,ac=SP[i]; o=1-seg(q,SD-.14,SD) if i<6 else 1-seg(q,SD-.1,SD+.1)
    fr=header(fr,1,'LIVERY ISTIMEWA'); fr=mark(fr); k=outc(seg(q,.12,.5)); k2=outc(seg(q,.22,.6)); sz=92 if len(n)<20 else 78
    fr=ink(fr,ty,600,32,96,812,(96,104,118),k*o); fr=ink(fr,n,800,sz,93,848,ac,o,clip=k); fr=ink(fr,ds,500,32,96-14*(1-k2),966,(64,72,86),k2*o)
    return tagd(fr)
def big(fr,t,t0,t1,s,sub):
    if t<t0 or t>t1: return fr
    i=outc(seg(t,t0,t0+.5)); o=1-seg(t,t1-.22,t1); fr=bottom_shade(fr,i*o,(6,12,30)); fr=put(fr,text(s,800,104,shadow=14),96-24-40*(1-i),716-24,o,clip=i); i2=outc(seg(t,t0+.15,t0+.65)); L=int(150*i2)
    if L>2: r=fr[860:865,100:100+L]; r*=(1-o); r+=np.array(GOLD2[::-1],np.float32)*o
    return put(fr,text(sub,500,36,CREAM,.01,shadow=8),100-24-24*(1-i2),884-24,i2*o)
def h1(t): return tag(big(kb(img(G+'hero_777.png'),1.05+.05*t/2.6,.42-.02*t,.5,sharp=.12),t,.12,2.35,'Bayangkan','Ini syarikat penerbangan kita'),t,.75)
CL=None
def h2(t):
    a=kb(img(G+'hero_a350.png'),1.10-.02*t,.5+.012*t,.42,sharp=.12); return tag(big(a,t,.12,2.35,'Salam Airlines','Fly With Faith'),t,.75)
def h3(t): return tag(kb(img(G+'hero_palestine.png'),1.03+.03*t,.5,.5,sharp=.12),t,.75)
def h4(t): 
    fr=kb(clip('airport',t+.1).astype(np.uint8),1.0); return tag(fr,t,.75)
CUT=[(0,h1),(2.4,h2),(4.8,fleet),(12.0,special),(24.6,h4)]
TR={2.4:('zoom',.45,.4),4.8:('star',.5,.45),24.6:('star',.5,.45)}
OUT=25.9; END=31.4; PRE,POST=.2,.3
def frame(t):
    if t>=OUT+.62: return outro(np.zeros((FH,FW,3),np.float32),t-OUT)
    i=max(j for j,(a,_) in enumerate(CUT) if t>=a-1e-6); a,f=CUT[i]; fr=None
    for c,(m,cx,cy) in TR.items():
        if c-PRE<t<c+POST:
            j=[q for q,(b,_) in enumerate(CUT) if b==c][0]; k=(t-c+PRE)/(PRE+POST); b0,A=CUT[j-1]; B=CUT[j][1]
            if m=='star': fr=starwipe(A(min(t-b0,c-b0-1e-3) if j in(3,4) else t-b0),B(max(t-c,0)),k,cx,cy)
            else: x=A(t-b0) if k<.5 else B(max(t-c,0)); fr=zoomcut(x,x,k,cx,cy)
            break
    if fr is None: fr=f(t-a)
    if i in(0,1,4): fr=grade(fr)
    if t<.25: fr=fr*(.35+.65*seg(t,0,.25))
    return outro(fr,t-OUT) if t>=OUT else fr
if __name__=='__main__':
    if sys.argv[1]=='pv': preview(frame,[float(x) for x in sys.argv[3:]],V+sys.argv[2],cols=3,w=960)
    else: render(frame,0,END,V+'out/air')
