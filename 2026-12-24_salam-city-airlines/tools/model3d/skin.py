# side paintings -> full wrap of the fuselage (u: nose->tail, v: 0 top, .25 port, .5 belly, .75 starboard)
import cv2,numpy as np,sys
from geom import *
W,H=8192,2880
s=(np.arange(W)+.5)/W; x=XN+(XT-XN)*s; T,B,HW_=sec(x); t=(np.arange(H)+.5)/H; c=np.cos(2*np.pi*t)[:,None].repeat(W,1); port=t<.5
Z=((T+B)/2)[None]+((T-B)/2)[None]*c; Y=HW_[None]*np.sin(2*np.pi*t)[:,None]; X=np.repeat(x[None],H,0)
def wrap(img,mirror=True):
    h,w=img.shape[:2]; f=np.arcsin(np.clip(c,-1,1)); f0=np.radians(56); a=np.abs(f); g=np.where(a>f0,2*f0-a,a); k=np.clip((s-.60)/.06,0,1)[None] if mirror else 0; f=np.sign(f)*(a+(g-a)*k)
    v=(1-np.sin(f))/2*h-.5; return cv2.remap(img,np.repeat((s*w-.5)[None],H,0).astype(np.float32),np.clip(v,1.5,h-2.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# A350 cockpit: black mask and panes, drawn in side projection (x,z), so that it wraps around the nose
def poly(P,ss=1): 
    from matplotlib.path import Path
    return Path(P)
def cockpit(img):
    q=slice(0,int(.10*W)); xx,yy,zz=X[:,q],np.abs(Y[:,q]),Z[:,q]; up=c[:,q]>-.2
    def reg(low,upr,rear):
        lo=np.interp(-xx,-np.array(low)[:,0],np.array(low)[:,1]); hi=np.interp(-xx,-np.array(upr)[:,0],np.array(upr)[:,1]); return np.minimum(zz-lo,hi-zz)
    low=[(34.6,5.93),(34.1,5.93),(33.6,5.80),(33.0,5.72),(32.4,5.72),(31.9,5.80),(31.5,5.98),(31.2,6.25),(31.05,6.52)]
    upr=[(34.6,7.07),(32.75,7.07),(32.3,7.03),(31.9,6.96),(31.5,6.83),(31.2,6.68),(31.05,6.52)]
    d=reg(low,upr,0); d=np.where((xx<31.06)|~up,-1,d); m=np.clip(d/.012+.5,0,1)
    inset=.05; p=np.clip((d-inset)/.010+.5,0,1)
    post=np.full_like(d,9.)
    post=np.minimum(post,yy-.028)                                             # centre post
    fr=33.42+.30*(zz-5.9); post=np.minimum(post,np.abs(xx-(33.36-.55*(zz-5.9)))-.03) # front / side pane
    post=np.minimum(post,np.abs(xx-(32.38-.22*(zz-5.9)))-.028)
    p=p*np.clip(post/.010+.5,0,1); p=np.where(xx<31.45+.0*zz,0,p)
    p=np.maximum(p,0); edge=np.clip((.05-d)/.010+.5,0,1); a=img[:,q].astype(np.float32); a=a*(1-m[...,None])+(np.float32([62,58,55])*(1-edge[...,None])+np.float32([15,12,11])*edge[...,None])*m[...,None]; a=a*(1-p[...,None])+np.float32([9,6,5])*p[...,None]; img[:,q]=a.clip(0,255).astype(np.uint8); return img
def clean_nose(b):
    h,w=b.shape[:2]; b=b.astype(np.float32); i0,i1=int(.070*w),int(.082*w); ref=np.median(b[:,i0:i1],1,keepdims=True); sx=np.arange(w)/w; vy=np.arange(h)/h
    k=np.clip((.074-sx)/.006,0,1)[None]*np.clip((.60-vy)/.06,0,1)[:,None]; return (b*(1-k[...,None])+ref*k[...,None]).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    for k in sys.argv[1:]:
        base=k=='base'; L=cv2.imread(f'liv/{k}_body.png' if base else f'liv/{k}_fix.png'); 
        if not base: L=clean_nose(L)
        A=wrap(L,not base); 
        if base: A[~port]=wrap(cv2.imread('liv/baseR_body.png'),False)[~port]
        A=cockpit(A); cv2.imwrite(f'skin/{k}.jpg',A,[1,95]); print(k,A.shape,flush=True)
