from type2 import *
RED="<linearGradient id='tr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ea1f35'/><stop offset='1' stop-color='#b80d22'/></linearGradient>"
GRN="<linearGradient id='tg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#12924d'/><stop offset='1' stop-color='#045a2e'/></linearGradient>"
def brush(p,w,seed=1):
    """tapered brush stroke with a dry, slightly ragged tail"""
    r=np.random.default_rng(seed); n=len(p); t=np.linspace(0,1,n); e=np.interp(t,[0,.03,.12,.7,1],[.25,.8,1,.72,.05])*w; j=np.convolve(r.normal(0,1,n+8),np.ones(9)/9,'valid')*.35; return ribbon(p,np.maximum(e+j*np.interp(t,[0,.5,1],[.3,.5,.9]),.15))
def palestine():
    src=up(O+'palestine.png'); a=erase_pal(src)
    wing=poly([(860,420),(872,416),(880,410),(900,403.6),(960,392),(1000,384.4),(1060,372.2),(1100,362.8),(1130,355),(1130,430),(860,430)],.35)
    t=np.linspace(0,1,150); X0=818
    st=''.join(f"<path d='{brush(np.stack([X0+dx+t*L,y+1.2-3.4*t-2.2*np.sin(np.pi*t)],-1),3.5,k)}' fill='{c}'/>" for k,(y,dx,L,c) in enumerate(((391.4,0,150,'#d3122a'),(396.4,3,128,'#141414'),(401.4,6,100,'#0b7a40'))))
    svg=f"<defs>{RED}{GRN}</defs><text x='690' y='368' font-family='riot' font-size='57.5' fill='url(#tr)'>FREE</text><text x='815' y='368' font-family='riot' font-size='57.5' fill='url(#tg)'>PALESTINE</text><text x='752' y='404.8' text-anchor='middle' direction='rtl' font-family='ruqaa' font-weight='700' font-size='24' fill='#141414'>فلسطين حرة</text>{st}"
    r=art(svg,'a_p'); r[...,3]*=1-wing; a=over(a,r)
    # even window row: the washed-out ones replaced by a good one
    for c in (843.4,975.6,992.2): a=mix(a,cv2.warpAffine(src,np.float32([[1,0,(c-942.6)*S],[0,1,0]]),(WW,HH)),winmask([c],6.6,9.6,380.2)*(1-wing))
    m=winmask([686,702,718.4,734.6,750.2,766.2,782.4,798.6,814.4,830.2,859.6,876.6,892.8,909.6,926,942.6,959],4.4,6.8,379.6); a=mix(a,src,m); return a
def river():
    src=up(O+'river.png'); g=lum(src); ch=src.max(2)-src.min(2); a=src.copy()
    reg=poly([(254,336),(1057,336),(1057,360),(1050,362),(860,362),(860,378),(842,380),(842,402),(742,402),(742,416),(716,422),(700,429),(684,437.5),(650,451),(254,451)],.4)
    ref=np.percentile(g[:,int(250*S):int(850*S)],80,axis=1); ref=cv2.GaussianBlur(ref.reshape(-1,1).astype(np.float32),(1,41),0); left=np.interp(XN[0],[232,300],[14,0]); bad=(g<ref-12-left[None])|(ch>24); bad=cv2.dilate(bad.astype(np.uint8),np.ones((11,11)))>0; bad|=(winmask([566.8,583.6,627.4,700.4],7.4,10.4,391)>.02)
    lim=(XN<242)|((YN>404)&(XN>np.interp(YN,[404,416,429,437,451],[850,742,698,680,646]))); q=hconv(src,bad|lim,334,454,232,1090,22,.9); a=mix(src,q,reg)
    n=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(HH,WW)).astype(np.float32),(0,0),.9); a=mix(a,a+n[...,None]*.8,reg)
    ph=up('/home/user/PA-Nabil-Ahnaf/2026-12-24_salam-city-airlines/rujukan/foto-A350-1000.png'); ph=np.roll(ph,-1*S,0); pm=poly([(677,424),(690,421.5),(712,420),(722,421.5),(716.5,430),(714,438),(711,447),(690,447),(677,447)],1.3); ok=((ch<20)&(g>150)&(pm<.05)&(XN>655)&(XN<722)&(YN>410)&(YN<455)); gain=np.median(src[ok]/np.maximum(ph[ok],1),0); print('gain',gain); a=mix(a,ph*gain,pm)
    G="<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0fa3a3'/><stop offset='.5' stop-color='#0a6f86'/><stop offset='1' stop-color='#0a3f6a'/></linearGradient>"
    k="font-family='kaushan'"; y=375.6
    svg=f"<defs>{RED}{GRN}{G}</defs><g {k}><text x='262' y='{y}' font-size='45' fill='#141414'>From The</text><text x='441' y='{y}' font-size='67' fill='url(#sea)'>River</text><text x='594' y='{y}' font-size='45' fill='#141414'>To The</text><text x='715' y='{y}' font-size='67' fill='url(#sea)'>Sea</text></g>"
    svg+=f"<g font-family='riot' font-size='40'><text x='262' y='438' fill='url(#tg)'>PALESTINE</text><text x='456' y='438' fill='#141414'>WILL BE</text><text x='602' y='438' fill='url(#tr)'>FREE</text></g>"
    t_=np.linspace(0,1,220); wv=lambda y,L,k:brush(np.stack([264+k*3+t_*L,y+1.7*np.sin(t_*np.pi*5+.6)],-1),2.9,k+5)
    svg+=''.join(f"<path d='{wv(y,L,k)}' fill='{c}'/>" for k,(y,L,c) in enumerate(((448.2,372,'#d3122a'),(452.6,330,'#141414'),(457,286,'#0b7a40'))))
    lg=open(W+'out/logo/salam-airlines_on-light.svg').read(); P=re.findall(r'<path [^>]*/>',lg); k1=178/1007.5; X=862; k2=k1*1.42
    svg+=f"<g transform='translate({X-16.5*k1} {341-435.4*k1}) scale({k1})'>{P[2]}</g><g transform='translate({X+89-518.8*k2} {368.6-582.5*k2}) scale({k2})'>{P[3]}</g><path d='M{X} {373.2}h26M{X+152} {373.2}h26' stroke='#c39455' stroke-width='1.5'/>"
    r=art(svg,'a_r'); a=over(a,r); W1=[859-17.05*k for k in range(1,35)]; W1=[c for c in W1 if not 641<c<677]+[]
    for c in W1: a=mix(a,cv2.warpAffine(src,np.float32([[1,0,(c-859)*S],[0,1,0]]),(WW,HH)),winmask([c],5.4,8.2,391.2))
    dr="<rect x='646.4' y='363.4' width='25.8' height='61.6' rx='3.4' fill='none' stroke='#8f979f' stroke-width='1' stroke-opacity='.8'/><rect x='647.4' y='364.4' width='23.8' height='59.6' rx='2.8' fill='none' stroke='#fff' stroke-width='.7' stroke-opacity='.8'/><rect x='661.4' y='385' width='5' height='9.4' rx='2.4' fill='#46525e' stroke='#a9b0b6' stroke-width='.7'/><path d='M650.8 391.500h4.600' stroke='#8a9199' stroke-width='1'/>"
    a=over(a,art(dr,'a_rd'))
    # tail logo: same emblem, redrawn sharp and exactly between the red stripe and the trailing edge
    Lq,Rq=(-1.046,1962.89+13),(-.334,1972.46); bx=poly([(1742,192),(1912,192),(1896,280),(1742,280)]); old=((lum(src)>44)|(src[...,2]-src[...,0]>18))&(bx>.5)&(XN>np.interp(YN,[190,282],[1776,1690])); old=cv2.dilate(old.astype(np.uint8),np.ones((9,9)))>0; trail=np.polyval(Rq,YN); old&=XN<trail-1.2; fin=(XN<trail-1.2)&(XN>np.polyval(Lq,YN)+2)&(YN>170)&(YN<300); q=nconv(src,fin.astype(np.float32),old,3); a=mix(a,q,cv2.GaussianBlur((old&fin).astype(np.float32),(0,0),1))
    w=146; dx,y0,gl,gr,mo=centre('salam-airlines_on-dark_mark',w,238,Lq,Rq); print('logo',round(gl,1),round(gr,1),round(mo,1)); s,h=logo('salam-airlines_on-dark_mark',dx+2,y0,w,'r'); return src,over(a,art(s,'a_rg'))
if __name__=='__main__':
    n=sys.argv[1]
    if n=='p': a=palestine(); np.save(V2+'_pf.npy',a); save(a,'palestine'); view(a,680,315,450,110,4.3,'_q1.png'); view(a,0,60,2048,600,.96,'_q0.png')
    else: src,a=river(); np.save(V2+'_rf.npy',a); save(a,'river'); view(a,240,320,620,150,3.1,'_r1.png'); view(a,630,395,140,70,8,'_c.png'); view(a,1600,60,330,300,3.6,'_c2.png'); view(a,0,60,2048,600,.96,'_r0.png')
