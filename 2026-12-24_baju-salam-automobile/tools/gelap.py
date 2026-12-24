# Kemeja putih -> tema gelap: badan arang, bahu/kolar hitam pekat, paip emas dan butang kekal.
import cv2, numpy as np
def go(n):
    g=cv2.imread(f'raw/{n}.png',-1).astype(np.float32)/255;c,a=g[:,:,:3],g[:,:,3:]
    Y=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY);hs=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);sat=hs[:,:,1]
    gold=np.clip((sat-.32)/.16,0,1)*np.clip((Y-.25)/.1,0,1)*((hs[:,:,0]>15)&(hs[:,:,0]<60))
    gold=np.maximum(gold,cv2.GaussianBlur(gold,(0,0),.8))
    w=np.clip((Y-.30)/.32,0,1);w=w*w*(3-2*w)
    ref=np.percentile(Y[(a[:,:,0]>.9)&(Y>.6)],80);s=np.clip(Y/ref,0,1.08)
    lo=cv2.GaussianBlur(s,(0,0),6);hi=s-lo
    v=.178*np.clip(lo,0,1.1)**2.6+hi*.42*.6                      # lipatan kekal, lembut
    v=v+.030*np.clip((lo-.93)/.1,0,1)                             # kilau nipis pada permukaan kain
    rng=np.random.default_rng(2);t=rng.normal(0,1,Y.shape).astype(np.float32);t=cv2.GaussianBlur(t,(0,0),.9);yy,xx=np.mgrid[0:Y.shape[0],0:Y.shape[1]]
    v=v*(1+.05*np.sin((xx+yy)*2*np.pi/4.2)+.09*t)                 # tenunan twill
    body=np.clip(v,0.02,1)[:,:,None]*np.array([1.07,1.0,.975],np.float32)
    dark=Y[:,:,None]*np.array([1.05,1.0,.98],np.float32)*.60                                                    # bahu dan kolar lebih pekat
    # butang: gelap di tengah plaket, cerahkan sikit supaya nampak
    H,W=Y.shape;btn=np.zeros_like(Y)
    if n=='kemeja_f':
        m=((Y<.5)&(np.abs(xx-832)<34)&(yy>450)).astype(np.uint8);k,l,st,ct=cv2.connectedComponentsWithStats(m)
        for i in range(1,k):
            if st[i,4]>250 and st[i,2]<60: cv2.circle(btn,(int(ct[i][0]),int(ct[i][1])),21,1.0,-1,cv2.LINE_AA);print('butang',ct[i].round())
    o=dark*(1-w[:,:,None])+body*w[:,:,None]
    G=gold[:,:,None];o=o*(1-G)+(c*.96)*G
    B=cv2.GaussianBlur(btn,(0,0),1)[:,:,None];o=o*(1-B)+np.clip(np.minimum(c,.42)*.95+.02,0,1)*B
    e=cv2.erode(a[:,:,0],np.ones((5,5)))[:,:,None]                # buang pinggir putih
    cv2.imwrite(f'raw/{n}_gelap.png',(np.dstack([o.clip(0,1),e])*255).round().astype(np.uint8))
for n in('kemeja_f','kemeja_b'):go(n)
