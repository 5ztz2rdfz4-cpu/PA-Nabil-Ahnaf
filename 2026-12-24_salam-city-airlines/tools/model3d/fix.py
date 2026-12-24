import cv2,numpy as np,sys,tex
from tex import C,S,prof
def raw(k):
    c=C[k]; a=cv2.imread(S+c['f']); m=cv2.imread(S+'hf/dl/m_'+c['m']+'.png',0); nx,tx,xs,top,bot=prof(c,m)
    q=cv2.imread(S+c['f4']) if 'f4' in c else cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); W,H=4096,512
    s=(np.arange(W)+.5)/W; X=nx+s*(tx-nx); t=np.interp(X,xs,top); b=np.interp(X,xs,bot); v=(np.arange(H)+.5)/H; MX=np.repeat(X[None],H,0); MY=t[None]+(b-t)[None]*v[:,None]
    R=cv2.remap(q,(MX*2+.5).astype(np.float32),(MY*2+.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    M=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(M,[np.array(c['wing'],np.int32)],255); M=cv2.dilate(M,np.ones((7,7))); return R,cv2.remap(M,MX.astype(np.float32),MY.astype(np.float32),cv2.INTER_LINEAR)
H,W=512,4096; ss=(np.arange(W)+.5)/W; vv=(np.arange(H)+.5)/H
def rowfill(k):
    R,M=raw(k); A=cv2.imread(f'liv/{k}_body.png').astype(np.float32); O=A.copy(); L=np.zeros((H,3),np.float32); Rr=L.copy(); i0=np.zeros(H); i1=np.zeros(H); lum=R.astype(np.float32)@np.float32([.2,.5,.3])
    for j in range(H):
        w=np.where(M[j]>20)[0]; w=w[(w>1200)&(w<2700)]
        if len(w)<5: i0[j]=i1[j]=np.nan; continue
        a,b=w.min(),w.max(); i0[j],i1[j]=a,b
        l=R[j,max(a-150,0):a-8]; r=R[j,b+8:b+(260 if k!='auto' else 60)]
        def pick(z):  # paint without the gold motif: the darker half
            if k=='auto': return np.median(z,0)
            g=z@np.float32([.2,.5,.3]); return np.median(z[g<=np.percentile(g,45)],0)
        L[j],Rr[j]=pick(l),pick(r)
    ok=~np.isnan(i0); 
    for c in range(3):
        for Q in (L,Rr): Q[:,c]=np.interp(np.arange(H),np.where(ok)[0],Q[ok,c])
    g=9 if k!='auto' else 1.2; L=cv2.GaussianBlur(L,(1,0) if 0 else (1,2*int(3*g)+1),g); Rr=cv2.GaussianBlur(Rr,(1,2*int(3*g)+1),g)
    F=O.copy()
    for j in np.where(ok)[0]:
        x=np.arange(W); t=np.clip((x-i0[j])/max(i1[j]-i0[j],1),0,1); t=t*t*(3-2*t); 
        if k=='auto': t=np.clip((x-i0[j])/6,0,1) if vv[j]>.60 else np.clip(t*3,0,1)
        if k=='city': t=np.clip((ss-(.505+.03*(vv[j]-.5)))/.05,0,1); t=t*t*(3-2*t)
        F[j]=L[j]*(1-t[:,None])+Rr[j]*t[:,None]
    m=cv2.dilate((M>4).astype(np.uint8),np.ones((13,13)))*(ss[None]<.70); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),3); al=np.maximum(al,m*1.)
    e={'merah':.575,'hitam':.575,'auto':.60,'city':.60}[k]; al=al*np.clip((e-ss[None])/.03,0,1)
    if k=='city': al=al*np.clip((vv[:,None]-.50)/.06,0,1)
    al=al[...,None]; return O*(1-al)+F*al
def delight(k,A):
    dark=k in('merah','hitam','auto'); q=((ss>.10)&(ss<.34))|((ss>.42)&(ss<.50)); P=A[:,q]; g=P@np.float32([.2,.5,.3]); ref=np.zeros((H,3),np.float32)
    for j in range(H):
        ref[j]=np.median(P[j][(g[j]<=np.percentile(g[j],40)) if dark else (g[j]>=np.percentile(g[j],55))],0)
    ref=cv2.GaussianBlur(ref,(1,31),5); tgt=np.median(ref[int(.25*H):int(.5*H)],0)
    if dark: D=ref-tgt[None]; return A-D[:,None]*(np.where(D[:,None]>0,.92,.5))
    tgt=np.float32([246,245,244]); G=tgt/np.clip(ref,60,255); return A*np.clip(G[:,None],.9,1.6)
def flower(A):  # songket motif also under the crown line where the wing tip was
    return A
for k in sys.argv[1:] or [x for x in C if x!='base']:
    A=rowfill(k) if k in('merah','hitam','auto','city') else cv2.imread(f'liv/{k}_body.png').astype(np.float32)
    if k=='palestine':
        R,_=raw(k); 
        xx=np.arange(2050,2250); lim=232-.408*(xx-2050)-7; al=np.clip((lim[None]-np.arange(330)[:,None])/3,0,1)[...,None]*np.clip((2246-xx)/12,0,1)[None,:,None]; A[:330,2050:2250]=A[:330,2050:2250]*(1-al)+R[:330,2050:2250]*al
    if k=='river':
        x0,x1=int(.105*W),int(.545*W); h=int(.31*H); src=A[:h,x0:x1].copy(); nh=int(h*.84); sm=cv2.resize(src,(x1-x0,nh),interpolation=cv2.INTER_AREA); 
        A[h-nh:h,x0:x1]=sm; A[:h-nh,x0:x1]=np.median(src[:, -60:].reshape(-1,3),0)
    A=delight(k,A).clip(0,255); cv2.imwrite(f'liv/{k}_fix.png',A.astype(np.uint8)); print(k,flush=True)
r=[cv2.resize(cv2.imread(f'liv/{k}_fix.png'),(1960,245),interpolation=cv2.INTER_AREA) for k in ('city','river','visit','palestine','auto','merah','hitam')]; cv2.imwrite('_l.jpg',np.vstack(r))
