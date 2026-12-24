# Lukis semula huruf S (SALAM) dengan tepi lurus dan lengkung bersih; padankan dengan raster logo asal.
import json,re,numpy as np,cv2
from PIL import Image
from scipy.optimize import least_squares
P=json.load(open('logo_clean.json'))
a=np.array(Image.open('logo/salam_ondark.png').convert('RGBA'))[:,:,3].astype(np.float32)/255
X0,Y0,X1,Y1=8,426,184,552;T=a[Y0:Y1,X0:X1]
def path(p):
    xl,xr,xt,yt,y1,y2,y3,y4,yb, aL,kLx,kLy, aR,kRx,kRy, cl,al,cr,ar=p
    m1=(yt+y3)/2;m2=(y2+yb)/2;c1=(y1+y2)/2;c2=(y3+y4)/2;k=.5523
    C=lambda *v:('C',v);L=lambda *v:('L',v)
    return [('M',(xl,yb)),L(xl,y4),L(cr-ar,y4),                                   # bar bawah, tepi atas
      C(cr-ar+k*ar,y4,cr,c2+k*(y4-c2),cr,c2),C(cr,c2-k*(c2-y3),cr-ar+k*ar,y3,cr-ar,y3),
      L(xl+aL,y3),C(xl+aL-kLx*aL,y3,xl,m1+kLy*(y3-m1),xl,m1),C(xl,m1-kLy*(m1-yt),xl+aL-kLx*aL,yt,xl+aL,yt),
      L(xt,yt),L(xt,y1),L(cl+al,y1),C(cl+al-k*al,y1,cl,c1-k*(c1-y1),cl,c1),C(cl,c1+k*(y2-c1),cl+al-k*al,y2,cl+al,y2),
      L(xr-aR,y2),C(xr-aR+kRx*aR,y2,xr,m2-kRy*(m2-y2),xr,m2),C(xr,m2+kRy*(yb-m2),xr-aR+kRx*aR,yb,xr-aR,yb)]
def poly(p,n=24):
    o=[];c=None;t=np.linspace(0,1,n)[1:,None]
    for k,v in path(p):
        v=np.array(v,float).reshape(-1,2)
        if k in'ML':o.append(v)
        else:o.append((1-t)**3*c+3*(1-t)**2*t*v[0]+3*(1-t)*t*t*v[1]+t**3*v[2])
        c=v[-1]
    return np.vstack(o)
S=8
def ras(p):
    m=np.zeros(((Y1-Y0)*S,(X1-X0)*S),np.uint8);q=((poly(p)-[X0,Y0])*S-.5)
    cv2.fillPoly(m,[np.round(q*256).astype(np.int32)],255,cv2.LINE_AA,8);return cv2.resize(m,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA).astype(np.float32)/255
p0=np.array([16.4,174.1,167.8,434.3,459,474.9,498.95,518.2,544, 42,.6,.6, 42,.6,.6, 48.6,8,140.4,9.5])
f=lambda p:(ras(p)-T).ravel()
r=least_squares(f,p0,diff_step=2e-3,x_scale=np.maximum(np.abs(p0)*.01,.05),max_nfev=60)
print('ralat awal',round(float(np.abs(f(p0)).mean()),4),'akhir',round(float(np.abs(r.x*0+0).sum()+np.abs(f(r.x)).mean()),4),'maks',round(float(np.abs(f(r.x)).max()),2));print(r.x.round(2).tolist())
d=''.join(k+' '.join(f'{v:.2f}' for v in vs) for k,vs in path(r.x))+'Z'
i=P['salam'].index('Z')+1;print('kontur pertama lama',P['salam'][:20],'| baki',P['salam'][i:i+30])
Q=dict(P);Q['salam']=d+P['salam'][i:];json.dump(Q,open('logo_clean2.json','w'))
