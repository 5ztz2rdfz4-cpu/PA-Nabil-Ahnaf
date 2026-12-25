from geo import *
from seni import *
import sys
S=2                                             # keluaran 2x foto asal
lin=lambda v:(v/255.)**2.2
def up(n): i=cv2.imread(f'../{n}.jpg');i=cv2.resize(i,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(i,(0,0),1.6);return cv2.addWeighted(i,1.35,b,-.35,0)
def lap(shape,roi,inv,art,ox,oy,k,ss=4):
    """warp seni (BGRA, k px/mm, asal ox,oy) ke foto; roi dalam px foto asal; contoh berlebihan ss x"""
    H,W=shape;x0,y0,x1,y1=[int(v*S) for v in roi];w,h=x1-x0,y1-y0;st=8
    gx,gy=np.meshgrid(np.arange(-st,w+2*st,st),np.arange(-st,h+2*st,st));p=np.stack([(gx.ravel()+x0+.5)/S,(gy.ravel()+y0+.5)/S],1);m=inv(p).reshape(*gx.shape,2)
    ux,uy=np.meshgrid((np.arange(w*ss)+.5)/ss-.5,(np.arange(h*ss)+.5)/ss-.5);mp=cv2.remap(m.astype(np.float32),((ux+st)/st).astype(np.float32),((uy+st)/st).astype(np.float32),1)
    a=art.astype(np.float32)/255;a[:,:,:3]*=a[:,:,3:]
    o=cv2.remap(a,(mp[:,:,0]-ox)*k-.5,(mp[:,:,1]-oy)*k-.5,cv2.INTER_LINEAR,borderValue=0);o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
    O=np.zeros((H,W,4),np.float32);O[y0:y1,x0:x1]=o;return O
def pmask(shape,polys,blur=.9):
    m=np.zeros(shape,np.float32)
    for p in polys: cv2.fillPoly(m,[np.round(np.array(p,float)*S*16).astype(np.int32)],1.,cv2.LINE_AA,4)
    return cv2.GaussianBlur(m,(0,0),blur)
def garis(shape,lines,w=1.0):
    m=np.zeros(shape,np.float32)
    for p in lines:
        p=np.array(p,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];u=np.linspace(0,t[-1],80);q=np.stack([PchipInterpolator(t,p[:,j])(u) for j in(0,1)],1)
        cv2.polylines(m,[np.round(q*S*16).astype(np.int32)],False,1.,max(1,int(round(w*S))),cv2.LINE_AA,4)
    return cv2.GaussianBlur(m,(0,0),.7)
def gam(img,O,E,mask=None,kr=.9,seam=None):
    """sticker di bawah clearcoat: albedo x cahaya + pantulan cat asal. O premultiplied"""
    P=lin(img.astype(np.float32));a=O[:,:,3:];alb=np.where(a>1e-3,O[:,:,:3]/np.maximum(a,1e-3),0);alb=lin(alb*255)
    if mask is not None: a=a*mask[:,:,None]
    v=alb*E[:,:,None]*np.array([1.03,1.,.985])
    if seam is not None: v=v*(1-.86*seam[:,:,None])
    # pantulan: bahagian terang foto kekal, diturunkan sedikit
    out=P*(1-a)+(v+P*kr*(1-.55*alb))*a
    return (np.clip(out,0,1)**(1/2.2)*255).round().astype(np.uint8)
def cahaya(shape,lo,hi,y0,y1,img,amt=.25):
    """cahaya sekeliling: lembut dari atas (langit) ke bawah, tambah variasi kawasan daripada foto"""
    H,W=shape;y=np.arange(H)[:,None]/S;e=np.interp(y,[y0,y1],[hi,lo])*np.ones((1,W));b=cv2.GaussianBlur(cv2.cvtColor(img,6).astype(np.float32)/255,(0,0),30*S/2);return (e*(1-amt+amt*np.clip(b/.28,.5,1.7))).astype(np.float32)
def aff(a,b): M=cv2.getAffineTransform(np.float32(b),np.float32(a));return lambda p:np.asarray(p)@M[:,:2].T+M[:,2]
c3=lambda s,ox,oy,k:[(ox+float(q.split(',')[0])/k,oy+float(q.split(',')[1])/k) for q in s.split()]
KS=1.4
def buat_f():
    I=up('f');sh=I.shape[:2];inv,_=fit(F,.02);art=rend(sisi(False,('corak','logo','kontak','qr')),-3500,-1400,3400,1500,KS,'a_kanan')
    iv=lambda p:inv(p)*[-1,1];O=lap(sh,(88,300,470,790),iv,art,-3500,-1400,KS)
    C=lambda s:c3(s,80,160,2)
    badan=[C('8,440 14,470 40,410 175,370 380,395 600,470 692,540 700,640 686,790 688,900 692,1156 195,866 178,800 168,760 160,700 145,640 128,612 108,612 82,640 66,690 56,760 52,840 30,840 10,560')]
    tutup=[C('392,440 420,450 422,535 396,540 380,480'),C('138,384 184,384 192,430 186,470 158,470 140,430')]
    M=pmask(sh,badan)*(1-pmask(sh,tutup));se=garis(sh,[C('375,400 345,470 342,560 334,690 338,800 345,880 366,968'),C('695,535 697,620 685,780 688,900 692,1156')],.8)
    E=cahaya(sh,.66,.92,360,740,I);I=gam(I,O,E,M,.8,se)
    # bonet
    pr=pnp(1,F,FE);w=620;h=lgh(w,False);T=(330,);gx,gy=np.meshgrid(np.linspace(-330,330,9),np.linspace(-60,660,9))   # x kanan pembaca, y ke bawah (ke depan)
    X=np.stack([80-gy*.976,-gx,1062-gy*.20-(gx/700)**2*26],-1).reshape(-1,3);d=pr(X)
    H,_=cv2.findHomography(d,np.stack([gx.ravel(),gy.ravel()],1),0);hv=lambda p:cv2.perspectiveTransform(np.asarray(p,float).reshape(1,-1,2),H)[0]
    bn=cv2.GaussianBlur(pmask(sh,[[(690,385),(980,375),(1120,385),(1250,425),(1325,480),(1180,500),(1010,512),(960,495),(800,440)]]),(0,0),14)[:,:,None]
    P=lin(I.astype(np.float32));Lm=P.max(2,keepdims=True);t=np.where(Lm>.09,(.09+(Lm-.09)*.38)/np.maximum(Lm,1e-4),1);I=((P*(1-bn+bn*t))**(1/2.2)*255).round().astype(np.uint8)
    a=rend(lg(0,285,w,('mark','salam','auto')),-400,-100,800,860,3,'a_bonet');O=lap(sh,(600,360,1360,530),hv,a,-400,-100,3);I=gam(I,O,np.full(sh,1.0,np.float32),None,.28)
    cv2.imwrite('siap_f.png',I);return I
def buat_r():
    I=up('r');sh=I.shape[:2];inv,_=fit(R,.02);art=rend(sisi(True,('corak','logo','kontak','qr')),100,-1400,3400,1500,KS,'a_kiri');O=lap(sh,(175,370,860,720),inv,art,100,-1400,KS)
    C=lambda s:c3(s,70,150,2.1);D=lambda s:c3(s,700,110,2.2)
    badan=[C('225,540 480,470 1110,440 1330,430 1490,400')+D('185,600 172,628 215,680 285,712 200,800 95,905 40,960 0,1010')+C('1330,1000 1325,1040 1300,960 1245,895 1185,858 1110,846 1045,870 995,915 968,975 958,1040 965,1090 975,1140 985,1150 262,1010 236,860 226,700')]
    tutup=[C('450,545 470,525 500,525 560,535 560,575 520,612 490,605 485,582 452,580'),C('900,535 930,500 975,495 1035,510 1040,555 985,595 950,590 935,572 905,565')]
    M=pmask(sh,badan)*(1-pmask(sh,tutup));t=np.linspace(0,2*np.pi,60);fc=[(648.8+27.5*np.cos(a)+5*np.sin(-a),480-39*np.sin(a)) for a in t]
    se=garis(sh,[C('625,475 585,520 578,600 568,740 575,850 590,950 607,1072'),C('1110,445 1085,515 1084,575 1045,680 1036,770 965,870 932,960 925,1060 915,1130'),fc,[(694,593),(760,511),(832,437)]],.8)
    E=cahaya(sh,.60,.86,390,690,I);I=gam(I,O,E,M,.8,se)
    # cermin belakang
    pr=pnp(-1,R,RE);gx,gy=np.meshgrid(np.linspace(-560,560,9),np.linspace(0,430,9));q=gy/430;X=np.stack([3380+q*110,gx,1450-q*405],-1).reshape(-1,3)
    H=cv2.getPerspectiveTransform(np.float32([(895,204),(1248,208),(1264,398),(911,405)]),np.float32([(-560,0),(560,0),(560,430),(-560,430)]));hv=lambda p:cv2.perspectiveTransform(np.asarray(p,float).reshape(1,-1,2),H)[0]
    w=1-pmask(sh,[[(1115,350),(1123,334),(1160,325),(1226,331),(1222,338),(1180,343),(1140,351)]])
    for z,kr,e in((belakang_cermin(),.45,.88),(qr(*QB),.06,.84)):
        a=rend(z,-700,-20,1400,480,2.4,'a_cermin');O=lap(sh,(850,195,1270,345),hv,a,-700,-20,2.4);I=gam(I,O,np.full(sh,e,np.float32),w,kr)
    # jalur bawah pintu belakang
    H=cv2.getPerspectiveTransform(np.float32([(985,563),(1235,534),(1238,581),(985,609)]),np.float32([(0,0),(790,0),(790,120),(0,120)]));hv2=lambda p:cv2.perspectiveTransform(np.asarray(p,float).reshape(1,-1,2),H)[0]
    a=rend(belakang_bawah(),-20,-20,830,160,3,'a_bawah');O=lap(sh,(960,520,1260,630),hv2,a,-20,-20,3);I=gam(I,O,np.full(sh,.80,np.float32),None,.6)
    cv2.imwrite('siap_r.png',I);return I
LC=(0,47,300);QB=(-529,54,158)
def belakang_cermin():
    x,y,w=LC;return lg(x,y,w,('mark','salam','auto'))+tag(x,y+lgh(w,False)+w*.062,w)
def belakang_bawah():
    return kontak(8,28,98,745)
if __name__=='__main__':
    for z in sys.argv[1:] or 'fr': cv2.imwrite(f'v_{z}.jpg',cv2.resize(dict(f=buat_f,r=buat_r)[z](),None,fx=.7,fy=.7,interpolation=3))
