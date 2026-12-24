import sys
from hajj2 import nconv,smooth,pth,lum
from kit import *
def leaf(x,y,ang,L,W,c1,c2,rib,bend=.12,n=60,ser=.05,veins=8,op=1):
    """one leaf: two halves, midrib, side veins; base at x,y pointing to ang (deg)"""
    t=np.linspace(0,1,n); a=np.radians(ang); u=np.array([np.cos(a),np.sin(a)]); v=np.array([-u[1],u[0]]); mid=np.array([x,y])+np.outer(t*L,u)+np.outer(bend*L*np.sin(np.pi*t*.9),v)
    w=W*np.sin(np.pi*np.clip(t,0,1)**.78)**.85*(1+ser*np.abs(np.sin(t*np.pi*veins*1.0))); d=np.gradient(mid,axis=0); d/=np.hypot(*d.T)[:,None]; nn=np.stack([-d[:,1],d[:,0]],-1); A=mid+nn*w[:,None]; B=mid-nn*w[:,None]
    s=f"<g opacity='{op}'><path d='{pth(list(mid)+list(A[::-1]))}Z' fill='{c1}'/><path d='{pth(list(mid)+list(B[::-1]))}Z' fill='{c2}'/>"
    for j in range(1,veins):
        i=int(j/veins*n*.93); k=min(n-1,int(i+n*.13)); s+=''.join(f"<path d='M{mid[i][0]:.2f} {mid[i][1]:.2f}Q{(mid[i]+(E[k]-mid[i])*.55+d[i]*-.6)[0]:.2f} {(mid[i]+(E[k]-mid[i])*.55+d[i]*-.6)[1]:.2f} {(mid[i]+(E[k]-mid[i])*.93)[0]:.2f} {(mid[i]+(E[k]-mid[i])*.93)[1]:.2f}' stroke='{rib}' stroke-width='.45' stroke-opacity='.55' fill='none'/>" for E in (A,B))
    return s+f"<path d='{pth(mid[:-2])}' stroke='{rib}' stroke-width='.95' stroke-opacity='.85' fill='none' stroke-linecap='round'/></g>"
def ribbon(p,w): 
    p=np.array(p,float); d=np.gradient(p,axis=0); d/=np.maximum(np.hypot(*d.T),1e-6)[:,None]; n=np.stack([-d[:,1],d[:,0]],-1); w=np.broadcast_to(np.array(w,float),(len(p),))[:,None]/2; return pth(list(p+n*w)+list((p-n*w)[::-1]))+'Z'
def lettering(a,src):
    box=poly([(782,342),(1001,342),(1001,377),(782,377)],1.2); beak=cv2.dilate(((src[...,2]-src[...,0]>18)&(XN>1000)).astype(np.uint8),np.ones((5,5)))>0; bad=(box>.02)|beak; q=nconv(src,poly([(772,331),(1022,331),(1022,386),(772,386)]),bad,3.0); a=mix(a,q,box*(1-beak.astype(np.float32))); a=mix(a,cv2.GaussianBlur(a,(31,1),7),np.exp(-((XN-1000)/6)**2)*poly([(980,340),(1022,340),(1022,378),(980,378)],1.5)*(1-cv2.GaussianBlur(cv2.dilate(beak.astype(np.uint8),np.ones((9,15))).astype(np.float32),(0,0),2)))
    k="font-family='lobster'"; ry="transform='rotate(-4.6 790 396)'"
    red="<linearGradient id='mr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ee2436'/><stop offset='.55' stop-color='#d3122a'/><stop offset='1' stop-color='#a90b1f'/></linearGradient><linearGradient id='gs' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#f6c75f'/><stop offset='1' stop-color='#e09a1f'/></linearGradient>"
    V=f"<text x='785' y='357.4' {k} font-size='31.5' letter-spacing='.4'"; M=f"<text x='784' y='396.6' {k} font-size='50' letter-spacing='.7'"
    t=np.linspace(0,1,60); sw=np.stack([846+t*118,352.2+1.2*t+3.2*np.sin(np.pi*t)],-1); w=.7+4.4*np.sin(np.pi*t**.62)**1.2
    under=np.stack([800+t*180,404.6-1.5*np.sin(np.pi*t)],-1)
    plane="<g transform='translate(970.5 352.6) rotate(-3) scale(.62)'><path d='M14 0c0-1.5-2-2-4.4-2H4L-3.6-11h-3.3L-2.6-2h-5.6l-2.7-3.6h-2.3L-11.6 0l-1.6 5.6h2.3L-8.2 2h5.6L-6.9 11h3.3L4 2h5.6C12 2 14 1.500 14 0Z' fill='url(#gs)'/></g>"
    halo="stroke='#ffffff' stroke-width='3.4' stroke-linejoin='round' fill='#fff'"
    svg=f"<defs>{red}</defs><g {ry}>{V} {halo}>Visit</text>{M} {halo}>Malaysia</text><path d='{ribbon(sw,w)}' fill='url(#gs)'/>{plane}{V} fill='#0b2f5e'>Visit</text>{M} fill='url(#mr)'>Malaysia</text></g>"
    r=art(svg,'a_vt'); wing=poly([(880,424),(891,417.6),(897,411.2),(912,406.4),(960,397.2),(1000,389.6),(1010,387.4),(1010,430),(880,430)],.3); r[...,3]*=1-wing; a=over(a,r)
    from hajj2 import winmask
    W0=[785.0,801.8,818.6,835.6,852.6,869.2,885.8,902.4,918.8,935,951.4,967.6]; m=winmask(W0,4.6,6.9,392.9)*(1-wing); return mix(a,src,m)
def engine(a,src):
    P=[(731.6,422.4),(745,420.2),(765,418.8),(790,419.8),(820,422.6),(850,426.4),(872,430),(884,434.6),(884,440),(884,520),(868,524),(840,529),(810,532),(785,533.6),(765,533.4),(733,531.4),(735.4,505),(736,480),(735,452),(733.4,436)]
    reg=poly(P); sat=src[...,2]-np.maximum(src[...,1]*.75+src[...,0]*.25,0); c=((sat>38)&(reg>.3)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9))); inner=poly([(740,424),(765,421),(800,422.6),(850,429),(868,433),(872,440),(872,518),(850,525),(800,530),(765,531),(740,529)]); m=np.maximum(c.astype(np.float32),(inner>.5)*1.); n,l,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8)); big=1+np.argmax(st[1:,4]); m=cv2.GaussianBlur((l==big).astype(np.float32),(0,0),1.5); m=np.clip((m-.5)*2.2+.5,0,1)
    top=np.interp(XN[0],[731,745,765,790,820,850,872,884],[422.6,420.4,419,420,422.8,426.6,430.2,434]); bot=np.interp(XN[0],[733,765,785,810,840,868,884],[531.6,533.4,533.6,532,529,524,520]); v=np.clip((YN-top[None])/(bot-top)[None],0,1)
    red=(src[...,1]<44)&(src[...,0]<62)&(src[...,2]>60)&(m>.9); col=[]
    for i in range(40): s=red&(v>=i/40)&(v<(i+1)/40)&(XN>742)&(XN<866); col.append(np.median(src[s],0) if s.sum()>30 else [np.nan]*3)
    col=np.array(col); 
    for c_ in range(3): k=~np.isnan(col[:,c_]); col[:,c_]=np.interp(np.arange(40),np.arange(40)[k],col[k,c_])
    col=cv2.GaussianBlur(col.reshape(-1,1,3).astype(np.float32),(1,9),2)[:,0]; paint=np.stack([np.interp(v,(np.arange(40)+.5)/40,col[:,c_]) for c_ in range(3)],-1).astype(np.float32)
    # studio light: a long soft reflection and the darker turn at both ends
    gl=np.exp(-((v-.16)/.045)**2)*34+np.exp(-((v-.045)/.02)**2)*30; ends=.86+.14*np.clip((XN-735)/16,0,1); ends*=1-.16*np.clip((XN-856)/26,0,1); paint=paint*ends[...,None]+gl[...,None]*np.array([.62,.6,1.],np.float32)*np.clip((XN-738)/30,0,1)[...,None]*np.clip((885-XN)/40,0,1)[...,None]
    n_=cv2.GaussianBlur(np.random.default_rng(6).normal(0,1,(HH,WW)).astype(np.float32),(0,0),.9); a=mix(a,paint+n_[...,None]*1.1,m)
    pl=f"<path d='M812.6 421.6C816.4 440 817.4 505 812.8 532' fill='none' stroke='#3d0206' stroke-width='.8' stroke-opacity='.45'/>"; r0=art(pl,'a_vp'); r0[...,3]*=m; a=over(a,r0)
    # one hibiscus, drawn as a single gold sketch
    from bunga import petalR
    cx,cy,R=799.,475.,36.; rot=-96; half=49; g='#f7cc74'; sh=[]; out=''; masks=''
    for k in range(5):
        ph=np.linspace(-half,half,150); r=R*[1,.97,1.02,.96,1][k]*petalR(np.radians(ph),np.radians(half),3*7+k); th=np.radians(rot+72*k+ph); pts=np.stack([cx+r*np.cos(th),cy+r*np.sin(th)*.98],-1); sh.append(pts)
    for k in range(5):
        o=sh[(k-1)%5]; masks+=f"<mask id='k{k}' maskUnits='userSpaceOnUse' x='700' y='400' width='220' height='150'><rect x='700' y='400' width='220' height='150' fill='#fff'/><path d='{pth([(cx,cy)]+list(o))}Z' fill='#000' stroke='#000' stroke-width='1.6'/></mask>"
        p=sh[k]; i=np.linspace(0,1,150); w=.75+1.15*np.abs(np.sin(i*np.pi*1.5+k))**1.3; s=f"<path d='{ribbon(p,w*np.interp(i,[0,.04,.96,1],[.3,1,1,.3]))}' fill='{g}'/>"
        for j,(f,l0,l1) in enumerate(((-.62,.30,.74),(-.31,.26,.86),(0,.24,.70),(.30,.26,.84),(.62,.30,.72))):
            t=np.linspace(l0,l1,24); fr=f*(1-.12*(1-t))*half; th=np.radians(rot+72*k+fr+3*np.sin(t*5+k)); rr=R*petalR(np.radians(f*half),np.radians(half),3*7+k)*t; s+=f"<path d='{ribbon(np.stack([cx+rr*np.cos(th),cy+rr*np.sin(th)*.98],-1),np.interp(t,[l0,(l0+l1)/2,l1],[.2,.95,.15]))}' fill='{g}' fill-opacity='.9'/>"
        out+=f"<g mask='url(#k{k})'>{s}</g>"
    t=np.linspace(0,1,50); ex,ey=-31.,-29.; bx=cx+ex*t+4.4*np.sin(np.pi*t); by=cy+ey*t-3.6*np.sin(np.pi*t); col_=np.stack([bx,by],-1); rng=np.random.default_rng(8)
    st_=f"<path d='{ribbon(col_,np.interp(t,[0,.3,1],[7,6.4,5]))}' fill='#8d0a17'/>"; d=''
    for j in range(20):
        i=int(rng.uniform(.46,.93)*49); sd=1 if j%2 else -1; ln=rng.uniform(3.2,6.2); q=np.array([bx[i],by[i]])+sd*ln*np.array([-.68,.73])+np.array([-.7,-.6])*rng.uniform(0,2.4); d+=f"<path d='M{bx[i]:.2f} {by[i]:.2f}L{q[0]:.2f} {q[1]:.2f}' stroke='{g}' stroke-width='.55'/><circle cx='{q[0]:.2f}' cy='{q[1]:.2f}' r='1.02' fill='#ffe2a0'/>"
    for an in (-60,-30,0,30,60): b=np.radians(223+an); q=(bx[-1]+4.6*np.cos(b),by[-1]+4.6*np.sin(b)); d+=f"<path d='M{bx[-1]:.2f} {by[-1]:.2f}L{q[0]:.2f} {q[1]:.2f}' stroke='{g}' stroke-width='.7'/><circle cx='{q[0]:.2f}' cy='{q[1]:.2f}' r='1.35' fill='#ffe2a0'/>"
    st_+=f"<path d='{ribbon(col_,np.interp(t,[0,.3,1],[3.0,2.5,1.5]))}' fill='{g}'/>"+d
    def lf(x,y,ang,L,W,bend):
        t=np.linspace(0,1,70); a_=np.radians(ang); u=np.array([np.cos(a_),np.sin(a_)]); v_=np.array([-u[1],u[0]]); mid=np.array([x,y])+np.outer(t*L,u)+np.outer(bend*L*np.sin(np.pi*t*.9),v_); w=W*np.sin(np.pi*t**.78)**.9*(1+.07*np.sin(t*np.pi*15)); A=mid+np.outer(w,v_); B=mid-np.outer(w,v_); s=''.join(f"<path d='{ribbon(E,np.interp(t,[0,.5,1],[.5,1.45,.5]))}' fill='{g}'/>" for E in (A,B))+f"<path d='{ribbon(mid,np.interp(t,[0,.2,1],[1.3,1.1,.2]))}' fill='{g}'/>"
        for j in range(1,6): i=int(j/6.4*70); k=min(69,i+9); s+=''.join(f"<path d='{ribbon(np.array([mid[i]+(E[k]-mid[i])*q for q in np.linspace(0,.8,12)]),np.linspace(.8,.15,12))}' fill='{g}' fill-opacity='.85'/>" for E in (A,B))
        return s
    allp="<mask id='kl' maskUnits='userSpaceOnUse' x='700' y='400' width='220' height='150'><rect x='700' y='400' width='220' height='150' fill='#fff'/>"+''.join(f"<path d='{pth([(cx,cy)]+list(p))}Z' fill='#000' stroke='#000' stroke-width='2.2'/>" for p in sh)+"</mask>"
    lv=f"<g mask='url(#kl)'>{lf(cx+24,cy+12,8,37,8.6,-.10)}{lf(cx+12,cy+25,31,39,8.2,-.12)}</g>"
    svg=f"<defs>{masks}{allp}</defs>{lv}{out}{st_}"; r=art(svg,'a_ve'); r[...,3]*=m; sh_=np.interp(v,[0,.1,.18,.35,.6,.85,1],[1.0,1.06,1.1,1.02,.95,.8,.62]).astype(np.float32); return over(a,r,sh_)
Lp,Rp=(-.971,1884.97),(-.306,1894.27)
SK=[(1560,338.6),(1600,341.4),(1640,345),(1676,350.6),(1700,356)]
def tail(a,src):
    lum_=lum(src); R,G,B=src[...,2],src[...,1],src[...,0]
    fin=[(1706,199),(1690,215),(np.polyval(Lp,280)+13,280),(1606,316),(1600,341.4),(1640,345.4),(1676,351.4),(1705,358),(1740,362.6),(1783.4,361.4),(1808.0,281),(1833.0,199.5)]
    body=[(1640,345.4),(1676,351.4),(1705,358),(1740,362.6),(1783.4,361.4),(1800,364.6),(1815.6,368),(1790,372.6),(1750,380.6),(1722,385.4),(1690,387.6),(1672,391.4),(1664,392),(1650,384),(1630,372)]
    low=[(1744,401.6),(1790,396),(1815,391.6),(1836,387.4),(1849.4,384.4),(1849.4,409.4),(1820,418.4),(1780,430.4),(1755,437),(1742,428)]
    F,Bd,U=poly(fin,.3),poly(body,.3),poly(low,.3)
    # old logo and old flower
    lb=1; warm=(R>B+6)|(lum_>150); bad=warm&(YN>205); bad=cv2.dilate(bad.astype(np.uint8),np.ones((7,7)))>0
    teal=lambda m,b,s:nconv(src,m,b,s)
    q=teal(F,bad,2.4); w=cv2.GaussianBlur((bad&(F>.5)).astype(np.float32),(0,0),1.6)*F; a=mix(a,q,w)
    red=(R>G+8)&(R>B-4); badb=cv2.dilate((red&(XN>1640)).astype(np.uint8),np.ones((9,9)))>0; q=nconv(src,Bd,badb|(XN<1645),3.0); a=mix(a,q,cv2.GaussianBlur((badb&(Bd>.5)).astype(np.float32),(0,0),1.6)*Bd)
    redu=cv2.dilate(((R>G-2)&(R>B-2)&(XN>1746)&(U>.3)).astype(np.uint8),np.ones((11,11)))>0; q=nconv(src,U,redu,2.6); a=mix(a,q,cv2.GaussianBlur((redu&(U>.5)).astype(np.float32),(0,0),1.6)*U)
    ring=cv2.dilate((np.maximum(U,Bd)>.3).astype(np.uint8),np.ones((9,9)))*((XN>1744)&(XN<1852)&(YN>361)); rr=cv2.GaussianBlur(((ring>0)&(a[...,2]>a[...,1]+4)&(a[...,2]>a[...,0])&(a[...,2]<205)).astype(np.float32),(0,0),.9); L_=lum(a)[...,None]*np.array([1.0,.93,.80],np.float32); a=mix(a,L_,np.clip(rr*1.6,0,1))
    # leaves round the flower, clipped to the fin and the rear body
    fx,fy,R0=1716.,326.,45.
    c1,c2,rb='#17705f','#0e5552','#5fb39a'; e1,e2,eb='#2b7d3d','#175c35','#a9cf6a'; d1,d2,db='#0f5f6b','#0a4957','#3d95a0'
    lv=[(fx+20,fy-22,-52,74,15,d1,d2,db,.10),(fx+26,fy+2,-14,72,17,c1,c2,rb,-.12),(fx+22,fy+20,22,74,15,e1,e2,eb,-.10),(fx-20,fy-24,-128,58,13,d1,d2,db,-.10),(fx-24,fy-8,-160,66,15,c1,c2,rb,.12),(fx-24,fy+16,172,70,15,e1,e2,eb,-.12),(fx-8,fy+28,140,46,12,c1,c2,rb,.12),(fx+8,fy+30,62,46,12,c1,c2,rb,-.1)]
    top="".join(leaf(*l[:3],l[3],l[4],*l[5:8],bend=l[8]) for l in lv)
    pf=lambda x,y,ang,L:''.join(leaf(x+np.cos(np.radians(ang))*L*t,y+np.sin(np.radians(ang))*L*t,ang+sd*(58-26*t),L*.46*(1-.55*t),2.5,'#2a6a37','#174a2c','#7fae52',bend=.05,n=24,ser=0,veins=2) for t in np.linspace(.08,.98,13) for sd in (-1,1))+f"<path d='M{x} {y}L{x+np.cos(np.radians(ang))*L*1.02:.1f} {y+np.sin(np.radians(ang))*L*1.02:.1f}' stroke='#86a84e' stroke-width='1.1'/>"
    lowl=leaf(1762,424,-14,82,14,d1,d2,db,bend=-.06)+leaf(1752,432,-33,66,13,c1,c2,rb,bend=.1)+pf(1748,436,-20,62)+pf(1742,430,-52,34)
    svg=f"<defs><clipPath id='u'><path d='{pth(fin)}Z'/><path d='{pth(body)}Z'/></clipPath><clipPath id='l'><path d='{pth(low)}Z'/></clipPath></defs><g clip-path='url(#u)'>{top}</g><g clip-path='url(#l)'>{lowl}</g>"
    r=art(svg,'a_vl'); r=cv2.GaussianBlur(r[...,:3]*(r[...,3:]/255),(0,0),.8),cv2.GaussianBlur(r[...,3],(0,0),.8); al=(r[1]/255)[...,None]; shade=1-.42*np.exp(-(np.hypot((XN-fx)/62,(YN-fy-6)/54)**4))[...,None]; dk=np.clip(1-.32*np.clip((YN-398)/34,0,1),0,1)[...,None]; a=a*(1-al)+np.clip(r[0]*shade*dk,0,255)
    # fin root seam
    sm=art(f"<path d='{pth(smooth([(1640,345.4),(1676,351.4),(1705,358),(1740,362.6),(1783.4,361.4)],80))}' fill='none' stroke='#062b38' stroke-width='1' stroke-opacity='.55'/>",'a_vs'); a=over(a,sm)
    # the new flower: five whole petals
    f=np.load(V2+'bunga.npy').astype(np.float32); N=f.shape[0]; k=2*1.25*R0*S/N; M=np.float32([[k,0,fx*S-N*k/2],[0,k*.97,fy*S-N*k*.97/2]]); p=f.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.GaussianBlur(p,(0,0),max(.1,.42/k)); p=cv2.warpAffine(p,M,(WW,HH),flags=cv2.INTER_AREA,borderValue=0); 
    sd=cv2.GaussianBlur(cv2.warpAffine(p[...,3],np.float32([[1,0,3*S],[0,1,4*S]]),(WW,HH)),(0,0),4*S)/255*.5*np.maximum(F,Bd); a=a*(1-sd[...,None]); al=p[...,3:]/255*np.maximum(F,Bd)[...,None]; tone=np.array([.68,.64,.95],np.float32); a=a*(1-al)+p[...,:3]*tone*np.maximum(F,Bd)[...,None]
    w=143; dx,y,gl,gr,mo=centre('salam-airlines_on-dark_mark',w,240.5,Lp_(a),Rp); dx+=2; s,h=logo('salam-airlines_on-dark_mark',dx,y,w,'v'); print('logo gaps',round(gl,1),round(gr,1),'mass',round(mo,1)); return over(a,art(s,'a_vg'))
def Lp_(a): return (Lp[0],Lp[1]+9)   # usable paint starts behind the bare-metal leading edge
def wau(a,src):
    from hajj2 import winmask
    R,G,B=src[...,2],src[...,1],src[...,0]
    # sky inside the door: the clouds on both sides carried across it
    xl,xr=1533.5,1571.0; g_=np.arange(WW,dtype=np.float32)[None].repeat(HH,0); y_=np.arange(HH,dtype=np.float32)[:,None].repeat(WW,1); ml=cv2.remap(src,2*xl*S-g_,y_,cv2.INTER_LINEAR); mr=cv2.remap(src,2*xr*S-g_,y_,cv2.INTER_LINEAR); t=np.clip((XN-xl)/(xr-xl),0,1); t=t*t*(3-2*t); q=mix(ml,mr,t)
    sk=poly([(1533,399.6),(1550,401),(1571,403.6),(1571,427.5),(1533,427.5)],.5); a=mix(a,q,sk)
    # clean red through the middle of the wings
    P=[(1524.5,366.6),(1532,368.6),(1540,372.6),(1547,376.4),(1557,378),(1566,374.8),(1584,370.8),(1584,400.1),(1566,398.6),(1550,397),(1532,395.4),(1524.5,394.6)]
    m=poly(P,.4)*np.clip((XN-1524.5)/10,0,1)*np.clip((1584-XN)/2.5,0,1); redp=(R>95)&(G<62)&(B<78); bad=~redp|((XN>1531)&(XN<1580.5)); q=nconv(src,poly([(1500,360),(1620,360),(1620,402),(1500,396)]),cv2.dilate(bad.astype(np.uint8),np.ones((3,3)))>0,3.5); a=mix(a,q,m)
    g="<linearGradient id='wg' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#ffe39a'/><stop offset='.5' stop-color='#f0b54a'/><stop offset='1' stop-color='#d9922c'/></linearGradient><linearGradient id='wr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#c41f2c'/><stop offset='1' stop-color='#8f0716'/></linearGradient>"
    s="<g fill='none' stroke='#f3cd78' stroke-width='1.05'><path d='M1530 365.8C1540 370.500 1549 377.500 1556 383.800C1562 380.400 1570 377.700 1584 376.300'/><path d='M1530 389.400C1540 389.700 1549 390.300 1556 391.500C1564 393.300 1572 394.900 1586 396.300'/></g>"
    s+="<path d='M1528 397.300C1546 398.300 1564 400.400 1587 404.200' fill='none' stroke='#fdf8ea' stroke-width='3.2'/><path d='M1528 396.300C1546 397.300 1564 399.400 1587 403.200' fill='none' stroke='#eeb44c' stroke-width='2.1'/>"
    r=art(f'<defs>{g}</defs>{s}','a_vw0'); r[...,3]*=np.clip((XN-1530)/5,0,1)*np.clip((1589-XN)/5,0,1); a=over(a,r); s=''
    # the body of the wau, one clean spindle from the crown to the crescent
    ax=np.array([1561.2,338.4]); bx=np.array([1542.6,441.0]); t=np.linspace(0,1,240); d=(bx-ax)/np.hypot(*(bx-ax)); n=np.array([-d[1],d[0]]); hw=np.interp(t,[0,.215,.345,.40,.50,.60,.655,.80,1],[0,12.4,6.2,5.8,10.2,5.4,4.4,2.6,2.3]); k=cv2.getGaussianKernel(17,4)[:,0]; hw=np.convolve(np.pad(hw,8,mode='edge'),k,'valid'); hw[0]=0
    def sp(o,t0=0,t1=1): i=(t>=t0)&(t<=t1); h=np.maximum(hw[i]+o,0); c=ax+np.outer(t[i]*np.hypot(*(bx-ax)),d); return pth(list(c+n*h[:,None])+list((c-n*h[:,None])[::-1]))+'Z'
    s+=f"<path d='{sp(1.9)}' fill='#fff8ea' stroke='#fff8ea' stroke-width='1.6' stroke-linejoin='round'/><path d='{sp(.9)}' fill='url(#wg)'/><path d='{sp(-1.5,.035)}' fill='url(#wr)'/>"
    c=lambda q:ax+d*q*np.hypot(*(bx-ax)); 
    def dia(q,h,w,f): o=c(q); return f"<path d='{pth([o-d*h,o+n*w,o+d*h,o-n*w])}Z' fill='{f}'/>"
    s+=dia(.215,12.6,7.2,'url(#wg)')+dia(.215,8.4,4.5,'#a50f1e')+dia(.215,4.6,2.3,'#ffe39a')
    def flw(q,r): o=c(q); return ''.join(f"<ellipse cx='{o[0]:.2f}' cy='{o[1]-r*.6:.2f}' rx='{r*.2:.2f}' ry='{r*.42:.2f}' fill='#ffe08c' transform='rotate({z*45} {o[0]:.2f} {o[1]:.2f})'/>" for z in range(8))+f"<circle cx='{o[0]:.2f}' cy='{o[1]:.2f}' r='{r*.3:.2f}' fill='#fff3c4'/>"
    s+=flw(.50,7.2)+''.join(dia(q,2.5,1.3,'#ffd77a') for q in (.385,.625,.685))
    s+="<rect x='1536.4' y='373.2' width='30.8' height='44.2' rx='3.2' fill='none' stroke='#fbfaf6' stroke-width='1.25' stroke-opacity='.92'/><path d='M1535 418.700H1568.600' stroke='#8d8a86' stroke-width='1.7' stroke-opacity='.9'/>"
    a=over(a,art(f"<defs>{g}</defs>{s}",'a_vw')); return a
def part(n):
    src=up(O+'visit.png'); a={'l':lettering,'e':engine,'w':wau,'t':tail}[n](src.copy(),src); np.save(V2+f'_p{n}.npy',a)
if __name__=='__main__':
    want=sys.argv[1] if len(sys.argv)>1 else 'lewt'
    P=[subprocess.Popen([sys.executable,'-c',f"import cv2;cv2.setNumThreads(1);from visit2 import *;part('{n}')"],cwd=V2) for n in want]; assert all(p.wait()==0 for p in P)
    src=up(O+'visit.png'); a=src.copy()
    for n in 'lewt': a+=np.load(V2+f'_p{n}.npy')-src
    save(a,'visit'); view(a,770,322,260,90,7,'_v1.png'); view(a,1490,325,190,125,8,'_v2.png'); view(a,1580,190,290,255,5.6,'_v3.png'); view(a,0,60,2048,600,.96,'_v0.png'); view(a,700,408,200,135,7,'_v4.png')
