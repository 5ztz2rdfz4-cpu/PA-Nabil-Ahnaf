# padan garis luar 182 ke imej lain ikut 7 mercu, lepas tu snap
import sys;sys.path.insert(0,'.')
from poly import *
k=1.2228;o=np.array([340,250])
V={'BS25182':[(189,131),(323,130),(18,318),(472,310),(91,607),(400,608),(245,50)],
'BS25127':[(178,131),(310,129),(10,306),(477,300),(82,618),(402,620),(246,50)],
'BS24600':[(1213-1030.4,140),(1341-1030.4,139),(1046-1030.4,317),(1503-1030.4,317),(1119-1030.4,617),(1427-1030.4,620),(1281-1030.4,60)],
'BS25069':[(1767-1545.6,86),(1900-1545.6,84),(1582-1545.6,273),(2060-1545.6,270),(1656-1545.6,578),(1975-1545.6,580),(1833-1545.6,3)],
'BS25038':[(2282-2060.8,102),(2415-2060.8,100),(2097-2060.8,290),(2575-2060.8,290),(2172-2060.8,593),(2491-2060.8,595),(2348-2060.8,18)]}
def start(n):
    A=np.array(V['BS25182'],np.float32)*k+o;B=np.array(V[n],np.float32)*k+o
    X=np.hstack([A,np.ones((7,1))]);M=np.linalg.lstsq(X,B,rcond=None)[0]
    q=P182/S0+O0;return np.hstack([q,np.ones((len(q),1))])@M
if __name__=='__main__':
    for n in sys.argv[1:]:
        import os
        i=cv2.imread(f'sr_{n}.png') if os.path.exists(f'sr_{n}.png') else cv2.resize(cv2.imread(f'src/{n}.jpg')[40:1030],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
        q=start(n);x0,y0=q.min(0)-12;a=(255*(i/255)**.5).astype(np.uint8)
        qq=(q-(0,40))*4;cv2.polylines(a,[qq.astype(np.int32)],True,(0,0,255),3)
        for j,p in enumerate(qq): cv2.circle(a,tuple(int(v) for v in p),6,(255,255,0),-1)
        a=a[int((y0-40)*4):int((y0-40)*4)+2880,int(x0*4):int(x0*4)+2400];print(n,x0,y0)
        cv2.imwrite(f'p_{n}.png',cv2.resize(a,None,fx=.42,fy=.42,interpolation=3))
