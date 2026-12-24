from hajj2 import *
def spl(p,n=400): return smooth(p,n)
def belly(src,x0,x1):
    n=cv2.resize(src,(2048,720),interpolation=cv2.INTER_AREA); bg=n[575:585,1300:1700].mean((0,1)); X=np.arange(x0,x1); Y=[]
    for x in X:
        d=np.abs(n[400:560,x]-n[556:562,x].mean(0)).max(1); k=np.where(d>60)[0]; Y.append(400+k.max()+1 if len(k) else np.nan)
    Y=np.array(Y,float); g=~np.isnan(Y); Y=np.interp(X,X[g],Y[g]); from scipy.ndimage import median_filter,percentile_filter; Y=np.where(X<1330,percentile_filter(Y,22,61),median_filter(Y,17)); Y=np.where(X>1868,np.interp(X,[1868,1882,1955],[421.4,417,392.8]),Y); k=(X>=1290)&(X<=1868); t=(X-1580)/290.; w=np.ones(k.sum())
    for _ in range(6): c=np.polyfit(t[k],Y[k],6,w=w); r=np.abs(np.polyval(c,t[k])-Y[k]); w=1/(1+(r/.8)**2)
    F=np.polyval(c,t); q=np.clip((X-1290)/40.,0,1)*np.clip((1880-X)/14.,0,1); Y=Y*(1-q)+F*q; return X,cv2.GaussianBlur(Y.reshape(1,-1).astype(np.float32),(0,0),6)[0]
def build():
    src=up(O+'auto.png'); a=src.copy(); X,Y=belly(src,1040,1958); by=np.interp(XN[0],X,Y); by[:int(1040*S)]=538
    crown=np.interp(XN[0],[900,1341,1580,1600,1640,1680,1720,1770,1800,1840,1880,1945],[343.6,344.2,345.2,344.4,342.6,341,340.2,340.6,346,350.4,354,361.5]); crown=cv2.GaussianBlur(crown.reshape(1,-1).astype(np.float32),(0,0),34)[0]
    R1=[(1341.4,344.4),(1580,345.4),(1600,344.6),(1640,342.8),(1680,341.2),(1720,340.4),(1770,340.8),(1800,346.2),(1840,350.6),(1880,354.2),(1900,357),(1946,362),(1880,374),(1820,383),(1790,388.8),(1762,393.4),(1753.6,396.6),(1762,401.4),(1776,404),(1800,404.6),(1840,404.8),(1880,399.8),(1920,386.4),(1951.5,374.6)]
    R1+=[(1951.5,float(np.interp(1951.5,X,Y))+.5)]+[(x,float(np.interp(x,X,Y))+.5) for x in range(1945,1048,-5)]+[(1049.6,538),(1047,504.6),(1080,503.4),(1097,500.4),(1104,494),(1111,488),(1140,489),(1156.6,486.6),(1143,473),(1130,464.6),(1143,468.6),(1160,469.4),(1179.4,464.4),(1172,452),(1195,453.8),(1215.6,450.8),(1199,439.4),(1202,437.4),(1225,427.2),(1202,419),(1231,408.4),(1262,399.6),(1291,388.6),(1321,377.4),(1331,360)]
    R2=[(909.4,502),(930,506),(960,507.6),(990,506),(999.6,504.4),(999.6,537.4),(911,537.4),(911,535.4),(940,527),(958.6,520.2),(940,510.6),(910,499)]
    m=np.maximum(poly(R1,.3),poly(R2,.3))
    # black paint: the light profile of the untouched black nose section, stretched to every station
    y0,y1=346.,519.; col=src[int(y0*S):int(y1*S),int(284*S):int(296*S)].mean(1); col=cv2.GaussianBlur(col[None],(1,1),0)[0]; col=cv2.GaussianBlur(col.reshape(-1,1,3),(1,25),0)[:,0]
    v=np.clip((YN-crown[None])/(by-crown)[None],0,1); q=np.stack([np.interp(v,np.linspace(0,1,len(col)),col[:,c]) for c in range(3)],-1).astype(np.float32)
    n=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(HH,WW)).astype(np.float32),(0,0),.9); a=mix(a,q+n[...,None]*.9,m)
    # the stabiliser root had caught the old gold glow: back to bare metal
    st=poly([(1753,396.6),(1762,392.6),(1790,388),(1822,381.6),(1836,379.6),(1836,405),(1800,404.8),(1776,404.2),(1762,401.6)],.5)*(1-m); g=lum(a)[...,None]*np.array([1.01,1.,.985],np.float32); a=mix(a,g,st)
    # gold glow caught between the flap fairings and along the stabiliser
    yl=(src[...,2]-src[...,0]>26)&(((XN>1094)&(XN<1186)&(YN>446)&(YN<494))|((XN>1744)&(XN<1905)&(YN>364)&(YN<408))); yl=cv2.dilate(yl.astype(np.uint8),np.ones((3,3))); ym=cv2.GaussianBlur(yl.astype(np.float32),(0,0),.7)*(1-m); root=poly([(1753,396.6),(1762,392.6),(1790,388),(1822,381.6),(1836,379.6),(1836,405),(1800,404.8),(1776,404.2),(1762,401.6)]); a=mix(a,q,ym*(1-root))
    # crisp belly line against the studio backdrop
    bl=np.zeros_like(a); cols=np.arange(WW); 
    yb=np.clip(((by+9)*S).astype(int),0,HH-1); row=np.stack([a[np.clip(yb+k,0,HH-1),cols] for k in range(8)]).mean(0); row=cv2.GaussianBlur(row[None],(0,0),12)[0]; bl[:]=row[None]
    sk=np.clip((YN-by[None]-.1)*S*.7,0,1)*np.clip((by[None]+6-YN)*.5,0,1)*np.clip((XN-1330)/12,0,1)*(XN<1950.5); a=mix(a,bl,sk.astype(np.float32))
    pt=(poly([(1834,400.6),(1847,399.4),(1849,402.4),(1838,405.2),(1834,405)])>.3).astype(np.uint8); a=mix(a,cv2.inpaint(np.clip(a,0,255).astype(np.uint8),pt,4,cv2.INPAINT_TELEA).astype(np.float32),cv2.GaussianBlur(pt.astype(np.float32),(0,0),.6))
    # one road: the S on the tail runs on, under the stabiliser and forward along the belly line
    TL=[(1799,338),(1808,346),(1810.4,356),(1807.6,367),(1798,381),(1784,393),(1768,404.6)]; U=[(1768,404.6),(1740,413.6),(1700,421.6),(1640,430),(1560,438.4),(1470,445.4),(1380,451.4),(1290,457),(1210,462),(1130,467.4),(1040,474),(900,484)]
    TR=[(1882,336),(1883.4,347),(1881.6,360),(1874,376),(1860,391),(1842,404),(1838,406)]; Lw=[(1838,406),(1802,423.6),(1754,440.4),(1692,455),(1620,467.6),(1540,478.8),(1450,488.4),(1350,496.8),(1250,504.4),(1150,511.8),(1050,518.6),(900,527)]
    up_=spl(TL+U[1:],700); lo=spl(TR+Lw[1:],700); clip="<clipPath id='rg'><path d='"+pth(R1)+"Z'/><rect x='1094' y='446' width='92' height='48'/><path d='"+pth(R2)+"Z'/></clipPath>"
    c=(up_+lo)/2; band=pth(list(up_)+list(lo)[::-1])+'Z'
    # dashes grow with the road as it nears the viewer
    t=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; w=np.hypot(*(up_-lo).T); d=''; s=t[np.argmin(np.abs(c[:,0]-1788)+1e3*(c[:,1]<404))]
    while s<t[-1]-10:
        k=np.interp(s,t,w)/46; ln=30*k; q1=np.linspace(s,s+ln,8); p=np.stack([np.interp(q1,t,c[:,0]),np.interp(q1,t,c[:,1])],-1); d+=f"<path d='{pth(p)}' stroke-width='{3.5*k:.2f}'/>"; s+=ln+22*k
    e=lambda p,o:pth(p+np.array([0,o]))
    svg=f"<defs>{clip}<linearGradient id='rd' gradientUnits='userSpaceOnUse' x1='1880' y1='340' x2='1100' y2='520'><stop offset='0' stop-color='#cfa04a'/><stop offset='.2' stop-color='#e0b665'/><stop offset='.6' stop-color='#d3a24c'/><stop offset='1' stop-color='#bb8a35'/></linearGradient><linearGradient id='pn' gradientUnits='userSpaceOnUse' x1='1700' y1='0' x2='1520' y2='0'><stop offset='0' stop-color='#d3a24c' stop-opacity='0'/><stop offset='1' stop-color='#d3a24c'/></linearGradient></defs><g clip-path='url(#rg)'><path d='{band}' fill='url(#rd)'/><g fill='none' stroke='#fffdf6' stroke-linecap='butt'>{d}</g><path d='{pth(up_[150:]-np.array([0,4.6]))}' fill='none' stroke='url(#pn)' stroke-width='1.3'/><path d='{pth(lo[150:]+np.array([0,4.6]))}' fill='none' stroke='url(#pn)' stroke-width='1.3'/></g>"
    r=art(svg,'a_road'); r[...,3]*=np.maximum(m,ym*(1-root)); sh=np.interp(v,[0,.12,.3,.55,.75,.9,1],[1.02,1.1,1.03,1.0,.92,.74,.5]).astype(np.float32); a=over(a,r,sh)
    # windows and door
    W0=[1251.5,1267.6,1284.5,1301.3,1318,1334.4,1350.4,1367.2,1382.6,1397.6,1412.4,1427,1441.8,1456.6,1472.4,1487.8,1503.2,1518.8,1535,1550.4]
    for x in W0: M=np.float32([[1,0,(x-1059.4)*S],[0,1,1.4*S]]); a=mix(a,cv2.warpAffine(src,M,(WW,HH)),winmask([x],4.9,7.2,411.8))
    M=np.float32([[1,0,(1235.6-1059.4)*S],[0,1,1.4*S]]); a=mix(a,cv2.warpAffine(src,M,(WW,HH)),winmask([1235.6],4.9,7.2,411.8)*poly(R1))
    dr="<rect x='1570.2' y='381.4' width='36' height='67.4' rx='3.4' fill='none' stroke='#e3e4e2' stroke-width='1.7'/><path d='M1568.4 449.6H1608' stroke='#9a958b' stroke-width='2.4'/><rect x='1593.8' y='406' width='6' height='10.4' rx='2.8' fill='#30383f' stroke='#cfd2d1' stroke-width='.9'/><path d='M1577.6 412.6h5.4' stroke='#d9d9d4' stroke-width='1.1'/>"
    return over(a,art(dr,'a_adoor'))
if __name__=='__main__':
    a=build(); save(a,'auto'); view(a,1050,330,480,220,4.1,'_a1.png'); view(a,1480,310,480,200,4.1,'_a2.png'); view(a,0,60,2048,600,.98,'_a3.png')
