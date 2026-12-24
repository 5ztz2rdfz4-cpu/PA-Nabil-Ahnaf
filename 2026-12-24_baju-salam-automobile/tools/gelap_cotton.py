# Polo cotton krim -> hitam arang; jalur gelap pada kolar dan lengan -> emas.
import cv2, numpy as np
def go(n):
    g=cv2.imread(f'raw/{n}.png',-1).astype(np.float32)/255;c,a=g[:,:,:3],g[:,:,3:]
    Y=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY);H,W=Y.shape
    in_=cv2.erode((a[:,:,0]>.9).astype(np.uint8),np.ones((5,5)))
    # jalur: jauh lebih gelap daripada kain di sekeliling
    loc=cv2.morphologyEx(Y,cv2.MORPH_CLOSE,np.ones((41,41)))
    r=np.clip((.62-Y/np.maximum(loc,.05))/.22,0,1)*in_
    wm=(c[:,:,2]-c[:,:,0])/np.maximum(Y,.03)                     # bayang kain krim hangat, jalur arang neutral/biru
    wm=cv2.GaussianBlur(wm,(0,0),1.2);r=r*np.clip((.16-wm)/.10,0,1)*np.clip((.50-Y)/.10,0,1)
    m=(r>.4).astype(np.uint8);k,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((5,5))))
    keep=np.zeros_like(r)
    for i in range(1,k):
        x,y,w,h,s=st[i]
        if max(w,h)>90 and s>500 and not(w<45 and y>700): keep[l==i]=1;print(n,'jalur',st[i].tolist())
    r=r*cv2.GaussianBlur(cv2.dilate(keep,np.ones((3,3))),(0,0),1);r=np.clip(r*1.15,0,1)
    # sambung jalur sampai ke tepi kain
    core=cv2.erode((a[:,:,0]>.9).astype(np.uint8),np.ones((11,11)));_,lb=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    yy,xx=np.where(core>0);lut=np.zeros(lb.max()+1,np.float32);lut[lb[yy,xx]]=r[yy,xx];r=np.where(core>0,r,lut[lb]).astype(np.float32)
    r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((5,5)));r=cv2.GaussianBlur(r,(0,0),2.2);r=np.clip((r-.32)/.36,0,1);r=r*r*(3-2*r);r=cv2.GaussianBlur(r,(0,0),.6)
    fill=cv2.inpaint((Y*255).astype(np.uint8),(cv2.dilate(r,np.ones((7,7)))>.05).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(np.float32)/255
    ref=np.percentile(Y[(a[:,:,0]>.9)&(Y>.6)],80);s=np.clip(fill/ref,0,1.08)
    lo=cv2.GaussianBlur(s,(0,0),5);hi=s-lo
    v=.142*np.clip(lo,0,1.1)**3.0+hi*.42+.030*np.clip((lo-.93)/.1,0,1)
    rng=np.random.default_rng(3);t=cv2.GaussianBlur(rng.normal(0,1,Y.shape).astype(np.float32),(0,0),.8);v=v*(1+.10*t)
    o=np.clip(v,.018,1)[:,:,None]*np.array([1.06,1.0,.975],np.float32)
    gd=np.array([0x45,0xaa,0xe2],np.float32)/255;sh=np.clip(lo,.55,1.05)[:,:,None]*(1+.05*t[:,:,None])
    R=r[:,:,None];o=o*(1-R)+gd*.96*sh*R
    e=cv2.erode(a[:,:,0],np.ones((5,5)))[:,:,None]
    cv2.imwrite(f'raw/{n}_gelap.png',(np.dstack([o.clip(0,1),e])*255).round().astype(np.uint8))
for n in('cotton_f','cotton_b'):go(n)
