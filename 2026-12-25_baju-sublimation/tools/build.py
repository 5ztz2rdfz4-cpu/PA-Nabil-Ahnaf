import sys;sys.path.insert(0,'.')
import cv2,numpy as np,onnxruntime as ort,poly
from poly import snap,mask
from trace import run,auto,T
from t2 import start
so=ort.SessionOptions();so.intra_op_num_threads=2
LM=None
def lama(img,m):
    """isi kawasan m (uint8) ikut corak sekeliling; kerja dalam petak 512"""
    global LM
    LM=LM or ort.InferenceSession('mdl/lama.onnx',so)
    ys,xs=np.where(m>0);cx,cy=(xs.min()+xs.max())//2,(ys.min()+ys.max())//2;L=int(max(xs.max()-xs.min(),ys.max()-ys.min())*1.9)//2
    x0,y0=max(cx-L,0),max(cy-L,0);x1,y1=min(cx+L,img.shape[1]),min(cy+L,img.shape[0])
    c=img[y0:y1,x0:x1];mm=m[y0:y1,x0:x1];a=cv2.resize(c,(512,512),interpolation=cv2.INTER_AREA);b=(cv2.resize(mm,(512,512))>20).astype(np.float32)
    n=[i.name for i in LM.get_inputs()]
    r=LM.run(None,{n[0]:a[:,:,::-1].astype(np.float32).transpose(2,0,1)[None]/255,n[1]:b[None,None]})[0][0].transpose(1,2,0)[:,:,::-1]
    r=r if r.max()>2 else r*255
    r=cv2.resize(r.clip(0,255),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC);w=cv2.GaussianBlur(cv2.dilate(mm,np.ones((9,9))),(0,0),4)[:,:,None]/255.
    o=img.copy();o[y0:y1,x0:x1]=(c*(1-w)+r*w).clip(0,255).astype(np.uint8);return o
def licin(img,m,k=8):
    """isi licin (membran) untuk kain polos: sambung warna tepi tanpa corak"""
    from scipy.sparse import lil_matrix,csr_matrix
    from scipy.sparse.linalg import spsolve
    h,w=img.shape[0]//k,img.shape[1]//k;d=cv2.GaussianBlur(cv2.medianBlur(cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA),5),(0,0),1.5).astype(float)
    b=cv2.dilate((cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)>8).astype(np.uint8),np.ones((3,3)))>0
    idx=-np.ones((h,w),int);ys,xs=np.where(b);idx[ys,xs]=np.arange(len(ys));r,c,v=[],[],[];rhs=np.zeros((len(ys),3));dg=np.zeros(len(ys))
    for ay,ax in((0,1),(0,-1),(1,0),(-1,0)):
        Y,X=(ys+ay).clip(0,h-1),(xs+ax).clip(0,w-1);j=idx[Y,X];q=j>=0;dg+=1
        r+=list(np.where(q)[0]);c+=list(j[q]);v+=[-1.]*int(q.sum());rhs[~q]+=d[Y[~q],X[~q]]
    r+=list(range(len(ys)));c+=list(range(len(ys)));v+=list(dg);A=csr_matrix((v,(r,c)),shape=(len(ys),)*2)
    d[ys,xs]=spsolve(A.tocsc(),rhs).reshape(-1,3);f=cv2.resize(d,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_CUBIC)
    W=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),6)[:,:,None]/255.;return (img*(1-W)+f*W).clip(0,255).astype(np.uint8)
def org(n):
    if n=='BS25182': return 1380.,1000.,.6
    (x0,y0),_=T[n];return x0*4.,(y0-40)*4.,.8
BOX={'BS25182':((435,430,530,553),(856,418,1024,547)),'BS25127':((583,596,710,754),(1160,576,1390,744)),'BS24600':((563,578,690,737),(1128,560,1347,727)),
'BS25069':((560,603,695,768),(1140,580,1390,758)),'BS25038':((564,590,700,758),(1140,570,1390,748))}
# simpang kolar/bahu kiri, kanan; hujung bawah belahan butang (paparan)
NK={'BS25182':((500,143),(922,145),(700,615)),'BS25127':((672,200),(1250,200),(950,835)),'BS24600':((640,200),(1215,196),(930,800)),
'BS25069':((655,185),(1230,203),(940,830)),'BS25038':((650,183),(1225,188),(940,820))}
CB=np.array([(130,262),(145,210),(165,155),(200,120),(250,95),(305,78),(420,80),(640,92),(960,90),(1040,100),(1090,130),(1120,165),(1145,230),(1165,295)],float)/6.4+(540,95)
def reg(n):
    if n=='BS25182': return 1.,0.,0.
    A=cv2.imread('src/BS25182.jpg',0)[98:160,545:738];B=cv2.imread(f'src/{n}.jpg',0)[:300];best=(-1,)
    for s in np.arange(.98,1.06,.005):
        t=cv2.resize(A,None,fx=s,fy=s,interpolation=1);r=cv2.matchTemplate(B,t,5);_,v,_,p=cv2.minMaxLoc(r)
        if v>best[0]: best=(v,s,p[0]-545*s,p[1]-98*s)
    print(n,'kolar belakang',best);return best[1:]
POLOS={'BS25182'}
ER={'BS25182':9,'BS25127':9,'BS24600':5}
ULANG={'BS25127':(0,1)}                           # corak berulang: ambil corak satu ulangan di bawah
def ulang(img,m,n):
    """isi guna corak kain yang sama, satu ulangan ke bawah; cahaya ikut kain sekeliling"""
    ys,xs=np.where(m>0);g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.float32);hp=g-cv2.GaussianBlur(g,(0,0),14)
    x0,x1=xs.min(),xs.max();y1=ys.max();best=(-9,)
    # cari anjakan: padankan jalur bawah kawasan dengan kain di bawahnya
    t=hp[y1+30:y1+330,x0-40:x1+40];R=hp[y1+430:y1+1000,x0-80:x1+80];r=cv2.matchTemplate(R,t,5);_,v,_,p=cv2.minMaxLoc(r);dy=p[1]+400;dx=p[0]-40
    print(n,'ulangan',v,dx,dy)
    S=np.roll(img,(-dy,-dx),(0,1)).astype(np.float32);d=S/(cv2.GaussianBlur(S,(0,0),40)+1e-3)
    f=licin(img,m).astype(np.float32)*np.clip(d,.3,3)**.55;W=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),8)[:,:,None]/255.
    return (img*(1-W)+f*W).clip(0,255).astype(np.uint8)
def isi(img,m,n,blk=False):
    if n in POLOS: return licin(img,m)
    o=lama(img,m)
    if blk and n in ULANG:
        ys,xs=np.where(m>0);w=xs.max()-xs.min();m2=m.copy();m2[:,:xs.min()+int(w*.2)]=0;m2[:,xs.max()-int(w*.2):]=0;o=ulang(o,m2,n)
    return o
def go(n):
    i,q,m=run(n);ox,oy,k=org(n);U=lambda p:(np.array(p,float)/k+(ox,oy))
    M=np.zeros(i.shape[:2],np.uint8)
    if n in('BS25069','BS25038'):
        # imej sumber kabur: buang latar putih di tepi kelim, dan sisa kuning di sekeliling logo contoh
        g=cv2.GaussianBlur(i,(0,0),1.5).min(2);ed=m-cv2.erode(m,np.ones((3,3),np.uint8),iterations=45);bw=((g>165)&(ed>0)).astype(np.uint8);bw[:int(q[:,1].min()+1900)]=0
        m[cv2.dilate(bw,np.ones((13,13)))>0]=0;nl,l,st,_=cv2.connectedComponentsWithStats((m>128).astype(np.uint8));m[l!=1+st[1:,4].argmax()]=0
        i=i.copy();gy=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
        z=np.ones(m.shape,np.float32)
        if n=='BS25038':
            z[:]=0
            for b in BOX[n]:
                (x0,y0),(x1,y1)=U(b[:2]).astype(int),U(b[2:]).astype(int);z[y0-70:y1+70,x0-70:x1+70]=1
            z=cv2.GaussianBlur(z,(0,0),12)
        z=z[:,:,None];neu=gy[:,:,None]*np.array([1.01,1.,1.]);i=(i*(1-z)+neu*z).clip(0,255).astype(np.uint8)
    cl=i
    D=55 if n in('BS25069','BS25038') else 25
    for b in BOX[n]:
        M[:]=0;(x0,y0),(x1,y1)=U(b[:2]).astype(int),U(b[2:]).astype(int)
        c=i[y0:y1,x0:x1].astype(float);loc=(c.max(2)>cv2.GaussianBlur(c.max(2),(0,0),1)*0+118)|((c.max(2)-c.min(2))>45)
        mm=cv2.dilate(loc.astype(np.uint8)*255,cv2.getStructuringElement(2,(D,D)));M[y0:y1,x0:x1]=mm if n!='BS24600' or 1 else 255
        cl=isi(cl,M,n)
    # ---- depan
    x0,y0=(q.min(0)-60).astype(int);W,H=(q.max(0)-q.min(0)+120).astype(int)
    if n=='BS24600':                            # buang jalur gelap baju belakang di tepi panel emas/putih
        g=cv2.GaussianBlur(i,(0,0),1.5).max(2)
        ya,yb=int((1153/.8)+oy),int(q[:,1].max())-10;Lx=np.full(yb-ya,np.nan);Rx=Lx.copy()
        for r in range(ya,yb):
            e=np.where(m[r]>128)[0];a,b=e[0],e[-1]
            if b-a>1750: continue
            u=np.where(g[r,a:a+60]>105)[0];v=np.where(g[r,b-60:b]>105)[0]
            if len(u): Lx[r-ya]=a+u[0]
            if len(v): Rx[r-ya]=b-60+v[-1]
        from scipy.ndimage import median_filter,gaussian_filter1d
        t=np.arange(yb-ya);ok=~np.isnan(Lx)&~np.isnan(Rx)
        fx=lambda z:gaussian_filter1d(median_filter(np.interp(t,t[ok],z[ok]),61),12);Lx,Rx=fx(Lx),fx(Rx)
        for r in t[ok]: m[ya+r,:int(Lx[r])+2]=0;m[ya+r,int(Rx[r])-1:]=0
    al=cv2.GaussianBlur(cv2.erode(m,np.ones((ER.get(n,3),)*2)),(0,0),1.1)
    if n in('BS25069','BS25038'):               # lengan kanan dalam katalog pudar: guna cermin lengan kiri
        pass
    F=np.dstack([cl,al])[y0:y0+H,x0:x0+W]
    ctr=[(U(((b[0]+b[2])/2,(b[1]+b[3])/2))-(x0,y0)).tolist() for b in BOX[n]]
    cv2.imwrite(f'kosong_{n}_f.png',F)
    # ---- belakang: cermin depan + kolar belakang sebenar daripada katalog
    jl,jr,pb=(U(p)-(x0,y0) for p in NK[n]);B=cv2.flip(F,1);jl2,jr2=np.array([W-1-jr[0],jr[1]]),np.array([W-1-jl[0],jl[1]]);pbx=W-1-pb[0]
    s,dx,dy=reg(n);cb=(CB*s+(dx,dy)-(0,40))*4;poly.CORNER={0,len(cb)-1}
    big=np.vstack([cb,cb[-1]+(-60,120),cb[0]+(60,120)]).astype(np.float32);sn=snap(i,big,10)
    dd=np.hypot(*(sn-cb[0]).T).argmin();ee=np.hypot(*(sn-cb[-1]).T).argmin();sc=sn[min(dd,ee):max(dd,ee)+1]
    a,b=sc[0],sc[-1];S=np.linalg.norm(jr2-jl2)/np.linalg.norm(b-a)*1.0;S=(S,S*1.0)
    mid=(a+b)/2;tm=(jl2+jr2)/2;A=np.float32([[S[0],0,tm[0]-S[0]*mid[0]],[0,S[1],tm[1]-S[1]*mid[1]+10]])
    P=cv2.warpAffine(i,A,(int(W),int(H)),flags=cv2.INTER_CUBIC,borderValue=(255,255,255));sc=sc@A[:,:2].T+A[:,2]
    # topeng tampalan kolar: garis luar kolar + jalur bawah jahitan
    drop={'BS25127':14,'BS24600':16,'BS25069':14}.get(n,48)*S[0]
    lo=np.array([(sc[-1][0]+16,sc[-1][1]+22),(sc[-1][0]-40,sc[-1][1]+drop*.7),(tm[0]+100,sc[-1][1]+drop*1.35),(tm[0]-100,sc[-1][1]+drop*1.35),(sc[0][0]+40,sc[0][1]+drop*.7),(sc[0][0]-16,sc[0][1]+22)])
    cm=mask(np.vstack([sc,lo]).astype(np.float32),(int(H),int(W)));
    c3=B[:,:,:3].copy();al2=B[:,:,3].copy()
    # kawasan kolar+butang depan yang perlu diisi
    hole=np.zeros((H,W),np.uint8);yT=int(min(jl2[1],jr2[1])-170);half=lambda t:t
    poly1=np.array([(jl2[0]-24,yT),(jr2[0]+24,yT),(jr2[0]+24,jr2[1]+60),(jr2[0]-15,jr2[1]+290),(pbx+110,jr2[1]+330),(pbx+95,pb[1]+15),(pbx-105,pb[1]+15),(pbx-110,jl2[1]+330),(jl2[0]+15,jl2[1]+290),(jl2[0]-24,jl2[1]+60)],np.int32)
    cv2.fillPoly(hole,[poly1],255)
    in_=cv2.erode(cm,np.ones((13,13)));cw=cv2.GaussianBlur(cm,(0,0),1.1).astype(float)/255;yg=np.arange(H)[:,None];lim=sc[-1][1]+drop*np.interp(np.arange(W),[sc[0][0],tm[0]-60,tm[0]+60,sc[-1][0]],[.7,1.3,1.3,.7])[None];cw=(cw*np.clip((lim-yg)/26,0,1))[:,:,None]
    # luar baju -> isi dengan warna gelap supaya LaMa tak tarik latar
    hole[cw[:,:,0]>.98]=0
    up=np.zeros_like(hole);yy=np.arange(H)[:,None]*np.ones((1,W));jy=np.interp(np.arange(W),[jl2[0],jr2[0]],[jl2[1],jr2[1]]);hole[yy<jy[None]-6]=0
    bg=al2<200;c3t=(c3*(1-cw)+P*cw).astype(np.uint8)
    c3=isi(c3t,hole,n,True);c3=(c3*(1-cw)+P*cw).astype(np.uint8)
    if n in POLOS:                               # kosongkan titik emas di belakang logo dan baris TikTok
        z=np.zeros((H,W),np.uint8);X,Y0=int(tm[0]),int(sc[-1][1]+48*S[0]*1.2+95);reg_=np.s_[Y0-20:Y0+700,X-430:X+430]
        t=c3[reg_].astype(int);z[reg_]=cv2.dilate(((t.max(2)-t.min(2))>38).astype(np.uint8)*255,np.ones((25,25)));c3=licin(c3,z) if z.any() else c3
    # garis luar baru
    outm=al2.copy();outm[(yy<jy[None]+4)&(np.arange(W)[None]>jl2[0]-2)&(np.arange(W)[None]<jr2[0]+2)]=0
    al3=np.maximum(outm,cv2.GaussianBlur(cv2.erode(cm,np.ones((3,3))),(0,0),1.1));al3=np.maximum(al3,cv2.morphologyEx(al3,cv2.MORPH_CLOSE,np.ones((9,9))))
    cv2.imwrite(f'kosong_{n}_b.png',np.dstack([c3,al3]))
    import json;json.dump(dict(logo=ctr[1],nama=ctr[0],W=int(W),H=int(H),belakang=[float(tm[0]),float(sc[-1][1]+48*S[0]*1.2)]),open(f'pos_{n}.json','w'))
    g=lambda z:(255*(z[:,:,:3]/255.)**.6*(z[:,:,3:]/255.)+np.array([225,215,210.])*(1-z[:,:,3:]/255.)).astype(np.uint8)
    pr=np.hstack([g(F),g(np.dstack([c3,al3]))]);cv2.imwrite(f'v_{n}.png',cv2.resize(pr,None,fx=.38,fy=.38,interpolation=3))
for n in sys.argv[1:]: go(n)
