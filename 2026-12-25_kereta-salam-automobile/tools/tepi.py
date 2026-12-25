# asas sisi tepat: foto rasmi Perodua (brochure Alza, m/s 2) -> warna hitam, cermin tinted
import cv2,numpy as np
S=2
I0=cv2.imread('../pd/sisi0.png');H,W=I0.shape[:2]
A=lambda s,ox,oy:np.array([[ox+float(q.split(',')[0])/2,oy+float(q.split(',')[1])/2] for q in s.split()])
a=lambda s:A(s,80,180);b=lambda s:A(s,850,180)
# garis luar badan (tanpa tayar)
luar=np.vstack([a('36,850 50,720 48,560 66,510 66,425 120,408 172,350 155,335 290,170 285,90 420,66 570,48 572,2 640,10 700,40 1000,38 1400,48 1835,68'),b('300,68 420,92 560,140 720,215 900,340 1040,418 1180,434 1330,452 1460,482 1570,518 1660,560 1692,596 1692,740 1690,770 1704,930 1700,1052 1560,1106 1476,1100 1476,950 1430,830 1330,770 1190,755 1050,785 950,870 900,980 893,1108 0,1100'),a('935,1090 932,1010 900,890 830,800 720,745 600,740 500,780 420,870 370,960 358,1035 60,980')])
def pm(P,blur=.8,shape=(H,W)):
    m=np.zeros(shape,np.float32)
    for p in P: cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],1.,cv2.LINE_AA,4)
    return cv2.GaussianBlur(m,(0,0),blur) if blur else m
m=pm([luar],0)
k=np.ones((9,9),np.uint8);g=np.where(m>.5,3,2).astype(np.uint8);g[cv2.erode((m>.5).astype(np.uint8),k,iterations=2)>0]=1;g[cv2.dilate((m>.5).astype(np.uint8),k,iterations=1)==0]=0
cv2.grabCut(I0,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
M=((g==1)|(g==3)).astype(np.uint8);M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
M=cv2.GaussianBlur(M.astype(np.float32),(0,0),.9)
lampu=pm([a('64,418 130,412 272,436 274,450 110,522 64,516')],1.5)
kaca=[a('440,315 480,280 640,205 780,184 806,195 800,260 770,330 720,355 560,345 450,325'),a('932,262 978,142 1498,138 1506,416 932,396'),b('72,140 240,134 420,170 560,225 676,290 690,340 684,455 106,424')]
K=pm(kaca,1.2)
def asas():
    I=I0.astype(np.float32);L=(I@np.array([.114,.587,.299],np.float32))[:,:,None]/255
    t=(L**1.32*.80)*np.array([1.05,1.0,.975])                       # hitam metalik, pantulan langit kekal
    v=t*255;out=I*(1-M[:,:,None])+v*M[:,:,None]
    # kaca tinted
    kg=(L**1.25*.50)*np.array([1.06,1.0,.95])*255;kb=cv2.GaussianBlur(kg.astype(np.float32),(0,0),9);out=out*(1-K[:,:,None])+(kb*.75+kg*.25)*K[:,:,None]
    lp=lampu[:,:,None];out=out*(1-lp)+I*lp
    # kesan coklat di tepi badan
    d=cv2.GaussianBlur(cv2.dilate(M,np.ones((25,25),np.uint8)),(0,0),5)*(np.arange(H)[:,None]>330);d=(d*np.clip((I[:,:,2]-I[:,:,0]-8)/14,0,1)*(1-M))[:,:,None]*(np.arange(W)[None,:,None]>1380);out=out*(1-d)+v*d
    bg=I*.0+I@np.array([[.114,.114,.114],[.587,.587,.587],[.299,.299,.299]],np.float32);n=1-M[:,:,None];n=n*(1-lp);out=out*(1-n)+(I*.62+bg*.38)*n
    return np.clip(out+0,0,255).astype(np.uint8)
if __name__=='__main__': cv2.imwrite('asas_sisi.png',asas());cv2.imwrite('m.png',(M*255).astype(np.uint8))
