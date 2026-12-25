# sudut tepat: sisi kanan, sisi kiri, depan, belakang
import komp,sys,cv2,numpy as np
from komp import *
from seni import *
def buat_sisi(kiri):
    import tepi
    komp.S=2;I=cv2.resize(tepi.asas(),None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(I,(0,0),1.8);I=cv2.addWeighted(I,1.3,b,-.3,0)
    pt=lambda P:[p for p in P]
    if kiri: I=I[:,::-1].copy()
    W=tepi.W;fx=(lambda p:np.array([[W-x,y] for x,y in p])) if kiri else (lambda p:np.asarray(p))
    sh=I.shape[:2];q=2750/1040.;x0=1443
    iv=lambda p:np.stack([((x0-(W-p[:,0])) if kiri else -(x0-p[:,0]))*q,(p[:,1]-685.5)*q+DY],1)
    k=2;ox=100 if kiri else -3500;art=rend(sisi(kiri,('corak','logo','kontak','qr')),ox,-1400,3400,1500,k,'a_tepi'+'RL'[kiri])
    roi=(150,360,1290,712);roi=(W-roi[2],roi[1],W-roi[0],roi[3]) if kiri else roi
    O=lap(sh,roi,iv,art,ox,-1400,k);a,bb=tepi.a,tepi.b
    # had: badan bawah tepi cermin, tolak lampu, pemegang, lengkung tayar
    badan=[fx(np.vstack([a('60,430 280,452 790,405 1580,430'),bb('860,470 868,560 862,700 858,900 836,1000 815,1034 0,1022'),a('1010,1010 940,1008 925,960 895,880 825,795 720,742 600,737 500,776 418,866 360,960 60,900')]))]
    pg=[fx(a('816,470 850,460 890,460 905,447 955,447 970,462 1015,466 1020,490 1005,505 970,510 950,530 910,530 890,510 830,505')),fx(bb('90,505 110,495 165,496 185,481 235,481 255,494 300,502 302,530 290,545 250,548 235,567 185,567 168,546 100,540')),fx(a('55,415 130,408 276,436 278,452 110,526 55,520'))]
    M=pmask(sh,badan)*(1-pmask(sh,pg))
    se=garis(sh,[fx(a('790,400 757,462 758,560 773,645 803,702 860,757 912,828 953,905 980,985 1010,1012')),fx(bb('38,430 48,500 52,640 50,820 46,1016'))],.8)
    E=cahaya(sh,.62,.90,400,720,I,.18);I=gam(I,O,E,M,.85,se);
    # sambung langit dan jalan supaya penuh muka surat
    Z=cv2.imread('../pd/bi-000.jpg')[230:1600,760:2700].astype(np.float32);Z=np.clip(Z*.62+kelabu(Z)*.38,0,255).astype(np.uint8);Z=cv2.resize(Z,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    if kiri: Z=Z[:,::-1].copy()
    o=660;w=np.ones(I.shape[0],np.float32);w[:60]=np.linspace(0,1,60);w[-60:]=np.linspace(1,0,60);w=w[:,None,None];Z[o:o+I.shape[0]]=(Z[o:o+I.shape[0]]*(1-w)+I*w).astype(np.uint8);I=Z
    cv2.imwrite('siap_'+('kiri' if kiri else 'kanan')+'.png',I);return I
DY=22
def kelabu(I,s=.0): L=I@np.array([.114,.587,.299],np.float32);return L[:,:,None]*(1-s)+I*s
def buat_depan():
    komp.S=1;C=cv2.imread('../pd/g1-015.png').astype(np.float32);A=cv2.imread('../pd/g1-016.png',0).astype(np.float32)/255
    P=cv2.imread('../pd/G1-01.png').astype(np.float32);f=P.shape[1]/2296
    sc=1.0;h,w=C.shape[:2]
    # cari letak kereta atas halaman
    t=cv2.resize(C.astype(np.uint8),None,fx=.25,fy=.25,interpolation=3);best=None
    for z in np.arange(.80,.845,.0025):
        tt=cv2.resize(t,None,fx=z,fy=z,interpolation=3)[60:380,80:-80];r=cv2.minMaxLoc(cv2.matchTemplate(cv2.resize(P.astype(np.uint8),None,fx=.25,fy=.25,interpolation=3),tt,5))
        if best is None or r[1]>best[0]: best=(r[1],z,r[3])
    _,z,(px,py)=best;print('padan',best);px=(px-80)*4;py=(py-60)*4
    B=kelabu(P)
    # buang tulisan katalog di penjuru: isi semula latar lembut daripada piksel sekeliling
    d=8;lo=cv2.resize(cv2.GaussianBlur(B[:,:,0],(0,0),4),None,fx=1/d,fy=1/d,interpolation=3);g=f/d;mk=np.zeros(lo.shape,bool);mk[int(22*g):int(400*g),int(1715*g):int(2262*g)]=1
    x=lo.copy();x[mk]=np.median(lo[int(400*g)+2:int(430*g),int(1715*g):int(2262*g)])
    for _ in range(9000): y=cv2.blur(x,(3,3));x[mk]=y[mk]
    F_=cv2.resize(x,(B.shape[1],B.shape[0]),interpolation=cv2.INTER_CUBIC)[:,:,None]+np.random.default_rng(1).normal(0,1.2,B.shape[:2])[:,:,None];m2=cv2.GaussianBlur(cv2.resize(mk.astype(np.float32),(B.shape[1],B.shape[0])),(0,0),4)[:,:,None];m2=np.clip(m2*1.6,0,1);B=(B*(1-m2)+F_*m2).astype(np.float32)
    u=1/z;M=np.float32([[u,0,-px*u],[0,u,-py*u]]);wd=int(2*(1197-310)*f*u);hd=int((1420-225)*f*u);M[0,2]-=((310*f)-px)*u-0-(-px*u+px*u);ox=(px-310*f)*u;oy=(py-225*f)*u
    G_=cv2.warpAffine(B,np.float32([[u,0,-310*f*u],[0,u,-225*f*u]]),(wd,hd),flags=cv2.INTER_CUBIC);G_=(np.maximum(G_,0)/255)**.92*255*np.array([1.03,1.,.97])
    L=kelabu(C)/255;sat=np.clip((C[:,:,2]-C[:,:,0])/np.maximum(C.max(2),8)*2.2,0,1);sat=cv2.GaussianBlur(sat,(0,0),1.2)[:,:,None]
    v=(L*(1-sat)+(L**1.12*.86)*sat)*255*np.array([1.05,1.,.97])
    v=v.astype(np.float32)
    # plat kosong
    pl=np.zeros((h,w),np.float32);cv2.rectangle(pl,(868,1436),(1708,1604),1,-1);pl=cv2.GaussianBlur(pl,(0,0),2)[:,:,None];gr=np.linspace(24,13,h)[:,None,None];v=v*(1-pl)+gr*pl
    A=A.copy();A[600:1850,900:1700]=1;A[250:480,950:1550]=np.where(A[250:480,950:1550]<.99,1,A[250:480,950:1550])
    T=np.float32([[1,0,ox],[0,1,oy]]);V=cv2.warpAffine(v,T,(wd,hd),flags=cv2.INTER_CUBIC);Q=cv2.warpAffine(A,T,(wd,hd))[:,:,None]
    I=np.clip(G_*(1-Q)+V*Q,0,255).astype(np.uint8);sh=I.shape[:2]
    c=1284;D=np.float32([(c-488,538),(c+488,538),(c+568,800),(c-568,800)])+np.float32([ox,oy]);H=cv2.getPerspectiveTransform(D,np.float32([(-400,0),(400,0),(400,830),(-400,830)]));hv=lambda p:cv2.perspectiveTransform(np.asarray(p,float).reshape(1,-1,2),H)[0]
    a=rend(lg(0,285,620,('mark','salam','auto')),-400,-100,800,860,3,'a_bonet');O=lap(sh,(int(c-520+ox),int(545+oy),int(c+520+ox),int(795+oy)),hv,a,-400,-100,3)
    I=gam(I,O,np.full(sh,.80,np.float32),None,.7);cv2.imwrite('siap_depan.png',I);return I
def buat_belakang():
    komp.S=1;Z=5;s=cv2.imread('../pd/fr_B.png');s=cv2.bilateralFilter(s,5,10,3);I=cv2.resize(s,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC).astype(np.float32);b=cv2.GaussianBlur(I,(0,0),4);I=np.clip(I*1.8-b*.8,0,255)
    cv2.imwrite('bk0.png',(255*(I/255)**.6)[600:1600,1450:3400]);return I
if __name__=='__main__':
    for z in sys.argv[1:]: dict(kanan=lambda:buat_sisi(False),kiri=lambda:buat_sisi(True),depan=buat_depan,belakang=buat_belakang)[z]()
