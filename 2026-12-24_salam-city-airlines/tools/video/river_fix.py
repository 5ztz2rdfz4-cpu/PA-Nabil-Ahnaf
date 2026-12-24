import cv2,numpy as np
G='/tmp/claude-0/s/000635512905/scratchpad/gen/'
import os,shutil
src=G+'ok/river_raw.png'
if not os.path.exists(src): shutil.copy(G+'ok/river.png',src)
a=cv2.imread(src).astype(np.float32); o=a.copy()
xs=[1236,1244.3,1257,1275,1290.5,1300.8,1306]; ys=[359.4,357.9,355.6,352.0,348.9,346.9,345.6]
from scipy.ndimage import gaussian_filter1d
X=np.arange(1200,1340); E=np.interp(X+.5,xs,ys); DN=gaussian_filter1d(np.array([a[int(e)+5,x] for x,e in zip(X,E)]),5,axis=0)
for x in range(1238,1305):
    e=np.interp(x+.5,xs,ys); k=min(1,(x-1237)/5,(1305-x)/2); up=a[int(e)-9,x]*.5+a[int(e)-10,x]*.5; dn=DN[x-1200]
    top=int(e)-8 if x<1299 else int(e)-6
    for y in range(top,int(e)+5):
        c=np.clip(y+1-e,0,1); d=max(0,1-abs(y+.5-e-.9)/1.3)*.16; dk=dn*(1-d)+np.array((70,76,80))*d; w=min(1,(y-top+1)/3) if c==0 else min(1,(int(e)+5-y)/2.); v=up*(1-c)+dk*c; o[y,x]=a[y,x]*(1-w*k)+v*w*k
def patch(x0,x1,y0,y1,k0=1):
    for y in range(y0,y1): L=o[y,x0-1-k0:x0-k0].mean(0); o[y,x0:x1]=L
patch(1255,1265,383,401,1); patch(1185,1192,337,346); patch(1220,1229,336,349)
cv2.imwrite(G+'ok/river.png',np.clip(o+.5,0,255).astype(np.uint8))
f=lambda i:cv2.resize(i[320:400,1180:1360].clip(0,255).astype(np.uint8),(1400,622),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(G+'_rv.png',np.vstack([f(o),cv2.resize(o[230:480,880:1480].clip(0,255).astype(np.uint8),(1400,583),interpolation=cv2.INTER_CUBIC)]))
