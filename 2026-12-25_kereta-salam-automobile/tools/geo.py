# geometri: sisi kereta (mm) <-> foto. X dari hab roda depan ke belakang, Y ke bawah dari hab
import numpy as np,cv2
from scipy.interpolate import RBFInterpolator
A0=np.array([109.,317]);A1=np.array([512.,317]);e=(A1-A0)/np.linalg.norm(A1-A0);n=np.array([-e[1],e[0]]);K=2750/np.linalg.norm(A1-A0)
def s2mm(p): p=np.asarray(p,float)-A0;return np.stack([p@e,p@n],-1)*K
R=[((175,213),(178.6,412)),((179,320),(195,617)),((338.5,209),(367.6,374)),((334,232),(346,432)),((331.5,284),(343,550)),((331.5,322),(359,659.5)),
((308,223.5),(310.5,416.7)),((463.5,221.5),(532,409.5)),((493.5,209),(598.6,362)),((451,322),(505.7,688)),
((528,245),(621.4,479)),((554,245),(677,467)),((540,233),(655.7,441.4)),((542,258),(648.6,519)),
((210,211),(213,386.7)),((486,209),(601,360)),((509.6,278),(598.6,552)),
((584.6,219),(779.5,396)),((164.6,322),(186.7,638)),((554,284),(694,593))]
F=[((175,213),(426.5,427.5)),((173,245),(427.5,490)),((173,284),(424,610)),((179,320),(425,737.5)),((338.5,209),(267.5,356)),((334,232),(252,410)),((331.5,284),(249.5,548)),((331.5,322),(261,635)),
((308,223.5),(280,399)),((463.5,221.5),(167.5,377)),((493.5,209),(163,337)),((451,322),(177.5,594)),((111.5,265),(500,592)),((164.6,322),(450,755))]
def fit(C,sm):
    s=s2mm([c[0] for c in C]);d=np.array([c[1] for c in C],float)
    H,_=cv2.findHomography(d,s,0);r=s-cv2.perspectiveTransform(d[None],H)[0]
    H2,_=cv2.findHomography(s,d,0);r2=d-cv2.perspectiveTransform(s[None],H2)[0]
    def kuad(q,r):
        m,c=q.mean(0),q.std(0);B=lambda p:(lambda u,v:np.stack([u*0+1,u,v,u*u,u*v,v*v,u**3],1))(*((p-m)/c).clip(-2.6,2.6).T);A=B(q);w=np.linalg.solve(A.T@A+sm*np.eye(7),A.T@r);return lambda p:B(p*KS)@w
    KS=100;f=kuad(d,r);f0=f;f=lambda p:f0(p);KS2=700
    KS=1;g0=kuad(s,r2);f=(lambda ff:lambda p:ff(p*100))(kuad(d,r));g=lambda p:g0(p*700)
    inv=lambda p:cv2.perspectiveTransform(np.asarray(p,float).reshape(1,-1,2),H)[0]+f(np.asarray(p,float).reshape(-1,2)/100)
    fwd=lambda p:cv2.perspectiveTransform(np.asarray(p,float).reshape(1,-1,2),H2)[0]+g(np.asarray(p,float).reshape(-1,2)/700)
    z=np.abs(fwd(s)-d);print('baki',np.abs(r2).max(0).round(1),'selepas',z.max(0).round(1));[print(c,(fwd(s)-d)[i].round(1)) for i,c in enumerate(C) if z[i].max()>4];return inv,fwd
def pnp(side,C,ext):
    """kamera daripada titik sisi (y=±lebar) + titik tengah. dunia: X belakang, Y kanan kereta, Z atas"""
    P=[];p=[]
    for a,b in C:
        x,y=s2mm(a);z=-y+300;w=865-max(0,z-880)*.28;P.append((x,side*w,z));p.append(b)
    for a,b in ext: P+= [a]*3;p+=[b]*3
    P=np.array(P,float);p=np.array(p,float);best=None
    W,H=(1440,1054) if side>0 else (1440,882)
    for f in range(900,2600,40):
        k=np.array([[f,0,W/2],[0,f,H/2],[0,0,1.]]);ok,rv,tv=cv2.solvePnP(P,p,k,None,flags=cv2.SOLVEPNP_SQPNP)
        if not ok: continue
        ok,rv,tv=cv2.solvePnP(P,p,k,None,rv,tv,True);q=cv2.projectPoints(P,rv,tv,k,None)[0][:,0];er=np.sqrt(((q-p)**2).sum(1).mean())
        if best is None or er<best[0]: best=(er,f,rv,tv,k,q)
    er,f,rv,tv,k,q=best;print('kamera f',f,'rms px',round(er,2));pr=lambda X:cv2.projectPoints(np.asarray(X,float).reshape(-1,3),rv,tv,k,None)[0][:,0]
    return pr
# titik tengah/lawan
FE=[((-800,0,790),(1207,560)),((0,860,300),(537.5,785)),((2750,860,300),(139,575))]
RE=[((3490,0,960),(1160,392)),((3440,790,960),(1322,385)),((0,-860,300),(138,603)),((2750,-860,300),(618,707))]
