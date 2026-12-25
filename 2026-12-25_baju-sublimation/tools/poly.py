import numpy as np,cv2
from scipy.ndimage import gaussian_filter1d as gf, map_coordinates as mc
P182=np.array([(500,143),(515,115),(540,80),(560,55),(580,46),(640,41),(712,39),(780,41),(835,47),(865,62),(885,95),(905,125),(922,145),
(975,165),(1050,205),(1130,250),(1190,287),(1230,318),(1246,342),(1262,380),(1285,450),(1310,545),(1335,650),(1360,735),(1386,807),
(1330,825),(1250,843),(1180,857),(1150,860),(1120,848),(1103,828),
(1098,870),(1090,960),(1088,1030),(1095,1110),(1103,1200),(1108,1290),(1118,1370),(1135,1430),(1143,1470),(1143,1520),(1150,1590),(1158,1650),(1164,1688),(1155,1697),
(900,1699),(600,1698),(275,1695),(252,1680),(250,1665),(262,1630),(268,1580),(287,1510),(292,1460),(300,1400),(312,1310),(318,1220),(326,1120),(333,1000),(328,900),(322,850),
(300,868),(250,861),(180,845),(100,822),(42,806),(45,770),(62,700),(85,610),(105,530),(130,460),(150,390),(165,345),(178,330),(215,290),(280,245),(350,215),(420,185)],np.float32)
CORNER={0,12,24,30,44,48,60,65}
S0=2.4;O0=np.array([345,290],np.float32)
def dense(q,step=4):
    out=[];cr=[]
    for k in range(len(q)):
        a,b=q[k],q[(k+1)%len(q)];n=max(1,int(np.hypot(*(b-a))/step));cr.append(len(out)) if k in CORNER else None
        out+= [a+(b-a)*t/n for t in range(n)]
    return np.array(out,np.float32),cr
def snap(img,q,rad=14,it=1):
    """gerakkan garis ke tepi paling kuat dalam jarak rad (px 4x), licinkan antara bucu"""
    lab=cv2.cvtColor(cv2.GaussianBlur(img,(0,0),2.5),cv2.COLOR_BGR2LAB).astype(np.float32);lab[:,:,0]=np.sqrt(lab[:,:,0]*255)
    d,cr=dense(q);N=len(d)
    t=np.roll(d,-3,0)-np.roll(d,3,0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-6;nrm=np.stack([t[:,1],-t[:,0]],1)
    r=np.arange(-rad,rad+1);C=[]
    for ch in range(3):
        v=np.stack([mc(lab[:,:,ch],[(d[:,1]+nrm[:,1]*x),(d[:,0]+nrm[:,0]*x)],order=1,mode='nearest') for x in np.arange(-rad-3,rad+4)],1);C.append(np.abs(v[:,6:]-v[:,:-6]))
    G=np.sqrt(sum(c**2 for c in C));G=np.minimum(G,60)-np.abs(r)[None]*.5
    # laluan optimum (DP) dengan kelicinan
    lam=6.;D=G[0].copy();B=np.zeros((N,len(r)),int)
    for k in range(1,N):
        c=np.stack([np.roll(D,s)-lam*abs(s) for s in(-1,0,1)]);c[0,-1]=c[2,0]=-1e9;a=c.argmax(0);B[k]=a;D=c.max(0)+G[k]
    j=D.argmax();o=np.zeros(N)
    for k in range(N-1,-1,-1): o[k]=r[j];j=j-(B[k][j]-1) if k else j;j=min(max(j,0),len(r)-1)
    s=o.copy();cr=sorted(cr)+[sorted(cr)[0]+N]
    s2=np.concatenate([s,s]);
    for a,b in zip(cr[:-1],cr[1:]): s2[a:b]=gf(s2[a:b],5,mode='nearest')
    s=np.where(np.arange(N)<cr[0],s2[N:],s2[:N])
    return d+nrm*s[:,None]
def mask(q,shape):
    m=np.zeros(shape,np.uint8);cv2.fillPoly(m,[(q*16).round().astype(np.int32)],255,cv2.LINE_AA,4);return m
