# Vektor bersih: kontur subpiksel -> bucu -> garis lurus atau lengkung Bezier (Schneider).
import numpy as np, cv2, json
from skimage import measure
from numpy.linalg import norm
L='logo/'
def alpha(n): return cv2.imread(L+n+'.png',cv2.IMREAD_UNCHANGED)[:,:,3].astype(np.float32)/255
def bez(c,t):
    t=t[:,None];return (1-t)**3*c[0]+3*(1-t)**2*t*c[1]+3*(1-t)*t**2*c[2]+t**3*c[3]
def gen(P,u,t1,t2):
    b0,b1,b2,b3=(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3
    A1=b1[:,None]*t1;A2=b2[:,None]*t2
    C=np.array([[np.sum(A1*A1),np.sum(A1*A2)],[np.sum(A1*A2),np.sum(A2*A2)]])
    T=P-((b0+b1)[:,None]*P[0]+(b2+b3)[:,None]*P[-1])
    X=np.array([np.sum(A1*T),np.sum(A2*T)]);d=np.linalg.det(C);s=norm(P[0]-P[-1])
    if abs(d)>1e-9: a1,a2=np.linalg.solve(C,X)
    else:a1=a2=0
    if a1<s*1e-3 or a2<s*1e-3:a1=a2=s/3
    return np.array([P[0],P[0]+t1*a1,P[-1]+t2*a2,P[-1]])
def fit(P,t1,t2,tol,depth=0):
    if len(P)<4: s=norm(P[0]-P[-1])/3; return [np.array([P[0],P[0]+t1*s,P[-1]+t2*s,P[-1]])]
    d=np.r_[0,np.cumsum(norm(np.diff(P,axis=0),axis=1))];u=d/d[-1]
    for _ in range(12):
        c=gen(P,u,t1,t2);Q=bez(c,u);e=norm(Q-P,axis=1)
        if e.max()<tol:return [c]
        d1=3*((1-u)**2)[:,None]*(c[1]-c[0])+6*((1-u)*u)[:,None]*(c[2]-c[1])+3*(u*u)[:,None]*(c[3]-c[2])
        d2=6*(1-u)[:,None]*(c[2]-2*c[1]+c[0])+6*u[:,None]*(c[3]-2*c[2]+c[1])
        n=np.sum((Q-P)*d1,1);m=np.sum(d1*d1,1)+np.sum((Q-P)*d2,1);u=np.clip(np.where(abs(m)>1e-9,u-n/m,u),0,1)
    i=int(np.clip(e.argmax(),3,len(P)-4)) if len(P)>8 else len(P)//2
    k=min(12,i,len(P)-1-i);t=P[i-k]-P[i+k];t=t/(norm(t)+1e-9)
    return fit(P[:i+1],t1,t,tol,depth+1)+fit(P[i:],-t,t2,tol,depth+1)
def lineof(P):
    c=P.mean(0);_,_,v=np.linalg.svd(P-c);return c,v[0]
def contour(P,win,ang,ltol,ctol):
    # sampel semula 0.5px
    P=P[:-1] if norm(P[0]-P[-1])<1e-6 else P
    Q=np.vstack([P,P[:1]]);d=np.r_[0,np.cumsum(norm(np.diff(Q,axis=0),axis=1))];n=int(d[-1]/.5);s=np.linspace(0,d[-1],n,endpoint=False)
    P=np.c_[np.interp(s,d,Q[:,0]),np.interp(s,d,Q[:,1])]
    k=int(win/.5);a=P-np.roll(P,k,0);b=np.roll(P,-k,0)-P
    th=np.degrees(np.arccos(np.clip(np.sum(a*b,1)/(norm(a,axis=1)*norm(b,axis=1)+1e-9),-1,1)))
    cor=[i for i in range(n) if th[i]>ang and th[i]==max(th[(i+j)%n] for j in range(-k,k+1))]
    cor=[c for j,c in enumerate(cor) if j==0 or c-cor[j-1]>k//2]
    if not cor: cor=[0]
    segs=[]
    for j,c in enumerate(cor):
        e=cor[(j+1)%len(cor)];idx=np.arange(c,e if e>c else e+n)%n;idx=np.r_[idx,e]
        S=P[idx];tr=max(2,int(1.6/.5)) if len(S)>16 else 0
        core=S[tr:len(S)-tr] if tr else S
        c0,v=lineof(core);dev=abs((core-c0)@np.array([-v[1],v[0]])).max()
        segs.append(dict(S=core,line=dev<ltol,c=c0,v=v if (core[-1]-core[0])@v>0 else -v))
    m=len(segs);J=[]
    for j in range(m):            # titik bucu antara segmen j-1 dan j
        A,B=segs[j-1],segs[j]
        def end(s,last):
            if s['line']:return s['c'],s['v']
            S=s['S'];q=S[-10:] if last else S[:10];c_,v_=lineof(q);return c_,v_
        if m==1: J.append(P[cor[0]]);continue
        (p,v),(q,w)=end(A,True),end(B,False);M=np.array([v,-w]).T
        raw=P[cor[j]]
        if abs(np.linalg.det(M))>.12:
            t=np.linalg.solve(M,q-p);X=p+v*t[0];J.append(X if norm(X-raw)<4 else raw)
        else:J.append(raw)
    f=lambda p:f"{p[0]:.2f} {p[1]:.2f}";o='M'+f(J[0])
    for j,s in enumerate(segs):
        p,q=J[j],J[(j+1)%m]
        if s['line'] and m>1:o+='L'+f(q);continue
        S=np.vstack([p,s['S'],q]) if m>1 else np.vstack([P[cor[0]:],P[:cor[0]+1]])
        kk=min(10,len(S)-1);t1=S[kk]-S[0];t2=S[-1-kk]-S[-1]
        if m==1:t1=S[kk]-S[-1-kk];t2=-t1
        for c in fit(S,t1/norm(t1),t2/norm(t2),ctol):o+='C'+' '.join(f(x) for x in c[1:])
    return o+'Z',m
def trace(a,sig,win,ang,ltol,ctol,minlen=20):
    a=cv2.GaussianBlur(np.pad(a,8),(0,0),sig);o=''
    for c in measure.find_contours(a,.5):
        c=c[:,::-1]-8+.5
        if len(c)<minlen:continue
        d,m=contour(c,win,ang,ltol,ctol);o+=d
    return o
out={}
out['gold']=trace(alpha('mark_gold_ondark'),.8,6,26,.7,.7)
out['letter']=trace(alpha('mark_letter_ondark'),.8,6,26,.7,.7)
_a=alpha('salam_ondark');_s=_a.copy();_s[:,190:]=0;_r=_a.copy();_r[:,:190]=0
out['salam']=trace(_s,.7,3.5,42,.6,.55)+trace(_r,.7,4,26,.9,.45)
_a=alpha('automobile_word_ondark');out['auto']=''
import scipy.ndimage as nd
_l,_n=nd.label(_a>.15,np.ones((3,3)));_b=sorted(nd.find_objects(_l),key=lambda q:q[1].start);print([(q[1].start,q[1].stop) for q in _b])
for ch,q in zip('AUTOMOBILE',_b):
    m=np.zeros_like(_a);m[:,q[1].start-1:q[1].stop+1]=_a[:,q[1].start-1:q[1].stop+1]
    if ch=='O':
        yy,xx=np.where(m>.5);X0,X1,Y0,Y1=q[1].start+.3,q[1].stop-.3,581.3,622.0;t=5.9;tx=6.5
        def el(a0,a1,b0,b1,K=.575):
            cx,cy,rx,ry=(a0+a1)/2,(b0+b1)/2,(a1-a0)/2,(b1-b0)/2;kx,ky=rx*K,ry*K
            return f'M{a0:.2f} {cy:.2f}C{a0:.2f} {cy-ky:.2f} {cx-kx:.2f} {b0:.2f} {cx:.2f} {b0:.2f}C{cx+kx:.2f} {b0:.2f} {a1:.2f} {cy-ky:.2f} {a1:.2f} {cy:.2f}C{a1:.2f} {cy+ky:.2f} {cx+kx:.2f} {b1:.2f} {cx:.2f} {b1:.2f}C{cx-kx:.2f} {b1:.2f} {a0:.2f} {cy+ky:.2f} {a0:.2f} {cy:.2f}Z'
        out['auto']+=el(X0,X1,Y0,Y1)+el(X0+tx,X1-tx,Y0+t,Y1-t);continue
    curved=ch in 'UOB';out['auto']+=trace(m,.6,3 if curved else 2.5,55 if curved else 30,.6 if curved else .9,.4 if ch!='O' else .9)
json.dump(out,open('logo_clean.json','w'))
for k in out:print(k,len(out[k]),out[k].count('L'),out[k].count('C'))
