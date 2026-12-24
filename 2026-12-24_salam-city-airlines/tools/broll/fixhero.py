# hero clip: the generator garbled the small tail emblem and invented a line of text on the rear fuselage. Track both and repaint them.
import cv2,numpy as np
F=lambda i:cv2.imread(f'fr/hero_o/{i:03d}.jpg'); f32=np.float32; L0,L1=1,98
def track(ref,poly,feat,a,b,full=True):
    """affine ref->frame, by chaining LK between neighbours"""
    T={ref:np.eye(3)}
    for rng,st in ((range(ref,b),1),(range(ref,a,-1),-1)):
        for i in rng:
            g0,g1=[cv2.cvtColor(F(k),cv2.COLOR_BGR2GRAY) for k in (i,i+st)]; P=cv2.perspectiveTransform(f32(feat)[None],f32(T[i]))[0]; m=np.zeros(g0.shape,np.uint8); cv2.fillPoly(m,[P.astype(np.int32)],255)
            p=cv2.goodFeaturesToTrack(g0,80,.01,3,mask=m); q,s,_=cv2.calcOpticalFlowPyrLK(g0,g1,p,None,winSize=(17,17),maxLevel=2); r,sb,_=cv2.calcOpticalFlowPyrLK(g1,g0,q,None,winSize=(17,17),maxLevel=2)
            ok=(s[:,0]>0)&(np.abs(r-p).max(2)[:,0]<.4); M=None
            if ok.sum()>=6: M=(cv2.estimateAffine2D if full and ok.sum()>=12 else cv2.estimateAffinePartial2D)(p[ok],q[ok],ransacReprojThreshold=.8)[0]
            M=np.eye(3)[:2] if M is None else M; T[i+st]=np.vstack([M,[0,0,1]])@T[i]
    # smooth the path
    ks=sorted(T); A=np.array([T[k] for k in ks]); S=A.copy()
    for j in range(len(ks)): w=slice(max(j-2,0),j+3); S[j]=A[w].mean(0) if 2<=j<len(ks)-2 else A[j]
    return dict(zip(ks,S))
loc=lambda ox,oy,pts:f32([(ox+x/2,oy+y/2) for x,y in pts])
EDGE=loc(840,1040,[(60,244),(200,196),(300,172),(440,122),(478,151),(184,405),(120,330)]); OLD=loc(840,1040,[(236,194),(268,186),(304,188),(342,214),(356,236),(356,254),(286,314),(250,344),(232,336),(236,300),(262,262)]); FIN=loc(840,1040,[(60,240),(440,100),(490,150),(180,410),(120,330)])
C=np.array([840+292/2,1040+240/2]); Rv=np.array([.60,.80])*48; Uv=np.array([.83,-.56])*36
TT=track(58,None,FIN,L0,L1)
TXT=f32([(640+(x-1040)/1.182,1000+y/1.181) for x,y in ((1155,112),(1175,100),(1290,205),(1262,232),(1150,135))]); BODY=f32([(640+(x-1040)/1.182,1000+y/1.181) for x,y in ((1060,20),(1130,20),(1300,190),(1240,260),(1060,110))])
TB=track(58,None,BODY,26,L1)
e=cv2.imread('../out/logo/salam-airlines_on-dark_mark.png',-1).astype(f32); ys,xs=np.where(e[...,3]>20); e=e[ys.min():ys.max()+1,xs.min():xs.max()+1]; s=6; eh,ew=e.shape[:2]; k=300/ew; e[...,:3]*=e[...,3:]/255; e=cv2.resize(e,(300,int(eh*k)),interpolation=cv2.INTER_AREA); eh,ew=e.shape[:2]
WL=[(1,780,1102.5,.469),(10,800,1117.5,.523),(18,800,1127.5,.565),(26,820,1152.5,.525),(34,820,1165,.55),(42,840,1185,.55),(50,840,1235,.6)]
def wing(i,X): x0,y0,sl=[np.interp(i,[w[0] for w in WL],[w[j] for w in WL]) for j in (1,2,3)]; return y0+(X-x0)*sl
Y,X=np.mgrid[0:1920,0:1080].astype(f32)
def fit(img,sel,x0,y0,x1,y1):
    yy,xx=np.where(sel); A=np.stack([xx,yy,np.ones(len(xx))],1).astype(np.float64); v=img[yy,xx].astype(np.float64); c=np.linalg.lstsq(A,v,rcond=None)[0]; r=np.abs(A@c-v).max(1); g=r<np.percentile(r,75)+1; return np.linalg.lstsq(A[g],v[g],rcond=None)[0]
for i in range(L0,L1+1):
    a=F(i).astype(f32); o=a.copy(); T=TT[i]; tp=lambda P,T=T:cv2.perspectiveTransform(f32(P)[None],f32(T))[0]
    b,g,r=a[...,0],a[...,1],a[...,2]; lum=a@np.array([.11,.59,.30],f32); navy=(b>r+4)&(lum<85); up=(Y<wing(i,X)-3) if i<=52 else np.ones_like(navy)
    # rear text
    if i in TB:
        P=tp(TXT,TB[i]); m=np.zeros(lum.shape,np.uint8); cv2.fillPoly(m,[P.astype(np.int32)],1); m=(m>0)&(up if i<=52 else True); 
        if m.sum()>60:
            big=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0; paint=big&(lum>np.percentile(lum[big],55)); c=fit(a,paint,0,0,0,0); mod=X[...,None]*c[0]+Y[...,None]*c[1]+c[2]; bad=m&((mod@np.array([.11,.59,.30])-lum)>9); bad=cv2.dilate(bad.astype(np.uint8),np.ones((3,3)))*m; w=cv2.GaussianBlur(bad.astype(f32),(0,0),.8)[...,None]; w=np.maximum(w,bad[...,None]); o=o*(1-w)+mod.astype(f32)*w
    # tail: old emblem out, true emblem in
    P=tp(OLD); m=np.zeros(lum.shape,np.uint8); cv2.fillPoly(m,[np.round(P).astype(np.int32)],1); K_=9 if i<16 else 3; E_=np.zeros(lum.shape,np.uint8); cv2.fillPoly(E_,[np.round(tp(EDGE)).astype(np.int32)],1); up2=(Y<wing(i,X)-.5) if i<=52 else up; m=cv2.dilate(m,np.ones((K_,K_)))*up2*E_; F_=np.zeros(lum.shape,np.uint8); cv2.fillPoly(F_,[np.round(tp(FIN)).astype(np.int32)],1); F_=(F_>0)&up
    near=cv2.dilate(m.astype(np.uint8),np.ones((31,31)))>0; sel=near&F_&navy&~cv2.dilate(((~navy)&F_).astype(np.uint8),np.ones((3,3))).astype(bool)
    if sel.sum()>40:
        c=fit(a,sel,0,0,0,0); mod=np.clip(X[...,None]*c[0]+Y[...,None]*c[1]+c[2],8,120).astype(f32); bad=((m>0)&((lum-mod@np.array([.11,.59,.30],f32)>11)|(r-b>24))).astype(np.uint8); bad=cv2.dilate(bad,np.ones((3,3)))*(m>0); w=cv2.GaussianBlur(bad.astype(f32),(0,0),.7)[...,None]; w=np.maximum(w,bad[...,None].astype(f32)); o=o*(1-w)+mod*w
        q=tp([C-Rv/2+Uv/2,C+Rv/2+Uv/2,C-Rv/2-Uv/2]); S=4; x0,y0=int(q[:,0].min())-20,int(q[:,1].min())-20; n=130; M=cv2.getAffineTransform(f32([(0,0),(ew,0),(0,eh)]),(f32(q)-[x0,y0]).astype(f32)*S); lay=cv2.warpAffine(e,M,(n*S,n*S),flags=cv2.INTER_AREA); lay=cv2.resize(lay,(n,n),interpolation=cv2.INTER_AREA); lay=cv2.GaussianBlur(lay,(0,0),.55)
        h=min(n,1080-x0); cut=cv2.GaussianBlur(up.astype(f32),(0,0),.8)[y0:y0+n,x0:x0+h,None]; lay=lay[:,:h]; al=lay[...,3:]/255*cut; R=o[y0:y0+n,x0:x0+h]; sh=np.array([.80,.88,.97],f32); o[y0:y0+n,x0:x0+h]=R*(1-al)+lay[...,:3]*cut*sh
    cv2.imwrite(f'fr/hero/{i:03d}.jpg',o.clip(0,255).astype(np.uint8),[1,96])
r=[]
for i in (1,6,12,18,24,30,38,46,54,66,78,90):
    c=(TT[i]@np.array([*C,1]))[:2]; x,y=int(min(c[0]-190,1080-300)),int(c[1]-150); a=cv2.imread(f'fr/hero/{i:03d}.jpg')[y:y+280,x:x+300]; r.append(cv2.resize(a,(480,448),interpolation=cv2.INTER_CUBIC))
cv2.imwrite('_c.jpg',np.vstack([np.hstack(r[k:k+4]) for k in (0,4,8)]))
