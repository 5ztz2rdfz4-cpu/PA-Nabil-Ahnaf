"""Bunga raya painter: always five whole petals."""
import numpy as np,cv2
def petalR(phi,half,seed):
    r=np.random.default_rng(seed); x=np.clip(np.abs(phi)/half,0,1); base=np.power(np.clip(np.cos(x*np.pi/2),0,1),.42)
    ruf=sum(a*np.sin(f*phi*180/np.pi*np.pi/180*k+p) for a,f,k,p in ((.030,1,9,r.uniform(0,6)),(.020,1,17,r.uniform(0,6)),(.011,1,31,r.uniform(0,6))))
    return base*(1+ruf)
def flower(N=1300,rot=-90,seed=3,half=50):
    """BGRA, five overlapping red petals with veins, folds and a full stamen column"""
    g=(np.arange(N)+.5)/N*2.5-1.25; X,Y=np.meshgrid(g,g); X=X.astype(np.float32); Y=Y.astype(np.float32); r=np.hypot(X,Y); th=np.degrees(np.arctan2(Y,X)); rng=np.random.default_rng(seed)
    L=[1.0,.97,1.02,.96,1.0]; P=[]
    for k in range(5):
        phi=(th-(rot+72*k)+180)%360-180; R=L[k]*petalR(np.radians(phi),np.radians(half),seed*7+k); R=np.where(np.abs(phi)<half,R,0); P.append((phi,R,(R-r)))
    col=np.zeros((N,N,3),np.float32); al=np.zeros((N,N),np.float32); px=2.5/N; aa=lambda d:np.clip(d/px/1.6+.5,0,1)
    def paint(k):
        phi,R,_=P[k]; u=np.clip(r/np.maximum(R,1e-3),0,1.2); s=phi/half
        q=np.random.default_rng(seed*31+k); bend=s*(1+.22*(1-u)); n1=np.interp(bend,np.linspace(-1.3,1.3,46),q.uniform(0,1,46)); n2=np.interp(bend,np.linspace(-1.3,1.3,120),q.uniform(0,1,120)); n3=np.interp(bend,np.linspace(-1.3,1.3,240),q.uniform(0,1,240))
        fib=.55*n1+.30*n2*np.clip(u*1.6,0,1)+.22*n3*np.clip(u*1.8-.5,0,1)
        vein=np.zeros_like(u)
        for j in range(-6,7):
            c=j/6*.86*(1-.10*(1-u)**2)+.012*np.sin(u*9+j); w=.0085*(1.35-u); vein=np.maximum(vein,np.exp(-((s-c)/np.maximum(w/np.maximum(u,.12)*.55,.006))**2)*np.clip(1.15-u,0,1))
        fold=.5+.5*np.cos(s*np.pi*1.05+.35); ruff=np.sin(np.radians(phi)*q.uniform(8,10)+q.uniform(0,6))*np.clip((u-.55)/.45,0,1)**1.5
        light=.44+.34*fold+.20*ruff+.34*(fib-.5)+.10*np.clip((u-.3)/.6,0,1)
        light*=np.interp(u,[0,.12,.30,.55,.85,1.0],[.10,.18,.55,.92,1.08,1.0]); light-=.17*vein
        rim=np.exp(-((R-r)/.016)**2)*.16*(R>0); light+=rim
        t=np.clip(light,0,1.25)
        stops=[0,.12,.30,.50,.72,.92,1.25]; Bc=[10,14,22,30,44,92,168]; Gc=[0,2,6,16,36,92,176]; Rc=[34,66,128,186,228,246,255]
        return np.stack([np.interp(t,stops,c) for c in (Bc,Gc,Rc)],-1)
    # petal k lies over petal k+1, all the way round
    C=[paint(k) for k in range(5)]; M=[aa(p[2])*(np.abs(p[0])<half) for p in P]
    for k in range(5): col=np.where((M[k]>0)[...,None]&(al<=0)[...,None],C[k],col); al=np.maximum(al,M[k])
    out=np.zeros_like(col)
    for k in range(5):
        o=M[(k-1)%5]; own=M[k]*(1-o); near=np.clip(cv2.GaussianBlur(o,(0,0),.05/px)*1.25,0,1)*.8+np.clip(cv2.GaussianBlur(o,(0,0),.014/px)*1.6,0,1)*.35; sh=1-.66*np.clip(near,0,1)
        out+=C[k]*sh[...,None]*own[...,None]
    w=sum(M[k]*(1-M[(k-1)%5]) for k in range(5)); out=out/np.maximum(w,1e-3)[...,None]; al=np.clip(np.maximum.reduce(M),0,1)
    eye=np.exp(-(r/.17)**2); out=out*(1-.82*eye[...,None])+np.array([14,2,34],np.float32)*(.82*eye[...,None])
    return np.dstack([out,al*255]).astype(np.float32),px
def stamen(img,px,to=(-.86,-.72),seed=5,bend=.16):
    """column, filaments with pollen heads, five red stigma pads"""
    N=img.shape[0]; ss=1; c=lambda x,y:(int(round((x+1.25)/px*16)),int(round((y+1.25)/px*16))); r=np.random.default_rng(seed); lay=np.zeros((N,N,4),np.float32)
    def line(p,q,w,colr): nonlocal_draw(p,q,w,colr)
    t=np.linspace(0,1,90); ex,ey=to; nx,ny=-ey,ex; bx=ex*t+nx*bend*np.sin(np.pi*t)*.5; by=ey*t+ny*bend*np.sin(np.pi*t)*.5
    im=img[...,:3].copy(); al=img[...,3].copy()
    def draw(f,colr,soft=.8):
        m=np.zeros((N,N),np.uint8); f(m); m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),soft); im[:]=im*(1-m[...,None])+np.array(colr,np.float32)*m[...,None]; al[:]=np.maximum(al,m*255)
    W=lambda q:max(1,int(round(q/px)))
    # soft shadow of the column on the petals
    m=np.zeros((N,N),np.uint8); [cv2.line(m,c(bx[i]+.035,by[i]+.05),c(bx[i+1]+.035,by[i+1]+.05),255,W(.05),cv2.LINE_AA,4) for i in range(80)]; m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),.02/px)*.5; im*=(1-m*(al/255))[...,None]
    for i in range(89):
        w=np.interp(t[i],[0,.3,1],[.062,.046,.030]); k=np.interp(t[i],[0,.25,1],[0,1,1]); a=np.array([26,34,150])*(1-k)+np.array([60,120,238])*k
        draw(lambda q:cv2.line(q,c(bx[i],by[i]),c(bx[i+1],by[i+1]),255,W(w),cv2.LINE_AA,4),a,.6) if i%1==0 else None
    draw(lambda q:[cv2.line(q,c(bx[i]-.008*nx*0-.007,by[i]-.007),c(bx[i+1]-.007,by[i+1]-.007),255,W(.011),cv2.LINE_AA,4) for i in range(18,88)],(150,206,255),.9)
    heads=[]
    for j in range(54):
        s=r.uniform(.44,.93); i=int(s*89); side=1 if j%2 else -1; ln=r.uniform(.07,.17)*np.interp(s,[.44,.7,.93],[.8,1.1,.85]); an=r.uniform(-.5,.9); ux,uy=ex/np.hypot(ex,ey),ey/np.hypot(ex,ey); vx,vy=-uy*side,ux*side; dx=(vx*np.cos(an*.6)+ux*np.sin(an*.8))*ln; dy=(vy*np.cos(an*.6)+uy*np.sin(an*.8))*ln; heads.append((bx[i],by[i],bx[i]+dx,by[i]+dy,r.uniform(.017,.026)))
    draw(lambda q:[cv2.line(q,c(a,b),c(d,e),255,W(.007),cv2.LINE_AA,4) for a,b,d,e,_ in heads],(70,120,240),.5)
    draw(lambda q:[cv2.circle(q,c(d+.006,e+.007),int((z+.004)/px*16),255,-1,cv2.LINE_AA,4) for *_,d,e,z in heads],(10,60,150),.8)
    draw(lambda q:[cv2.circle(q,c(d,e),int(z/px*16),255,-1,cv2.LINE_AA,4) for *_,d,e,z in heads],(38,186,252),.6)
    draw(lambda q:[cv2.circle(q,c(d-.005,e-.006),int(z*.45/px*16),255,-1,cv2.LINE_AA,4) for *_,d,e,z in heads],(150,236,255),.6)
    ux,uy=ex/np.hypot(ex,ey),ey/np.hypot(ex,ey); T=[(np.radians(a)) for a in (-62,-31,0,31,62)]
    tips=[(ex+(ux*np.cos(a)-uy*np.sin(a))*.115,ey+(uy*np.cos(a)+ux*np.sin(a))*.115) for a in T]
    draw(lambda q:[cv2.line(q,c(ex,ey),c(*p),255,W(.012),cv2.LINE_AA,4) for p in tips],(50,90,225),.5)
    draw(lambda q:[cv2.circle(q,c(*p),int(.031/px*16),255,-1,cv2.LINE_AA,4) for p in tips],(24,24,170),.7); draw(lambda q:[cv2.circle(q,c(p[0]-.007,p[1]-.008),int(.015/px*16),255,-1,cv2.LINE_AA,4) for p in tips],(80,90,246),.7)
    return np.dstack([im,al])
if __name__=='__main__':
    f,px=flower(); f=stamen(f,px); a=f[...,3:]/255; bg=np.array([84,78,14],np.float32); v=np.clip(f[...,:3]*a+bg*(1-a),0,255).astype(np.uint8); np.save('bunga.npy',np.clip(f,0,255).astype(np.uint8)); cv2.imwrite('_bg.png',np.hstack([cv2.resize(v,(900,900),interpolation=cv2.INTER_AREA),cv2.copyMakeBorder(cv2.resize(v,(230,230),interpolation=cv2.INTER_AREA),0,670,0,0,cv2.BORDER_CONSTANT)]))
