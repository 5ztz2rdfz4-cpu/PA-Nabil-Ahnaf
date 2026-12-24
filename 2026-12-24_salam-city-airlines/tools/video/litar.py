import cv2,numpy as np
C='/tmp/claude-0/s/000635512905/scratchpad/gen/city/'
im=cv2.imread(C+'litar.png'); f=im.astype(np.float32); H,W=im.shape[:2]
X0,X1,Y0,Y1=1240,1920,40,352
r=f[Y0:Y1,X0:X1]; rb=r[...,2]-r[...,0]; print('R-B sky',np.median(rb[100:140,60:300]),'bld',np.median(rb[230:260,370:380]))
ridge=np.interp(np.arange(X0,X1),[1240,1290,1330,1360,1400,1430,1460,1500,1540,1600,1640,1800,1850,1919],[262,282,298,308,322,333,340,346,350,354,354,350,346,342])-Y0
yy,xx=np.mgrid[0:Y1-Y0,0:X1-X0]
above=yy<ridge[None,:]
bad=((rb<cv2.GaussianBlur(rb,(0,0),1)*0+30)).astype(np.uint8)          # neutral = building/haze-blue or tree
bad=cv2.dilate(bad,np.ones((9,9),np.uint8)).astype(bool)
bad|=(yy<ridge[None,:])&(yy>ridge[None,:]-62)&(xx>60)                      # dense low blocks: always refill
for a,b,c,d in ((1448,1464,190,232),(1508,1542,170,232),(1878,1896,140,200),(1684,1706,285,318),(1744,1762,288,326),(1626,1640,285,335),(1816,1826,300,345),(1335,1470,288,345),(1630,1830,240,352)): bad[c-Y0:d-Y0,a-X0:b-X0]=True
known=(above&~bad).astype(np.float32)
# push-pull fill from clean sky only
num=r*known[...,None]; den=known.copy(); fill=np.zeros_like(r); got=np.zeros_like(den)
for s in (3,6,12,24,48,96):
    n=cv2.GaussianBlur(num,(0,0),s); d=cv2.GaussianBlur(den,(0,0),s); ok=(d>.08)&(got==0); fill[ok]=(n/np.maximum(d,1e-5)[...,None])[ok]; got[ok]=1
fill=np.where(known[...,None]>0,r,fill); fs=cv2.GaussianBlur(fill,(0,0),5); w=cv2.GaussianBlur(known,(0,0),3)[...,None]; fill=fill*w+fs*(1-w)
# soft far hills
def hill(off,amp,seed):
    q=np.random.default_rng(seed); k=np.interp(np.arange(X1-X0),np.linspace(0,X1-X0,11),q.normal(0,1,11)); k=cv2.GaussianBlur(k.reshape(1,-1).astype(np.float32),(0,0),20)[0]; return off-Y0-amp*k
for off,amp,c,a in ((306,14,(168,190,206),.45),(326,10,(146,166,180),.6)):
    h=hill(off,amp,off); m=np.clip(yy-h[None,:],0,4)/4*a; fill=fill*(1-m[...,None])+np.array(c,np.float32)*m[...,None]
fill+=np.random.default_rng(1).normal(0,1.3,fill.shape[:2])[...,None]
# replace mask = building pixels only (neutral, above ridge), minus mosque, minus dark trees
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[Y0:Y1,X0:X1]
rep=(above&bad&(xx>45)).astype(np.uint8)
tree=((g<122)&(yy>ridge[None,:]-50)&(xx<225)).astype(np.uint8); tree=cv2.morphologyEx(tree,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); rep[tree>0]=0
import math
dome=[(1720+30.5*math.cos(t),329-43*math.sin(t)) for t in np.linspace(math.pi,0,40)]; dome=[(x,y) for x,y in dome if not 1717.5<x<1722.5]; k=len(dome)//2; dome=dome[:k]+[(1718.5,280),(1720,266),(1721.5,280)]+dome[k:]
pts=[(1640,356),(1640,312),(1643,252),(1647,238),(1651,252),(1653,312),(1655,312),(1657,264),(1660,250),(1663,264),(1665,328),(1672,327),(1678,325),(1684,327),(1689,331)]+dome+[(1756,327),(1762,331),(1768,334),(1779,340),(1780,312),(1783,250),(1786.5,230),(1790,250),(1792,312),(1793,352),(1806,352),(1807,312),(1809,260),(1813,244),(1817,260),(1819,312),(1819,356)]
mo=np.zeros(rep.shape,np.uint8); cv2.fillPoly(mo,[np.array([((a-X0)*8,(b-Y0)*8) for a,b in pts],np.int32)],1,shift=3); rep[mo>0]=0
m=cv2.GaussianBlur(rep.astype(np.float32),(0,0),.9)[...,None]
o=f.copy(); o[Y0:Y1,X0:X1]=r*(1-m)+fill*m; o=np.clip(o,0,255).astype(np.uint8)
cv2.imwrite(C+'litar2.png',o); cv2.imwrite(C+'_l1.jpg',cv2.resize(o[60:440,1100:1920],None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC))
