# Letak logo sebenar atas gambar baju: ikut bayang dan lipatan kain, cetak atau sulam.
import numpy as np, cv2, subprocess, sys, os
from brand import logo, text
W,H,S=1664,2080,2
GD,GL='#e2aa45','#bf8f4d'       # emas atas gelap / atas cerah (daripada fail logo)
INK='#1d1f25'
def place(x,y,w,parts,gold,ink,box):
    """box = (x0,y0,x1,y1) bahagian logo dalam ruang asal 1039x700; (x,y)= tengah"""
    k=w/(box[2]-box[0]);cx,cy=(box[0]+box[2])/2,(box[1]+box[3])/2
    return f'<g transform="translate({x} {y}) scale({k}) translate({-cx} {-cy})">{logo(gold,ink,parts)}</g>'
LOCK=(16,15,1024,622);FULL=(16,15,1024,686);WORD=(16,433,1024,622);WTAG=(16,433,1024,686)
def name(x,y,size,ink,anchor='c'):
    d,w=text('Nabil Ahnaf','Archivo-Exp600.ttf',x,y,size,track=size*.012,anchor=anchor);return f'<path d="{d}" fill="{ink}"/>',w
def tagline(x,y,width,ink):
    # tagline Title Case, saiz dikira supaya lebarnya sama dengan perkataan SALAM
    T='Your Trusted Automotive Partner';_,w=text(T,'Archivo-Exp500.ttf',0,0,100,track=1.5);z=width/w*100
    d,_=text(T,'Archivo-Exp500.ttf',x,y,z,track=z*.015,anchor='c');print('saiz tagline',round(z,1));return f'<path d="{d}" fill="{ink}"/>'
def swoosh(mir=False):
    top='M250 1092C600 1078 860 1212 1040 1372C1170 1488 1290 1560 1440 1584'
    band='M250 1092C600 1078 860 1212 1040 1372C1170 1488 1290 1560 1440 1584L1440 1606C1278 1582 1154 1506 1028 1392C852 1236 596 1092 250 1098Z'
    pan='M250 1112C590 1108 838 1254 1012 1412C1140 1528 1270 1604 1440 1628L1440 2080L250 2080Z'
    lines=''.join(f'<path d="M{x} 2090L{x+680} 1090" stroke="#fff" stroke-width="2.2" stroke-opacity=".05"/>' for x in range(-460,1500,22))
    g=f'<clipPath id="p"><path d="{pan}"/></clipPath><path d="{pan}" fill="#8f98a8" fill-opacity=".13"/><g clip-path="url(#p)">{lines}</g><path d="{band}" fill="{GD}"/>'
    return f'<g transform="translate({W} 0) scale(-1 1)">{g}</g>' if mir else g
PX,PY,PWD,PHT=1098,729,207,234                       # poket: tengah atas (x,y), 11.5 x 13 cm
def ppath(i=0,top=0):
    # bentuk poket: bucu bawah tirus ke tengah; i = jarak ke dalam
    l,r,t=PX-PWD/2+i,PX+PWD/2-i,PY+top;b=PY+PHT-34;q=10
    k=i*.32
    return f'M{l} {t}C{l+.8} {t+70} {l+1.6} {b-70} {l+1.2} {b-q-k}Q{l+1.2} {b-k} {l+q+1} {b+q*.32-k}L{PX-9} {PY+PHT-i*1.06-3}Q{PX} {PY+PHT-i*1.06+.5} {PX+9} {PY+PHT-i*1.06-3}L{r-q-1} {b+q*.32-k}Q{r-1.2} {b-k} {r-1.2} {b-q-k}C{r-1.6} {b-70} {r-.8} {t+70} {r} {t}'
def pocket(c,Y,q):
    # panel poket daripada kain yang sama: lipatan lebih rata, bayang nipis, jahitan tepi
    H2,W2=Y.shape;R=lambda sv,nm:render(sv,f'art/{nm}.png')
    M=R(f'<path d="{ppath()}Z" fill="#fff"/>','pk_m')[:,:,3]
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32)
    Lb=cv2.resize(cv2.GaussianBlur(q,(0,0),16),(W2,H2));mu=Lb[M>.5].mean()
    hem=np.clip(1-np.abs((yy/S-PY)-2)/3,0,1)                       # lipatan mulut poket kena cahaya
    sh=(mu/np.maximum(Lb,.02))**.80*1.13
    b=cv2.GaussianBlur(M,(0,0),2.0);gx=cv2.Sobel(b,cv2.CV_32F,1,0);gy=cv2.Sobel(b,cv2.CV_32F,0,1)
    bev=np.clip((gx*.5+gy)*.55,-.22,.22)+hem*.10
    wv=(np.sin((yy/S-PY)/34+xx/S/60)*.012+np.sin(xx/S/23)*.008)     # kain tak rata betul
    pn=c*(sh*(1+bev+wv))[:,:,None]
    sd=cv2.GaussianBlur(np.roll(M,(7,4),(0,1)),(0,0),6)*.55;ct=cv2.GaussianBlur(cv2.dilate(M,np.ones((3,3))),(0,0),1.6)*.62
    out=c*(1-np.maximum(sd,ct)*(1-M))[:,:,None]
    out=out*(1-M[:,:,None])+pn*M[:,:,None]
    hy=PY+44;st='fill="none" stroke-linecap="round" stroke-width="1.5" stroke-dasharray="5.2 2.6"'
    tack=''.join(f'<path d="M{x} {PY+2}h9M{x} {PY+4.4}h9M{x} {PY+6.8}h9M{x} {PY+9.2}h9" stroke-width="1.1"/>' for x in (PX-PWD/2+2.5,PX+PWD/2-11.5))
    sew=f'<path d="{ppath(4.5,1)}" {st}/><path d="M{PX-PWD/2+5} {hy}Q{PX} {hy+1.6} {PX+PWD/2-5} {hy}" {st}/>'+tack
    D=R(f'<g stroke="#000" transform="translate(.7 1.1)">{sew}</g>','pk_d')[:,:,3:]*.55
    T=R(f'<g stroke="#fff">{sew}</g>','pk_t')[:,:,3:]*.80
    out=out*(1-D);th=np.array([0x5a,0x54,0x52],np.float32)/255
    return out*(1-T)+th*T
ART={
 'polo_f':[('print',swoosh()),('print',place(1112,590,186,('mark','salam','auto'),GD,'#fff',LOCK)+name(553,604,27,'#fff')[0])],
 'polo_b':[('print',swoosh(True)),('print',place(832,540,600,('salam','auto'),GD,'#fff',WORD)+tagline(832,664,600,'#fff'))],
 'cotton_f':[('sulam',place(1108,600,186,('mark','salam','auto'),GL,INK,LOCK)+name(560,614,27,INK)[0])],
 'cotton_b':[('print',place(832,700,620,('mark','salam','auto'),GL,INK,LOCK)+tagline(832,948,620,INK))],
 'cotton_f_gelap':[('sulam',place(1108,600,186,('mark','salam','auto'),GD,'#f4f3ef',LOCK)+name(560,614,27,'#f4f3ef')[0])],
 'cotton_b_gelap':[('print',place(832,700,620,('mark','salam','auto'),GD,'#fff',LOCK)+tagline(832,948,620,'#fff'))],
 'kemeja_f_gelap':[('poket',''),('sulam',place(568,684,180,('mark','salam','auto'),GD,'#f4f3ef',LOCK)+name(PX,700,26,'#f4f3ef')[0])],
 'kemeja_b_gelap':[('sulam',place(832,395,520,('salam','auto'),GD,'#f4f3ef',WORD)+tagline(832,503,520,'#f4f3ef'))],
 'kemeja_f':[('sulam',place(1096,684,180,('mark','salam','auto'),GL,INK,LOCK)+name(566,698,26,INK)[0])],
 'kemeja_b':[('sulam',place(832,392,380,('salam','auto'),GD,'#fff',WORD))],
}
def render(svg,out):
    tmp=out[:-4]+'.svg'
    open(tmp,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{svg}</svg>')
    subprocess.run(['node','rsvg.cjs',os.path.abspath(tmp),out,str(W),str(H),str(S)],check=True)
    return cv2.imread(out,-1).astype(np.float32)/255
def run(n):
    g=cv2.imread(f'raw/{n}.png',-1).astype(np.float32)/255
    g=cv2.resize(g,(W*S,H*S),interpolation=cv2.INTER_LANCZOS4).clip(0,1);a=g[:,:,3:];c=g[:,:,:3]
    a=np.where(a<.04,0,a)
    if n in('kemeja_f','kemeja_b'):
        c=white_neutral(c)
        if n=='kemeja_b': c=dark_match(c)
    Y=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY);q=cv2.resize(Y,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);Yb=cv2.resize(cv2.GaussianBlur(q,(0,0),7),(W*S,H*S))
    gx=cv2.Sobel(Yb,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(Yb,cv2.CV_32F,0,1,ksize=3)
    dark=np.median(Y[int(H*S*.45):int(H*S*.6),int(W*S*.4):int(W*S*.6)])<.4
    for i,(mode,svg) in enumerate(ART[n]):
        if mode=='poket':
            c=pocket(c,Y,q);Y=cv2.cvtColor(c.astype(np.float32),cv2.COLOR_BGR2GRAY);continue
        A=render(svg,f'art/{n}_{i}.png')
        yy,xx=np.mgrid[0:H*S,0:W*S].astype(np.float32);k=900 if dark else 500
        A=cv2.remap(A,(xx+np.clip(gx*k,-4,4)).astype(np.float32),(yy+np.clip(gy*k,-4,4)).astype(np.float32),cv2.INTER_LINEAR)
        al=A[:,:,3:];rgb=A[:,:,:3]
        m=(al[:,:,0]>.5)
        ref=cv2.resize(cv2.GaussianBlur(q,(0,0),30),(W*S,H*S))*.5+np.median(Y[m])*.5
        sh=(Y/np.maximum(ref,.02));sh=np.clip(sh,.6,1.4)
        sh=1+(sh-1)*(.55 if dark else 1.0)
        if n=='kemeja_b':sh=1+(sh-1)*.7
        if mode=='sulam':
            t=np.sin((xx*.82+yy*.57)*2*np.pi/5.2)*.5+np.sin((xx*.82+yy*.57)*2*np.pi/5.2+xx*.7)*.12
            al2=al[:,:,0];b=cv2.GaussianBlur(al2,(0,0),2.2);bx=cv2.Sobel(b,cv2.CV_32F,1,0);by=cv2.Sobel(b,cv2.CV_32F,0,1)
            sh=sh*(1+.13*t)+np.clip((bx+by)*.9,-.28,.28)
            sd=cv2.GaussianBlur(np.roll(al2,(3,3),(0,1)),(0,0),2.4)*(1-al2)
            c=c*(1-.27*sd[:,:,None]); lift=.05
            rgb=rgb+lift*(1-rgb)*(.4+.6*(t[:,:,None]>0))
        x=(rgb*sh[:,:,None]).clip(0,1)
        if mode=='print' and not dark: x=x*.97+c*.03
        c=c*(1-al)+x*al if True else c
    o=np.dstack([c.clip(0,1),a if a.ndim==3 else a[:,:,None]])
    cv2.imwrite(f'out/{n}.png',(o*255).round().astype(np.uint8));print(n)
def white_neutral(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);w=np.clip((hsv[:,:,2]-.62)/.2,0,1)*np.clip((.22-hsv[:,:,1])/.1,0,1)
    Yc=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY)[:,:,None];neu=Yc*np.array([.985,.995,1.0],np.float32)
    w=w[:,:,None]*.8;return (c*(1-w)+neu*w).astype(np.float32)
def dark_match(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);w=np.clip((.45-hsv[:,:,2])/.12,0,1)*np.clip((.35-hsv[:,:,1])/.15,0,1)
    w=w[:,:,None];return (c*(1-w)+c*.74*w).astype(np.float32)
if __name__=='__main__':
    for n in (sys.argv[1:] or ART): run(n)
