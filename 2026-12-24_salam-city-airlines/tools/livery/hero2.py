from type3 import *
b=cv2.imread(W+'gen/hero_palestine.png').astype(np.float32); K=4
A=np.float32([(705,328.5),(706,356.5),(1098,331),(1098,358.5)]); B=np.float32([(727,418.5),(728.4,448),(1073,483),(1074,511)]); H=cv2.getPerspectiveTransform(A,B)
# old lettering off, row by row in the fuselage's own frame
x0,y0,w,h=690,318,430,50; T=np.float32([[1/K,0,x0],[0,1/K,y0],[0,0,1]]); M=H@T; p=cv2.warpPerspective(b,M,(w*K,h*K),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
g=lum(p); ref=cv2.GaussianBlur(np.percentile(g,85,axis=1).reshape(-1,1).astype(np.float32),(1,41),0); bad=(g<ref-26)&(p[...,1]>p[...,2]-4); bad=cv2.dilate(bad.astype(np.uint8),np.ones((21,21)))>0; ww=(~bad).astype(np.float32); out=np.zeros_like(p); done=np.zeros_like(ww)
for s in (6,24,90,300):
    d=cv2.GaussianBlur(ww,(0,0),sigmaX=s*K,sigmaY=.8*K); n=cv2.GaussianBlur(p*ww[...,None],(0,0),sigmaX=s*K,sigmaY=.8*K)/np.maximum(d,1e-5)[...,None]; k=np.clip((d-.05)/.25,0,1)*(1-done); out+=n*k[...,None]; done+=k
q=out/np.maximum(done,1e-3)[...,None]; m=cv2.GaussianBlur(bad.astype(np.float32),(0,0),4); e=np.minimum.reduce([np.minimum(np.arange(w*K),np.arange(w*K)[::-1])[None].repeat(h*K,0)/12.,np.minimum(np.arange(h*K),np.arange(h*K)[::-1])[:,None].repeat(w*K,1)/8.]); m*=np.clip(e,0,1)
HH2,WW2=b.shape[:2]; bq=cv2.warpPerspective(q,M,(WW2,HH2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); bm=cv2.warpPerspective(m.astype(np.float32),M,(WW2,HH2)); nz=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,b.shape[:2]).astype(np.float32),(0,0),.7)*1.2; a=b*(1-bm[...,None])+(bq+nz[...,None])*bm[...,None]
# the same art as the side view, in perspective, lit by the evening sky
r=cv2.imread(V2+'a_p.png',-1).astype(np.float32); r[...,:3]*=r[...,3:]/255; c=int(379.5*S); lo_=np.zeros_like(r); k_=int(5.5*S); lo_[c+k_:]=r[c:HH-k_]; hi=r.copy(); hi[c:]=0; r=hi+lo_; N=3; S1=np.float32([[1/S,0,(8-0)],[0,1/S,0],[0,0,1]]); S1[0,2]=12; R=np.diag([N,N,1]).astype(np.float64)@H@S1; big=cv2.warpPerspective(cv2.GaussianBlur(r,(0,0),.5),R,(WW2*N,HH2*N)); s_=cv2.resize(big,(WW2,HH2),interpolation=cv2.INTER_AREA)
win=b[...,:3].min(2); L=np.clip(lum(cv2.GaussianBlur(a,(0,0),5))/205,.7,1.06); al=s_[...,3:]/255; dark=cv2.GaussianBlur(((lum(b)<150)&(bm<.02)).astype(np.uint8)*1.,(0,0),.6)[...,None]; al=al*(1-np.clip(dark*1.2,0,1)); a=a*(1-al)+s_[...,:3]*(1-np.clip(dark*1.2,0,1))*L[...,None]*np.array([.98,.94,.94],np.float32)+al*np.array([10,6,5],np.float32)
v=np.clip(a+.5,0,255).astype(np.uint8); cv2.imwrite(V2+'hero_palestine.png',v); cv2.imwrite(V2+'_hp.png',cv2.resize(v[380:560,680:1120],None,fx=4.3,fy=4.3,interpolation=cv2.INTER_CUBIC)); cv2.imwrite(V2+'_hp2.png',cv2.resize(v,(1500,844),interpolation=cv2.INTER_AREA))
