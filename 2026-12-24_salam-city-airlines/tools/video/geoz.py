"""Satellite zoom + masterplan overlay + tilt (Salam City)."""
from lib import *
sys.path.insert(0,W+'sat'); sys.path.insert(0,W+'city')
import globe
from scipy.interpolate import PchipInterpolator
L4=lambda x,y:(2.92-y/3840*.32,101.66+x/3840*.32)      # L4 px -> lat,lon
SITE=L4(1890,2290); MALAY=[np.array(r,float) for r in np.load(W+'sat/malaysia.npy',allow_pickle=True)]
KEY=[(0,4.0,103.0,14500),(1.65,4.3,109.4,2850),(2.55,4.2,109.0,2560),(4.0,2.85,102.05,190),(5.2,2.82,102.0,158),(7.3,*SITE,17.2),(8.4,*SITE,15.0)]
_lw=PchipInterpolator([k[0] for k in KEY],[math.log(k[3]) for k in KEY])
def cam(t):
    t=clamp(t,0,8.4); w=math.exp(float(_lw(t)))
    for a,b in zip(KEY[:-1],KEY[1:]):
        if t<=b[0]: k=(w-b[3])/(a[3]-b[3]); return b[1]+(a[1]-b[1])*k,b[2]+(a[2]-b[2])*k,w
def proj(lat,lon,c,fov=32):
    """screen px of geographic points for globe.frame(c)"""
    lat0,lon0,wkm=c; lat=np.asarray(lat,float); lon=np.asarray(lon,float); f=(FW/2)/math.tan(math.radians(fov/2)); H=wkm/2/math.tan(math.radians(fov/2)); R=6371.
    if H<60: x=(lon-lon0)*111.32*math.cos(math.radians(lat0))/H*f; y=(lat-lat0)*111.0/H*f; return FW/2+x-.5,FH/2-y-.5,np.ones_like(x,bool)
    la,lo=np.radians(lat),np.radians(lon); P=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)*R
    a,o=math.radians(lat0),math.radians(lon0); up=np.array([math.cos(a)*math.cos(o),math.cos(a)*math.sin(o),math.sin(a)]); ea=np.array([-math.sin(o),math.cos(o),0]); no=np.cross(up,ea)
    z=P@up; d=R+H-z; return FW/2+(P@ea)/d*f-.5,FH/2-(P@no)/d*f-.5,z>R*R/(R+H)
def pin(fr,x,y,s,op,gold=False,size=30,side='r',r=7):
    if op<=0: return fr
    m=np.zeros((60,60),np.float32); cv2.circle(m,(30,30),r+3,1.,-1,cv2.LINE_AA); q=np.zeros_like(m); cv2.circle(q,(30,30),r,1.,-1,cv2.LINE_AA); c=np.zeros((60,60,4),np.float32); c[...,:3]=np.array((20,28,30),np.float32)*(1-q[...,None])+np.array((GOLD2 if gold else (255,255,255))[::-1],np.float32)*q[...,None]; c[...,3]=m; fr=put(fr,c,x-30,y-30,op)
    im=text(s,700 if gold else 600,size,GOLD2 if gold else (255,255,255),.06,shadow=6); w=im.shape[1]
    return put(fr,im,x+18-24 if side=='r' else x-18-w+24 if side=='l' else x-w/2,y-im.shape[0]/2 if side!='t' else y-im.shape[0]+6,op)
def zoom(t):
    """t local 0..8.4"""
    c=cam(t); w=c[2]; fr=globe.frame(*c); n=1
    if .15<t<8.2:
        # shutter blur: re-project the frame for sub-times (zoom + pan), sample count follows speed
        def aff(q): c2=cam(q); x,y,_=proj(c2[0],c2[1],c); z=w/c2[2]; return z,float(x),float(y)
        z,x,y=aff(t+.5/FPS); mv=abs(z-1)*1100+math.hypot(x-FW/2,y-FH/2); n=int(clamp(mv/5,1,22))
        if n>1:
            acc=np.zeros((FH,FW,3),np.float32)
            for i in range(n): z,x,y=aff(t+((i+.5)/n-.5)*.5/FPS); acc+=cv2.warpAffine(fr,np.float32([[z,0,FW/2-x*z],[0,z,FH/2-y*z]]),(FW,FH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            fr=acc/n
    fr=fr.astype(np.float32)
    # Malaysia highlight
    k=outc(seg(t,.8,1.6))*(1-seg(t,2.6,3.1))
    if k>0:
        m=np.zeros((FH,FW),np.float32); l=np.zeros_like(m)
        for r in MALAY:
            if len(r)<3: continue
            x,y,v=proj(r[:,1],r[:,0],c)
            if not v.all(): continue
            p=np.stack([x,y],1); poly(m,p); line(l,p,3,closed=True)
        fr=over(fr,m,GOLD,.20*k); g=cv2.GaussianBlur(l,(0,0),9); fr+=(np.clip(g*2.2,0,1)*k*.8)[...,None]*np.array(GOLD[::-1],np.float32)*.55; fr=over(fr,l,GOLD2,.95*k)
        i=outc(seg(t,1.0,1.7)); im=text('MALAYSIA',800,84,track=.34,shadow=14); fr=put(fr,im,(FW-im.shape[1])/2+14,812+22*(1-i),k*i,clip=i)
    def lab(la,lo,s,a,b,cc,d,**kw):
        """visible between widths: fade in a->b, out cc->d (km, log)"""
        nonlocal fr
        lw=math.log(w); op=seg(-lw,-math.log(a),-math.log(b))*(1-seg(-lw,-math.log(cc),-math.log(d))); 
        if op>0: x,y,_=proj(la,lo,c); op*=seg(float(y),55,120)*seg(FH-float(y),55,120)*seg(float(x),160,260)*seg(FW-float(x),160,260); fr=pin(fr,float(x),float(y),s,op,**kw)
    lab(3.139,101.687,'KUALA LUMPUR',330,215,120,80,size=30)
    lab(2.196,102.2405,'MELAKA',330,215,140,100,size=28)
    lab(2.7456,101.7072,'KLIA, SEPANG',330,215,29,23,size=28,side='l')
    lab(2.7259,101.9424,'SEREMBAN',140,116,40,31,size=28)
    lab(2.803,101.797,'NILAI',130,95,25,20,size=28)
    lab(2.948,101.846,'SEMENYIH',110,70,56,42,size=28)
    lab(2.7265,101.8265,'LABU',195,172,30,24,size=36,gold=True)
    k=outc(seg(t,3.55,4.1))*(1-seg(t,5.35,5.8))
    if k>0: im=text('NEGERI SEMBILAN',800,72,track=.24,shadow=14); fr=put(fr,im,(FW-im.shape[1])/2+8,846+20*(1-k),k,clip=k)
    return fr
# ---------- masterplan ----------
import plan2 as pl
from shapely.geometry import LineString,Polygon as Pg
# routes re-traced on the finished-city image so every overlay sits exactly on its viaduct / road
pl.L2=LineString(pl.spl([(2001,1989),(2001,2025),(1994,2055),(1978,2082),(1945,2104),(1912,2111),(1898,2122),(1895,2160),(1891,2200),(1882,2250),(1875,2300),(1871,2345),(1873,2390),(1883,2432),(1900,2466),(1920,2494),(1950,2509),(2010,2513),(2088,2511)],s=4))
_b=Pg([(1793,2112),(2007,2112),(2005,2215),(2009,2300),(2016,2340),(2033,2380),(2062,2418),(2080,2455),(2087,2521),(1727,2521),(1727,2450),(1750,2400),(1780,2370),(1792,2330)]).buffer(-14).buffer(28).buffer(-14); pl.BRT=LineString(_b.exterior.coords)
pl.KTM=LineString([(1880,1950),(1980,1985),(2010,1994.5),(2060,2007),(2110,2021),(2160,2035),(2200,2046),(2330,2083),(2560,2150)])
pl.STN['L2']=[('KTM Labu',(2001,1993)),('Taman Utara',(1950,2102)),('Dataran Merdeka',(1893,2182)),('Pusat Perniagaan',(1880,2263)),('Taman Selatan',(1883,2432)),('Taman Barakah',(2088,2511))]
C0=(SITE[0],SITE[1],15.0)
def S(pts): 
    pts=np.asarray(pts,float); la,lo=L4(pts[...,0],pts[...,1]); x,y,_=proj(la,lo,C0); return np.stack([x,y],-1).astype(np.float32)
@functools.lru_cache(1)
def sat0(): return globe.frame(*C0).astype(np.float32)
geoms=lambda g:list(g.geoms) if hasattr(g,'geoms') else [g]
@functools.lru_cache(64)
def zmask(name):
    m=np.zeros((FH,FW),np.float32); e=np.zeros_like(m)
    for g in geoms(ZG[name]):
        if g.is_empty: continue
        poly(m,S(g.exterior.coords)); 
        for r in g.interiors: poly(m,S(r.coords),0.)
        line(e,S(g.exterior.coords),2,closed=True)
    return m,e
from shapely.ops import unary_union
ZG=dict(rumah=unary_union([h for h,_,_ in pl.HOUS]+pl.FLAT),tasik=pl.LAKE.difference(pl.ISL),masjid=pl.ISL,adm=pl.ADM.difference(pl.DAT.union(pl.BALAI).buffer(2)),dat=unary_union([pl.DAT,pl.BALAI]),cbd=pl.CBD,cen=pl.CEN,dak=pl.DAK,uni=pl.UNI,ind=pl.IND,air=pl.AIRP,rwy=pl.R1.union(pl.R2),term=pl.TERM,spot=unary_union(pl.SPD+pl.SPC),sport=pl.SPORT,acity=pl.ACITY,trk=pl.TRACK.buffer(3.4),spk=pl.SPK.union(pl.SPN))
ZC=dict(rumah=(226,150,112),tasik=(52,146,190),masjid=(46,176,160),adm=(240,206,120),dat=(230,84,72),cbd=(120,160,230),cen=(255,255,255),dak=(98,196,140),uni=(196,140,220),ind=(150,190,200),air=(190,198,206),rwy=(48,52,60),term=(255,255,255),spot=(255,206,90),spk=(255,206,90),sport=(150,206,120),acity=(214,196,172),trk=(250,250,250))
ORDER=[('tasik',.95),('masjid',1.1),('adm',1.45),('dat',1.65),('cbd',1.95),('cen',2.15),('dak',2.45),('uni',2.65),('ind',2.8),('rumah',3.05),('sport',3.2),('acity',3.3),('trk',3.5),('air',3.95),('rwy',4.15),('term',4.25),('spk',4.4),('spot',4.4)]
# label: text, anchor (L4), label pos (screen), time, align
LAB=[('Masjid Agung',(1960,2290),(985,925),1.2,'c'),('Pusat Pentadbiran',(1900,2140),(880,84),1.5,'c'),('Dataran Merdeka',(1911,2197),(1150,108),1.7,'c'),('Pusat Perniagaan',(1842,2325),(676,925),2.0,'c'),('Salam Central',(1825,2255),(612,506),2.2,'r'),
     ('Pusat Dakwah',(2034,2262),(1207,925),2.5,'c'),('Universiti',(2086,2332),(1378,985),2.7,'c'),('Taman Teknologi',(2085,2158),(1392,158),2.85,'c'),('Perumahan',(1822,2470),(850,985),3.1,'c'),('Litar 5.84 km',(1600,2100),(610,130),3.55,'c'),('Lapangan Terbang · 2 landasan',(2330,2400),(1640,212),4.0,'c'),('Dek spotter',(2175,2352),(1402,880),4.5,'c'),('Dek spotter',(2420,2356),(1782,610),4.55,'c')]
def partial(pts,k):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; L=d[-1]*k; i=np.searchsorted(d,L); 
    if i<=0: return pts[:1]
    if i>=len(pts): return pts
    q=(L-d[i-1])/(d[i]-d[i-1]); return np.vstack([pts[:i],pts[i-1]+(pts[i]-pts[i-1])*q])
BND=S(pl.B.exterior.coords)
LN=dict(L1=(S(pl.L1.coords),(255,86,86)),L2=(S(pl.L2.coords),(60,170,255)),BRT=(S(pl.BRT.coords),(120,230,120)),KTM=(S(pl.KTM.coords),(255,190,60)))
def master(t):
    """t local 0..6.9 (overlay part)"""
    fr=sat0().copy(); out=1-seg(t,6.45,6.95); 
    k=outc(seg(t,.0,.9))*out; bm=np.zeros((FH,FW),np.float32); poly(bm,BND); fr*=(1-(1-bm)*.42*k)[...,None]
    for n,t0 in ORDER:
        q=seg(t,t0,t0+.45)
        if q<=0: continue
        m,e=zmask(n); op=dict(rumah=.50,tasik=.78,air=.55,rwy=.95,term=.95,trk=.95,masjid=.9,cen=.9,spk=.55,spot=.95).get(n,.74); fl=.5*(1-q)
        fr=over(fr,m,ZC[n],op*outc(q)*out); fr=over(fr,e,(255,255,255),.75*outc(q)*out)
        if fl>0: fr=over(fr,m,(255,255,255),fl*out)
    q=io(seg(t,.1,1.2)); p=partial(np.vstack([BND,BND[:1]]),q); l=np.zeros((FH,FW),np.float32); line(l,p,4); fr+=(np.clip(cv2.GaussianBlur(l,(0,0),8)*2,0,1)*.55*out)[...,None]*np.array(GOLD[::-1],np.float32); fr=over(fr,l,GOLD2,out)
    for n,t0 in (('KTM',4.75),('L1',4.95),('L2',5.1),('BRT',5.3)):
        q=io(seg(t,t0,t0+.95)); pts,c=LN[n]
        if q<=0: continue
        p=partial(pts,q); l=np.zeros((FH,FW),np.float32); line(l,p,9 if n[0]!='K' else 7); fd=np.clip(np.minimum(XX-930,1790-XX)/170,0,1) if n[0]=='K' else 1; l=l*fd; fr=over(fr,l,(10,20,24),.7*out); l2=np.zeros_like(l); line(l2,p,5 if n[0]!='K' else 4); l2=l2*fd; fr=over(fr,l2,c,out)
    for n,t0 in (('L1',5.0),('L2',5.15)):
        for i,(s,xy) in enumerate(pl.STN[n]):
            q=seg(t,t0+.13*i,t0+.13*i+.25)
            if q>0: x,y=S(xy); m=np.zeros((40,40),np.float32); cv2.circle(m,(20,20),int(round(8*back(q))),1.,-1,cv2.LINE_AA); m2=np.zeros_like(m); cv2.circle(m2,(20,20),4,1.,-1,cv2.LINE_AA); im=np.zeros((40,40,4),np.float32); im[...,:3]=np.array([255,255,255],np.float32)*(1-m2[...,None])+np.array(LN[n][1][::-1],np.float32)*m2[...,None]; im[...,3]=m; fr=put(fr,im,x-20,y-20,out)
    for s,a,(lx,ly),t0,al in LAB:
        q=outc(seg(t,t0,t0+.4))*out
        if q<=0: continue
        im=chip(s); w,h=im.shape[1],im.shape[0]; ax,ay=S(a); px=lx-(w/2 if al=='c' else w if al=='r' else 0); py=ly-h/2; ex=clamp(ax,px+16,px+w-16); ey=py+h-6 if ay>ly else py+6
        if al=='r': ex,ey=px+w-6,ly
        g=np.zeros((FH,FW),np.float32); line(g,partial(np.float32([(ex,ey),(ax,ay)]),q),2); fr=over(fr,g,(255,255,255),.9*out); cv2.circle(g:=np.zeros((FH,FW),np.float32),(int(ax),int(ay)),5,1.,-1,cv2.LINE_AA); fr=over(fr,g,GOLD2,q)
        fr=put(fr,im,px,py+8*(1-q),q)
    return panel(fr,t,out)
@functools.lru_cache(64)
def chip(s,size=23):
    tx=text(s,600,size,(255,255,255),.01); w,h=tx.shape[1]-48+34,size+24; P=8; o=np.zeros((h+2*P,w+2*P,4),np.float32); m=np.zeros(o.shape[:2],np.float32); r=(h)//2
    cv2.rectangle(m,(P+r,P),(P+w-r,P+h),1.,-1); cv2.circle(m,(P+r,P+r),r,1.,-1,cv2.LINE_AA); cv2.circle(m,(P+w-r,P+r),r,1.,-1,cv2.LINE_AA); sh=cv2.GaussianBlur(m,(0,0),4)*.45; al=np.maximum(m*.88,sh*(1-m)); o[...,:3]=np.array((8,30,25)[::-1],np.float32); o[...,3]=al; f=o.copy(); f=put_rgba(f,tx,P+17-24,P+h/2-tx.shape[0]/2+1); return f
def put_rgba(base,im,x,y):
    x,y=int(round(x)),int(round(y)); h,w=im.shape[:2]; X0,Y0,X1,Y1=max(x,0),max(y,0),min(x+w,base.shape[1]),min(y+h,base.shape[0]); p=im[Y0-y:Y1-y,X0-x:X1-x]; b=base[Y0:Y1,X0:X1]; a=p[...,3:]; A=a+b[...,3:]*(1-a); b[...,:3]=np.where(A>1e-4,(p[...,:3]*a+b[...,:3]*b[...,3:]*(1-a))/np.maximum(A,1e-4),b[...,:3]); b[...,3:]=A; return base
_pg=np.clip(1-XX/620,0,1)**1.1
def panel(fr,t,out):
    k=outc(seg(t,.0,.7))*out; fr=over(fr,_pg,(4,20,17),.88*k); x=76
    def tx(s,wt,sz,y,t0,col=(255,255,255),tr=0.):
        nonlocal fr; q=outc(seg(t,t0,t0+.5)); fr=put(fr,text(s,wt,sz,col,tr,shadow=5),x-24-22*(1-q),y-24,q*out)
    tx('PELAN INDUK',600,24,150,.2,GOLD2,.24); tx('Salam City',800,66,184,.3); tx('Labu, Negeri Sembilan',500,27,268,.45,CREAM)
    n=int(round(32*outc(seg(t,2.0,3.0)))); 
    if t>2.0: tx(f'{n} km²',800,74,352,2.0,GOLD2); tx('keluasan bandar',500,25,442,2.2,CREAM)
    if t>3.9: v=int(round(100*outc(seg(t,3.9,4.9))))*1000; tx(f'{v:,}+',800,62,512,3.9,GOLD2); tx('penduduk',500,25,590,4.1,CREAM)
    for i,(s,c,t0) in enumerate((('LRT Laluan 1',LN['L1'][1],4.95),('LRT Laluan 2',LN['L2'][1],5.1),('BRT Salam',LN['BRT'][1],5.3),('KTM Komuter',LN['KTM'][1],4.75))):
        q=outc(seg(t,t0,t0+.4))*out; y=700+i*44
        if q>0: a=np.zeros((FH,FW),np.float32) if False else None; r=fr[y+13:y+19,x:x+44]; r*=(1-q); r+=np.array(c[::-1],np.float32)*q; fr=put(fr,text(s,600,25,(255,255,255),0.,shadow=5),x+62-24,y-24,q)
    return fr
# ---------- tilt ----------
P4u=np.load(W+'sat/P4.npy'); K=2
@functools.lru_cache(2)
def mips(city=False):
    if city:
        im=cv2.resize(P4u[1300:3100,1300:3500],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); a2=cv2.imread(W+'gen/after2.png'); f=40; a=np.zeros(a2.shape[:2],np.float32); a[f:-f,f:-f]=1; a=cv2.blur(a,(2*f+1,)*2)[...,None]; y,x=(1960-1300)*K,(1480-1300)*K; h,w=a2.shape[:2]; im[y:y+h,x:x+w]=(im[y:y+h,x:x+w]*(1-a)+a2*a).astype(np.uint8); o=(1300,1300)
    else: im=cv2.resize(P4u,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); o=(0,0)
    m=[im]
    for _ in range(5): m.append(cv2.pyrDown(m[-1]))
    return m,o
def view(cam,alt,head,pitch,hf,haze=1.0,city=False):
    mp,(ox,oy)=mips(city); f=FW/2/math.tan(math.radians(hf/2)); x=(XX-FW/2+.5)/f; y=(YY-FH/2+.5)/f; p=math.radians(pitch); h=math.radians(head); fw=math.cos(p)-y*math.sin(p); dn=math.sin(p)+y*math.cos(p)
    t=np.where(dn>1e-4,alt/9.262/np.maximum(dn,1e-4),1e9); e=(fw*math.sin(h)+x*math.cos(h))*t; n=(fw*math.cos(h)-x*math.sin(h))*t; mx=((cam[0]+e-ox)*K).astype(np.float32); my=((cam[1]-n-oy)*K).astype(np.float32)
    fp=np.clip(np.log2(np.maximum(t*np.sqrt(1/np.maximum(dn,1e-3))*K/f,1)),0,4.99); out=np.zeros((FH,FW,3),np.float32)
    for i in range(6):
        w=np.clip(1-np.abs(fp-i),0,1)[...,None]
        if w.max()>0: s=2**i; out+=cv2.remap(mp[i],np.clip((mx+.5)/s-.5,-1e4,3e4),np.clip((my+.5)/s-.5,-1e4,3e4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*w
    d=t*9.27/1000; hz=(1-np.exp(-np.maximum(d-2,0)/22*haze))[...,None]; sky=np.array([238,222,205],np.float32); out=out*(1-hz)+sky*hz; g=np.clip(-dn/.35,0,1)[...,None]
    return np.where((dn>1e-4)[...,None],out,sky*(1-g)+np.array([205,150,95],np.float32)*g)
def vproj(pt,cam,alt,head,pitch,hf):
    f=FW/2/math.tan(math.radians(hf/2)); p=math.radians(pitch); h=math.radians(head); e=(pt[0]-cam[0])*9.262; n=-(pt[1]-cam[1])*9.262; F=e*math.sin(h)+n*math.cos(h); R=e*math.cos(h)-n*math.sin(h); z=F*math.cos(p)+alt*math.sin(p); y=-F*math.sin(p)+alt*math.cos(p); return np.float32([FW/2+R/z*f-.5,FH/2+y/z*f-.5])
def tilt(t):
    """0..1.7 : top-down -> oblique, onto aerial_before"""
    k=io(seg(t,0,1.65)); A0=15000/2/math.tan(math.radians(36)); alt=math.exp(lerp(math.log(A0),math.log(1000),k)); q=max(0.,(alt-1000)/(A0-1000)); c=(lerp(1690,1890,q**.75),lerp(2430,2290,q**.75)); fr=view(c,alt,70*k,lerp(90,20,k**1.15),72,haze=k**2)
    return fr

# ---------- finished city from above: transit + airport ----------
def vline(pts,V,n=240):
    L=LineString(pts); P=np.array([L.interpolate(d,True).coords[0] for d in np.linspace(0,1,n)]); return np.array([vproj(p,*V) for p in P],np.float32)
def aim(tg,alt,head,pitch,hf):
    d=alt/math.tan(math.radians(pitch))/9.262; h=math.radians(head); return ((tg[0]-d*math.sin(h),tg[1]+d*math.cos(h)),alt,head,pitch,hf)
RW=(pl.SEP/2,pl.SEP/2-5.3)   # runway offsets as they sit in the image
def transit(t,D=1.7):
    k=io(seg(t,0,D+.4)); V=aim((lerp(1850,1935,k),lerp(2262,2275,k)),lerp(3000,4700,k),lerp(-16,0,k),lerp(62,74,k),62); fr=view(*V,haze=.15,city=True)*.80
    for n in ('BRT','L1','L2'):
        g=dict(BRT=pl.BRT,L1=pl.L1,L2=pl.L2)[n]; P=vline(g.coords,V); c=LN[n][1]; q=outc(seg(t,-.3,.7)); l=np.zeros((FH,FW),np.float32); pts=P if n=='BRT' else partial(P if n=='L1' else P,q); line(l,pts,10); gl=cv2.GaussianBlur(l,(0,0),10); fr+=(np.clip(gl*1.6,0,1)*.6)[...,None]*np.array(c[::-1],np.float32)*.6; fr=over(fr,l,(12,22,26),.55); l2=np.zeros_like(l); line(l2,pts,6); fr=over(fr,l2,c)
        for ph in np.arange(0,1,.34 if n!='BRT' else .2):
            u=(ph+t*.10*(1 if n!='L2' else -1))%1; i=u*(len(P)-1); j=int(i); a=P[j]; b=P[min(j+1,len(P)-1)]; d=b-a; d=d/max(np.linalg.norm(d),1e-3); p=a+(b-a)*(i-j); m=np.zeros((FH,FW),np.float32); line(m,[p-d*15,p+d*15],11); fr=over(fr,m,(255,255,255))
    x,y=vproj((1825,2250),*V); q=back(seg(t,.1,.55)); m=np.zeros((FH,FW),np.float32); poly(m,star(x,y,26*max(q,.01),22.5+t*20)); fr=over(fr,m,GOLD2); 
    for r in (0,.5): e=((t*.9+r)%1); m=np.zeros((FH,FW),np.float32); cv2.circle(m,(int(x),int(y)),int(26+70*e),1.,3,cv2.LINE_AA); fr=over(fr,m,GOLD2,(1-e)*.8)
    im=text('SALAM CENTRAL',800,40,track=.06,shadow=8); return put(fr,im,x-im.shape[1]-14,y-im.shape[0]/2,outc(seg(t,.2,.6)))
def runway(t,D=3.5):
    k=io(seg(t,0,D+.3)); hd=326; V=aim((2300,2362),lerp(5600,4900,k),lerp(hd-9,hd,k),lerp(68,82,k),62); fr=view(*V,haze=.12,city=True)*.86
    u,v,AC=pl.u,pl.v,pl.AC
    def rect(c,L,Wd): c=np.array(c,float); return [vproj(c+u*a*L/2+v*b*Wd/2,*V) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    for i,(s,t0) in enumerate(((1,.0),(-1,.35))):   # s=+1 : left (SW)
        q=outc(seg(t,t0,t0+.6)); c=AC+v*s*RW[i]; a,b=c-u*pl.RL/2,c+u*pl.RL/2; P=[vproj(a,*V),vproj(a+(b-a)*q,*V)]
        m=np.zeros((FH,FW),np.float32); poly(m,np.array(rect(c,pl.RL,7))); fr=over(fr,m,(255,255,255),.20*q); l=np.zeros_like(m); line(l,rect(c,pl.RL,8.5),3,closed=True); fr=over(fr,l,GOLD2,q)
        n='LANDASAN 1' if i==0 else 'LANDASAN 2'; im=text(n,800,34,track=.05,shadow=7); p=vproj(c-u*pl.RL*.40,*V); fr=put(fr,im,p[0]+(-im.shape[1]-2 if s>0 else 2),p[1]-im.shape[0]/2,q)
        # aircraft light running down the runway
        e=(t*.33+.1+.45*i)%1; p=vproj(a+(b-a)*(e if s>0 else 1-e),*V); m=np.zeros((FH,FW),np.float32); cv2.circle(m,(int(p[0]),int(p[1])),5,1.,-1,cv2.LINE_AA); g=cv2.GaussianBlur(m,(0,0),7)*4; fr+=np.clip(g,0,1)[...,None]*np.array((190,235,255),np.float32)*.8
    for s,t0,n,off in ((1,2.2,'DEK SPOTTER KIRI',-66),(-1,2.95,'DEK SPOTTER KANAN',62)):
        q=seg(t,t0,t0+.45)
        if q<=0: continue
        c=AC+v*s*(103 if s>0 else 103)+u*off; m=np.zeros((FH,FW),np.float32); poly(m,np.array(rect(c,54,22))); pu=.35+.25*math.sin((t-t0)*7); fr=over(fr,m,GOLD2,pu*q+.5*(1-q)); l=np.zeros_like(m); line(l,rect(c,54,22),4,closed=True); fr+=np.clip(cv2.GaussianBlur(l,(0,0),10)*2,0,1)[...,None]*np.array(GOLD[::-1],np.float32)*.6*q; fr=over(fr,l,GOLD2,q)
        p=vproj(c+v*s*14,*V); im=text(n,800,38,(255,255,255),.03,shadow=8); i=outc(q); fr=put(fr,im,p[0]+(-im.shape[1]+10-30*(1-i) if s>0 else -10+30*(1-i)),p[1]-im.shape[0]/2,i)
    return fr
