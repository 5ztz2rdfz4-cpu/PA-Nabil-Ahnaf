# river livery: own 3D render, relit with the photographic light of the hajj shot (same camera), over the sky of another shot. All local.
import cv2,numpy as np
W='/tmp/claude-0/s/000635512905/scratchpad/br/'; f=lambda p:cv2.imread(W+p,-1).astype(np.float32)/255
rv=f('ref/rv.png'); al=rv[...,3:]; c=rv[...,:3]/np.maximum(al,1e-3); hj=f('el/hajj.png')[...,:3]; hr=f('ref/s_hajj.png')[...,:3]; hm=f('ref/m_hajj.png')[...,3:]
lin=lambda x:np.clip(x,0,1)**2.2
S=9; b=lambda x:cv2.GaussianBlur(x,(0,0),S); m=(hm>.9).astype(np.float32); den=b(m[...,0])[...,None]+1e-4
A=b(lin(hj)*m)/den; Bb=b(lin(hr)*m)/den; k=(A+.012)/(Bb+.012); k=np.clip(k,.35,3.2)
# neutralise the green paint: use mostly the luminance ratio, keep half of the warm tint
Y=(k@np.array([.11,.59,.30],np.float32))[...,None]; tint=np.clip(k/Y,.75,1.3); k=Y*tint**.6
k=cv2.warpAffine(k,np.float32([[1,0,70],[0,1,0]]),(1152,2048),borderMode=cv2.BORDER_REPLICATE); o=np.clip(lin(c)*k,0,None); o=o/(1+np.maximum(o-.8,0)*.6); o=np.clip(o,0,1)**(1/2.2)
# photographic finish: micro contrast, grain
d=o-cv2.GaussianBlur(o,(0,0),2.2); o=np.clip(o+d*.35,0,1); rng=np.random.default_rng(3); o=o+cv2.GaussianBlur(rng.normal(0,1,o.shape[:2]).astype(np.float32),(0,0),.7)[...,None]*.012
a=cv2.GaussianBlur(al[...,0],(0,0),.7)[...,None]
bg=f('el/p_auto.png')[...,:3]
# light wrap from the bright sky
wr=cv2.GaussianBlur(bg,(0,0),16)*(1-cv2.GaussianBlur(al[...,0],(0,0),7)[...,None]); o=1-(1-np.clip(o,0,1))*(1-wr*.55)
cv2.imwrite(W+'el/river.png',(np.clip(bg*(1-a)+o*a,0,1)*255).astype(np.uint8)); cv2.imwrite(W+'el/p_river.png',cv2.imread(W+'el/p_auto.png')); cv2.imwrite(W+'ref/b_river.png',np.uint8(a[...,0]*255)); cv2.imwrite(W+'ref/m_rv.png',cv2.merge([np.uint8(al[...,0]*255)]*4))
