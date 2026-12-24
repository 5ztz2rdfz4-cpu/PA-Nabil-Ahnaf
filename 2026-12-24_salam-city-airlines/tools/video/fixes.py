import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
G='/tmp/claude-0/s/000635512905/scratchpad/gen/ok/'
def wipe(a,x0,x1,y0,y1):
    for y in range(y0,y1):
        L=a[y,x0-3:x0].mean(0); R=a[y,x1:x1+3].mean(0); k=np.linspace(0,1,x1-x0)[:,None]; a[y,x0:x1]=L*(1-k)+R*k
def soft(a,y0,y1):
    # ground shadow was cut off flat: let it fall away from row y0 to the backdrop at y1
    v=cv2.GaussianBlur(a[y0-1:y0+1].mean(0,keepdims=True),(31,1),0)[0]; bg=cv2.GaussianBlur(a[y1:y1+10].mean(0,keepdims=True),(61,1),0)[0]; r=np.random.default_rng(5)
    for y in range(y0,y1):
        t=(y-y0)/(y1-y0); k=(1-t)**2.6; a[y]=bg+(v-bg)*k+r.normal(0,.5,(a.shape[1],1))
def crescent(a,cx,cy,r,col,stem):
    S=16; w=40; m=np.zeros((w*S,w*S),np.float32); o=np.array([w/2,w/2])*S; fx,fy=cx-int(cx),cy-int(cy); o=o+np.array([fx,fy])*S
    cv2.circle(m,(int(o[0]),int(o[1])),int(r*S),1.,-1); cv2.circle(m,(int(o[0]),int(o[1]-r*.52*S)),int(r*.80*S),0.,-1)
    yb=o[1]+r*S*.9; cv2.rectangle(m,(int(o[0]-.55*S),int(yb)),(int(o[0]+.55*S),int(yb+stem*S)),1.,-1); cv2.circle(m,(int(o[0]),int(yb+stem*.45*S)),int(1.25*S),1.,-1)
    m=cv2.resize(m,(w,w),interpolation=cv2.INTER_AREA)[...,None]; x0,y0=int(cx)-w//2,int(cy)-w//2; a[y0:y0+w,x0:x0+w]=a[y0:y0+w,x0:x0+w]*(1-m)+np.array(col,np.float32)*m
a=cv2.imread(G+'hajj_raw.png').astype(np.float32); print(a[352:357,1488:1491].mean((0,1))); wipe(a,1481,1498,336,353); crescent(a,1489.3,343.2,4.6,(130,205,232),5.2); cv2.imwrite(G+'hajj.png',np.clip(a+.5,0,255).astype(np.uint8)); A=a
b=cv2.imread(G+'city_raw.png').astype(np.float32); wipe(b,1364,1379,397,408); crescent(b,1371.6,402.6,3.4,(118,186,222),3.4); wipe(b,1326,1338,417,426); crescent(b,1331.6,420.8,2.5,(118,186,222),3.2); cv2.imwrite(G+'city.png',np.clip(b+.5,0,255).astype(np.uint8))
c=cv2.imread(G+'warisan_raw.png').astype(np.float32); wipe(c,827,866,333,364)
S=12; cap=(340.6,355.4)   # cap top / baseline of the other letters
f=ImageFont.truetype(G+'../../fonts/Cinzel-500.ttf',200); bb=f.getbbox('W'); hH=f.getbbox('E'); sc=(cap[1]-cap[0])/(hH[3]-hH[1]); im=Image.new('L',(bb[2]+20,hH[3]-hH[1]+40),0); ImageDraw.Draw(im).text((10-bb[0],20-hH[1]),'W',font=f,fill=255)
q=np.array(im).astype(np.float32)/255; M=np.float32([[sc,0,864.5-(bb[2]-bb[0]+10)*sc],[0,sc,cap[0]-20*sc]]); q2=cv2.GaussianBlur(q,(0,0),1/sc*.42); m=cv2.warpAffine(q2,M,(c.shape[1],c.shape[0]),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)[...,None]; c=c*(1-m)+np.array((128,205,240),np.float32)*m; soft(c,561,588); cv2.imwrite(G+'warisan.png',np.clip(c+.5,0,255).astype(np.uint8))
mj=cv2.imread(G+'../city/masjid_raw.png').astype(np.float32); wipe(mj,920,929,318,328); crescent(mj,924.2,320.0,6.0,(70,165,235),6.5); cv2.imwrite(G+'../city/masjid.png',np.clip(mj+.5,0,255).astype(np.uint8))
z=lambda i,x,y,w,h,s:cv2.resize(i[y:y+h,x:x+w].clip(0,255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
cv2.imwrite(G+'../_fx.png',np.vstack([z(b,1100,385,400,95,4),z(b,1500,385,400,95,4),np.hstack([z(mj,884,290,80,60,10),z(mj,724,200,400,300,2)])]))
# visit: leftover smudge between belly and ground shadow
v=cv2.imread(G+'visit_raw.png').astype(np.float32); o=v.copy(); X0,X1=1125,1720; rng=np.random.default_rng(3); H=v.shape[0]
L=v[:,X0-6:X0+2].mean(1); R=v[:,X1:X1+8].mean(1); yy=np.arange(H); L=cv2.GaussianBlur(L,(1,5),0); R=cv2.GaussianBlur(R,(1,5),0)
for x in range(X0,X1):
    c=v[440:505,x].mean(1); d=np.where(c<185)[0]; e=440+d[-1]+3 if len(d) else 440
    k=(x-X0)/(X1-X0); k=k*k*(3-2*k)
    for y in range(max(e,492),541):
        a=min(1,(y-e+1)/2)*min(1,(541-y)/5)*min(1,(x-X0)/20)*min(1,(X1-x)/40); lf=L[y] if y>=503 else L[503]; t=lf*(1-k)+R[y]*k+rng.normal(0,.6); o[y,x]=o[y,x]*(1-a)+t*a
cv2.imwrite(G+'visit.png',np.clip(o+.5,0,255).astype(np.uint8))
f=lambda q:np.clip((q-190)*4,0,255).astype(np.uint8)
cv2.imwrite(G+'../_v.png',np.vstack([cv2.resize(f(o[430:600,1000:1800]),None,fx=2,fy=2),cv2.resize(o[430:600,1000:1800].clip(0,255).astype(np.uint8),None,fx=2,fy=2)]))

q=cv2.imread(G+'auto_raw.png').astype(np.float32); soft(q,590,618); cv2.imwrite(G+'auto.png',np.clip(q+.5,0,255).astype(np.uint8))
