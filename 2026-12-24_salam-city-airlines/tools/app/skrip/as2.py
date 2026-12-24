import cv2,numpy as np,json
from PIL import Image
W='/tmp/claude-0/s/000635512905/scratchpad/'; H_=W+'hf/'
def sv(im,n,q=92): Image.fromarray(im[...,::-1] if im.shape[2]==3 else im[...,[2,1,0,3]]).save(H_+'as/s/'+n,quality=q)
# hero cut-outs, decontaminated with the clean plate
for n,p in (('ha','hero_a350'),('hp','hero_palestine')):
    a=cv2.imread(W+'gen/'+p+'.png').astype(np.float32); b=cv2.imread(H_+'dl/plate_'+n+'.png').astype(np.float32); m=cv2.imread(H_+'dl/m_'+n+'.png',0).astype(np.float32)/255; m=np.clip((m-.2)/.6,0,1); m=m*m*(3-2*m)
    c,l,st,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8)); j=1+np.argmax(st[1:,4]); m*=cv2.dilate((l==j).astype(np.uint8),np.ones((9,9))); x,y,w,h,_=st[j]
    F=np.where(m[...,None]>.985,a,(a-(1-m[...,None])*b)/np.maximum(m[...,None],.12)).clip(0,255); x0,y0,x1,y1=max(x-6,0),max(y-6,0),min(x+w+6,2048),min(y+h+6,1152); sv(np.dstack([F,m*255])[y0:y1,x0:x1].clip(0,255).astype(np.uint8),n+'.webp',94); print(n,x0,y0,x1-x0,y1-y0)
    B=b.astype(np.uint8); sv(B,'plate_'+n+'.webp',93)
    hz={'ha':395,'hp':300}[n]; deck=np.hstack([B[hz:, :900][:, ::-1],B[hz:]]); sv(deck,'deck_'+n+'.webp',92); print('deck',deck.shape)
# photographic cloud sprites keyed from the plate
b=cv2.imread(H_+'dl/plate_ha.png').astype(np.float32)
for i,(x,y,w,h) in enumerate(((0,830,760,322),(700,800,700,352),(1290,880,758,272))):
    t=b[y:y+h,x:x+w]; g=t.mean(2); t2=cv2.resize(t,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC); g=cv2.resize(g,(t2.shape[1],t2.shape[0])); k=np.clip((cv2.GaussianBlur(g,(0,0),3)-96)/85,0,1); H,Wd=g.shape; yy,xx=np.mgrid[0:H,0:Wd]; e=np.clip(np.minimum(np.minimum(xx,Wd-xx)/(.22*Wd),np.minimum(yy,H-yy)/(.24*H)),0,1); e=e*e*(3-2*e); sv(np.dstack([np.clip(t2*1.06+6,0,255),k*e*255]).astype(np.uint8),f'cl{i}.webp',88)
