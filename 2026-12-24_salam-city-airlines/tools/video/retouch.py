import cv2,numpy as np
G='/tmp/claude-0/s/000635512905/scratchpad/gen/'; C=G+'city/'
def inp(im,mask,r=5): return cv2.inpaint(im,cv2.dilate(mask,np.ones((5,5),np.uint8)),r,cv2.INPAINT_TELEA)
# --- circuit: take the KL towers out of the skyline, keep ridge + mosque
im=cv2.imread(C+'litar.png'); f=im.astype(np.float32); H,W=im.shape[:2]
y0=150; out=f.copy()
ridge=np.zeros(W,int)
for x in range(1290,W):
    # base line of the towers (hazy ridge) – hand-read from the crop
    ridge[x]=int(np.interp(x,[1290,1330,1400,1460,1520,1600,1640,1800,1850,1919],[272,290,312,334,342,346,346,344,336,332]))
sky_top=cv2.GaussianBlur(f[y0-30:y0,:,:],(0,0),12).mean(0)
hz=np.array([150,186,214],np.float32)            # haze just over the hills (BGR)
hz=np.median(f[250:262,1235:1262].reshape(-1,3),0) if False else hz
for x in range(1290,W):
    n=ridge[x]-y0
    if n<=0: continue
    t=np.linspace(0,1,n)[:,None]**1.1
    out[y0:ridge[x],x]=sky_top[x]*(1-t)+hz*t
rng=np.random.default_rng(1); out[y0:360,1290:]+=rng.normal(0,1.6,(360-y0,W-1290,1))
# distant hill silhouettes in haze
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def hill(off,amp,seed):
    r=np.random.default_rng(seed); k=np.interp(np.arange(W),np.linspace(1200,W+40,14),r.normal(0,1,14)); k=cv2.GaussianBlur(k.reshape(1,-1).astype(np.float32),(0,0),22)[0]; return off-amp*k
for off,amp,c,a in ((300,16,(158,182,200),.55),(322,12,(140,160,172),.7)):
    h=hill(off,amp,off); m=np.clip(yy-h[None,:],0,3)/3*a; m*=(yy<ridge[None,:])*(xx>1290)
    out=out*(1-m[...,None])+np.array(c,np.float32)*m[...,None]
# mosque comes back on top
mos=np.zeros((H,W),np.uint8)
pts=[(1632,346),(1637,320),(1640,248),(1646,240),(1652,248),(1654,300),(1657,258),(1660,250),(1665,258),(1667,322),(1690,322),(1690,300),(1700,283),(1718,275),(1720,268),(1716,270),(1732,266),(1738,264),(1752,272),(1752,300),(1779,320),(1779,246),(1786,236),(1793,246),(1794,318),(1806,318),(1807,256),(1813,246),(1819,256),(1820,346)]
pts=[(1626,350),(1632,325),(1638,318),(1639,250),(1647,238),(1655,250),(1656,262),(1660,250),(1666,262),(1668,320),(1684,322),(1690,292),(1706,280),(1718,268),(1723,262),(1729,268),(1744,284),(1752,302),(1762,322),(1777,322),(1778,248),(1786,232),(1794,248),(1797,322),(1804,322),(1806,258),(1813,244),(1821,258),(1822,350)]
cv2.fillPoly(mos,[np.array(pts,np.int32)],255); ma=cv2.GaussianBlur(mos,(0,0),1.0)[...,None]/255.
out=out*(1-ma)+f*ma
# feather left edge
fe=np.clip((xx-1290)/18,0,1)[...,None]; out=f*(1-fe)+out*fe
# keep the ridge trees: anything clearly dark & green above my line stays
gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); keep=((gray<112)&(yy>225)&(xx<1470)&(yy>ridge[None,:]-46)).astype(np.uint8)*255
keep=cv2.GaussianBlur(cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),.8)[...,None]/255.
out=out*(1-keep)+f*keep
out=np.clip(out,0,255).astype(np.uint8); cv2.imwrite(C+'litar2.png',out); cv2.imwrite(C+'_l1.jpg',out[100:480,1150:1920])
# --- housing: gibberish corner mark on the road
r=cv2.imread(C+'rumah.png'); m=np.zeros(r.shape[:2],np.uint8); m[1044:1078,1700:1912]=255
src=r.copy(); patch=r[1040:1080,1380:1592] if False else r[1036:1080,1440:1660]
rr=cv2.inpaint(r,m,9,cv2.INPAINT_TELEA); n=np.random.default_rng(2).normal(0,5,r.shape[:2]); 
mm=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.; rr=np.clip(rr+n[...,None]*mm,0,255).astype(np.uint8); cv2.imwrite(C+'rumah2.png',rr); cv2.imwrite(C+'_r1.jpg',rr[980:1080,1500:1920])
# --- aerials: small round mark bottom-right → clone vegetation from beside it
for k in ('done','mid'):
    a=cv2.imread(G+f'aerial_{k}.png'); ya,yb,xa,xb=1028,1080,1860,1906
    print(k); s=a[1000:1080,1780:1920]; cv2.imwrite(C+f'_{k}.jpg',s)
    p=a[952:1004,1862:1908]; m=np.zeros((52,46),np.uint8); cv2.ellipse(m,(24,29),(21,24),0,0,360,255,-1); m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]/255.
    a[ya:yb,xa:xb]=(a[ya:yb,xa:xb]*(1-m)+p*m).astype(np.uint8); cv2.imwrite(G+f'aerial_{k}2.png',a); cv2.imwrite(C+f'_{k}2.jpg',a[1000:1080,1780:1920])
v=lambda p,h:cv2.resize(cv2.imread(C+p),(770,h))
cv2.imwrite(C+'_q.jpg',np.vstack([cv2.imread(C+'_l1.jpg'),v('_r1.jpg',183),np.hstack([cv2.resize(cv2.imread(C+'_'+k+'.jpg'),(385,220)) for k in('done','done2')]),np.hstack([cv2.resize(cv2.imread(C+'_'+k+'.jpg'),(385,220)) for k in('mid','mid2')])]))
