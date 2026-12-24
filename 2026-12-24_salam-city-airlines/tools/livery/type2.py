import sys
from hajj2 import nconv,smooth,pth,lum,winmask
from kit import *
def hconv(a,bad,y0,y1,x0,x1,sx=26,sy=.8):
    """paint under lettering: every row is rebuilt from its own clean pixels"""
    ys,xs=slice(int(y0*S),int(y1*S)),slice(int(x0*S),int(x1*S)); q=a[ys,xs]; w=(~bad[ys,xs]).astype(np.float32); out=np.zeros_like(q); done=np.zeros(w.shape,np.float32)
    for s in (sx/4,sx,sx*4,sx*14):
        d=cv2.GaussianBlur(w,(0,0),sigmaX=s*S,sigmaY=sy*S); n=cv2.GaussianBlur(q*w[...,None],(0,0),sigmaX=s*S,sigmaY=sy*S)/np.maximum(d,1e-5)[...,None]; k=np.clip((d-.05)/.25,0,1)*(1-done); out+=n*k[...,None]; done+=k
    e=done<.02; out[e]=n[e]; done[e]=1
    r=a.copy(); r[ys,xs]=out/np.maximum(done,1e-4)[...,None]; return r
def ribbon(p,w):
    p=np.array(p,float); d=np.gradient(p,axis=0); d/=np.maximum(np.hypot(*d.T),1e-6)[:,None]; n=np.stack([-d[:,1],d[:,0]],-1); w=np.broadcast_to(np.array(w,float),(len(p),))[:,None]/2; return pth(list(p+n*w)+list((p-n*w)[::-1]))+'Z'
def erase_pal(src):
    g=lum(src); chroma=src.max(2)-src.min(2); box=poly([(696,322.5),(1104,322.5),(1099,364.5),(696,364.5)],.4); red=(src[...,2]>src[...,1]+18); bad=((g<222)|(chroma>16))&(box>0); bad=cv2.dilate(bad.astype(np.uint8),np.ones((9,9)))>0; q=hconv(src,bad|red,318,368,680,1130,18,.7); return mix(src,q,cv2.GaussianBlur((bad&~red).astype(np.float32),(0,0),1)*box)
if __name__=='__main__':
    src=up(O+'palestine.png'); a=erase_pal(src); np.save(V2+'_pb.npy',a); T=[]
    G="<linearGradient id='g1' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#138a4b'/><stop offset='1' stop-color='#045a2e'/></linearGradient>"
    for i,f in enumerate(['riot','rev','strike','knewave']):
        sv=f"<defs>{G}</defs><text x='690' y='368' font-family='{f}' font-size='58' fill='#d3122a'>FREE</text><text x='826' y='368' font-family='{f}' font-size='58' fill='url(#g1)'>PALESTINE</text>"
        view(over(a,art(sv,'a_pt')),680,315,450,105,2.1,'_pt.png'); T.append(cv2.imread(V2+'_pt.png'))
    for i,(f,w) in enumerate((('ruqaa',700),('rakkas-ar',400),('lalezar-ar',400))):
        sv=f"<text x='900' y='366' text-anchor='middle' direction='rtl' font-family='{f}' font-size='46' font-weight='{w}' fill='#111'>فلسطين حرة</text>"; view(over(a,art(sv,'a_pt')),680,315,450,105,2.1,'_pt.png'); T.append(cv2.imread(V2+'_pt.png'))
    T.append(T[0]*0+255); cv2.imwrite(V2+'_pt.png',np.vstack([np.hstack(T[i:i+2]) for i in range(0,8,2)]))
