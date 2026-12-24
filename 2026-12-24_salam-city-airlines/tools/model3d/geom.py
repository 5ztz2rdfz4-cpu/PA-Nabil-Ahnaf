# smooth A350 surfaces rebuilt from the model's own cross-sections. metres, x = nose, y = port, z = up
import numpy as np
from scipy.interpolate import PchipInterpolator as PI
XN,XT=35.556,-30.052
R=[(35.556,4.28,4.28,0),(35.3,4.88,3.74,.49),(35.0,5.17,3.51,.73),(34.3,5.78,3.20,1.15),(33.5,6.42,2.93,1.51),(32.5,7.14,2.77,1.87),(30.8,7.96,2.665,2.33),(29.4,8.35,2.625,2.66),(27.5,8.57,2.62,2.90),(25.7,8.61,2.62,2.99),(20,8.61,2.62,2.99),(-9.0,8.61,2.62,2.99),(-11.4,8.605,2.65,2.985),(-13.0,8.59,2.80,2.95),(-15.8,8.54,3.32,2.78),(-17.7,8.47,3.72,2.55),(-19.8,8.32,4.20,2.20),(-22.9,8.06,4.95,1.62),(-25.8,7.83,5.61,1.12),(-28.4,7.60,6.22,.70),(-29.7,7.45,6.55,.45),(-30.052,7.36,6.70,.34)]
_r=np.array(R); _q=np.sqrt(XN-_r[:,0])
TOP,BOT,HW=[PI(_q,_r[:,i]) for i in (1,2,3)]
def sec(x): q=np.sqrt(np.clip(XN-np.asarray(x,float),0,None)); return TOP(q),BOT(q),HW(q)
def fuselage(ns=420,nt=128):
    q=np.linspace(0,np.sqrt(XN-XT),ns); x=XN-q**2; t=np.arange(nt+1)/nt; T,B,H=sec(x); a=2*np.pi*t
    P=np.stack([np.repeat(x[:,None],nt+1,1),H[:,None]*np.sin(a),(T+B)[:,None]/2+(T-B)[:,None]/2*np.cos(a)],-1); s=(XN-x)/(XN-XT)
    U=np.stack([np.repeat(s[:,None],nt+1,1),np.repeat(1-t[None],ns,0)],-1); return grid(P,U)
def grid(P,U,flip=False):
    n,m=P.shape[:2]; i=np.arange(n*m).reshape(n,m); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    if flip: F=F[:,::-1]
    return P.reshape(-1,3),F,U.reshape(-1,2)
def lathe(prof,cy,cz,nt=144,slant=None,flip=False):
    p=np.array(prof,float); t=np.arange(nt+1)/nt; a=2*np.pi*t; x=np.repeat(p[:,0:1],nt+1,1); r=p[:,1:2]
    y=cy+r*np.sin(a); z=cz+r*np.cos(a)
    if slant is not None: x=x+slant*np.clip((p[:,0:1]-11.6)/2,0,1)*(np.cos(a)[None]*r)
    P=np.stack([x,y,z],-1); U=np.stack([np.repeat(p[:,2:3],nt+1,1) if p.shape[1]>2 else x*0,np.repeat(((1+np.cos(a))/2)[None],len(p),0)],-1); return grid(P,U,flip)
def smooth(pts,n):  # centripetal-ish pchip through a poly-line
    p=np.array(pts,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; s=np.linspace(0,d[-1],n); return np.c_[PI(d,p[:,0])(s),PI(d,p[:,1])(s)]
FX=12.05 # fan plane
def nacelle(cy,cz=2.853):
    out=smooth([(13.42,1.70),(13.36,1.76),(13.2,1.825),(12.9,1.90),(12.4,1.965),(11.6,2.02),(10.6,2.035),(9.6,1.985),(8.8,1.90),(8.0,1.755),(7.5,1.635)],90); lip=smooth([(12.2,1.665),(12.7,1.635),(13.05,1.62),(13.3,1.632),(13.40,1.66),(13.42,1.70)],40)
    f=lambda p:np.c_[p,(13.5-p[:,0])/6.0]
    cut=out[:,0]>12.98; k=cut.sum()
    lipall=np.r_[lip[lip[:,0]>12.75],out[:k+1][1:]]; duct=lip[lip[:,0]<=12.80]
    nz=np.array([(7.5,1.635),(7.5,1.60),(8.2,1.62),(9.4,1.60)])
    return dict(cowl=lathe(f(out[k:]),cy,cz,slant=.085,flip=True),lip=lathe(f(lipall),cy,cz,slant=.085,flip=True),duct=lathe(f(np.r_[[(11.6,1.665)],duct]),cy,cz,slant=.085,flip=True),nozzle=lathe(f(nz),cy,cz,flip=True))
def fan(n=22,r0=.42,r1=1.645,nr=26,nc=9):
    # one wide-chord swept blade, copied n times; plane x=0, spins about x
    V=[];F=[];o=0; rr=np.linspace(r0,r1,nr)
    for j in range(n):
        for side in (0,1):
            k=(rr-r0)/(r1-r0); st=np.radians(28+36*k**.9); ch=(.36+.16*np.sin(np.pi*np.clip(k*.9+.05,0,1))); sw=-.13*np.sin(np.pi*k)+.22*np.clip(k-.55,0,1)**1.4*2   # stagger, chord, sweep
            c=np.linspace(-.5,.5,nc); th=.028*(1-.6*k)[:,None]*(1-(2*c[None])**2)**.5*(1 if side else -1); cam=.05*(1-(2*c[None])**2)
            u=c[None]*ch[:,None]; ax=u*np.cos(st)[:,None]+(th+cam)*np.sin(st)[:,None]; tg=u*np.sin(st)[:,None]-(th+cam)*np.cos(st)[:,None]+sw[:,None]
            a=2*np.pi*j/n+tg/rr[:,None]; P=np.stack([ax,rr[:,None]*np.sin(a),rr[:,None]*np.cos(a)],-1).reshape(-1,3)
            i=np.arange(nr*nc).reshape(nr,nc)+o; f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); V.append(P); F.append(f if side else f[:,::-1]); o+=nr*nc
    return np.concatenate(V),np.concatenate(F)
def spinner():
    p=np.array([(.86,0.001),(.85,.03),(.74,.12),(.55,.235),(.3,.345),(.05,.42),(-.15,.44)]); p=smooth(p,40); return lathe(np.c_[p,np.linspace(0,1,40)],0,0,96,flip=True)
