from tails import *
def nconv(a,region,bad,sig):
    """fill `bad` pixels inside region from the clean paint around them"""
    w=(region>.5)&~bad; w=w.astype(np.float32); out=np.zeros_like(a); acc=np.zeros((HH,WW),np.float32); done=np.zeros((HH,WW),np.float32)
    for s in (sig,sig*2.5,sig*6,sig*14):
        d=cv2.GaussianBlur(w,(0,0),s*S); n=cv2.GaussianBlur(a*w[...,None],(0,0),s*S)/np.maximum(d,1e-5)[...,None]; k=np.clip((d-.02)/.10,0,1)*(1-done); out+=n*k[...,None]; done+=k
    fb=np.median(a[w>.5],0)*.8; k=np.clip(done/.3,0,1)[...,None]; return out/np.maximum(done,1e-4)[...,None]*k+fb*(1-k)
def star(cx,cy,T,rot=0,k=1.0):
    p=[]
    for i in range(16): r=T/2*k*(1 if i%2==0 else .7654); t=np.pi*i/8+rot; p.append((cx+r*np.cos(t),cy+r*np.sin(t)))
    return 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in p)+'Z'
def khatam(x0,x1,y0,y1,T,rot,sw,inner=True):
    c,s=np.cos(rot),np.sin(rot); d='';e=''; cx,cy=1500.,400.; n=int(620/T)+2
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            x=cx+(i*c-j*s)*T; y=cy+(i*s+j*c)*T
            if x0-T<x<x1+T and y0-T<y<y1+T: d+=star(x,y,T,rot); e+=star(x,y,T,rot+np.pi/8,.46)
    return f"<path d='{d}' stroke-width='{sw}'/>"+(f"<path d='{e}' stroke-width='{sw*.62:.2f}'/>" if inner else '')
UP=[(1262,491),(1284,488.2),(1308.8,484.6),(1333,481),(1357.6,477),(1382,472.2),(1406,465.8),(1430.7,457.4),(1455,448),(1479.5,438.6),(1503.9,428.2),(1528.3,416.4),(1552.7,402.8),(1577,388),(1596.6,373.8),(1611,361),(1625.9,346.8),(1640.5,330.4),(1652,318),(1665.6,304.6)]
LO=[(1728.4,309.8),(1722.5,323),(1716,335),(1708,350),(1699,365.4),(1687,383.6),(1674,397),(1660,409.4),(1640.5,426.4),(1621,440.4),(1601.5,451.2),(1577,461.6),(1552.7,470),(1528.3,476.8),(1504,482.4),(1479.5,486.8),(1452,491)]
def smooth(p,n=300):
    p=np.array(p,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; from scipy.interpolate import PchipInterpolator as P; q=np.linspace(0,t[-1],n); r=np.stack([P(t,p[:,0])(q),P(t,p[:,1])(q)],-1); k=cv2.getGaussianKernel(31,6)[:,0]; e=np.pad(r,((15,15),(0,0)),mode='reflect',reflect_type='odd'); return np.stack([np.convolve(e[:,i],k,'valid') for i in (0,1)],-1)
def pth(p): return 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in p)
E_=[(1410,293),(1397,301.4),(1390,307.4),(1378,314.2),(1366,319.2),(1336,328.4),(1300,338.2),(1260,348.2),(1182,363.4),(1100,378),(1040,387.4),(1000,393),(985,395)]
A_=[(985,302.4),(1000,302),(1100,302),(1200,302),(1300,301.6),]+[(x,y+.6) for x,y in E_[1:]]
B_=[(1400,327),(1376,337.6),(1340,349.8),(1312,359.4),(1300,364),(1284,377.4),(1254,386.8),(1282.4,398.6),(1262,403.4),(1240,405),(1204,405.6),(1233.4,419.6),(1215,424),(1190,425.4),(1165,423.6),(1141,427.8),(1173.4,442.2),(1158,446.6),(1135,447),(1112,445),(1102,451.2),(1128,463.6),(1118,466.6),(1100,467.6),(1085,469.4),(1045,474.4),(1052,492),(1130,491.4),(1178,489.8),(1215,485.6),(1260,482),(1290,479.4),(1320,476),(1337,473.6),(1337,436),(1400,424)]
WIN=[1007.8,1026.6,1045.2,1062.4,1080,1097.8,1117.2,1135.4,1150.4]; WIB=[1292.8,1309.4,1326.2,1343.2,1360.6,1377.6,1393.8]
def winmask(cs,rx=5.6,ry=8.6,cy=370.0):
    m=np.zeros((HH,WW),np.float32)
    for c in cs: m=np.maximum(m,np.clip((1.12-((np.abs(XN-c)/rx)**2.6+(np.abs(YN-cy)/ry)**2.6))*4,0,1))
    return m
def tidy(src):
    # stray bits of the old lattice around the skyline
    l=lum(src).astype(np.float32); th=cv2.morphologyEx(l,cv2.MORPH_TOPHAT,np.ones((11,11))); r=np.maximum(poly([(1330,423),(1396,423),(1386,427),(1373,430.6),(1364,431.6),(1357,438),(1351,446),(1346,454),(1336,470),(1330,472)]),poly([(1345,353.6),(1376,341.6),(1402,331),(1414,331),(1414,360.5),(1410,360.5),(1400,380),(1413,384),(1411,407),(1413,424),(1399,421),(1392,416),(1384,424),(1330,424),(1330,382)]))
    m=((th>4)&(r>.5)&(winmask(WIB+[1410.4],6.6,9.6)<.05)).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5))); m[((XN-1375.4)/4.2)**2+((YN-341.6)/3.4)**2<1]=1; q=cv2.inpaint(np.clip(src,0,255).astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32); return mix(src,q,cv2.GaussianBlur(m.astype(np.float32),(0,0),.8))
def front(a,src):
    # A: clean white-to-green fade over the wing, drawn from the paint's own light profile
    col=lambda x0,x1:cv2.GaussianBlur(src[:,int(x0*S):int(x1*S)].mean(1,keepdims=True),(1,5),0)
    wt=col(996,1001).copy(); gr=col(1441,1449).copy(); gy=int(303.5*S)
    gr[:int(322*S)]=col(1480,1500)[:int(322*S)]; gr=cv2.GaussianBlur(gr,(1,13),0)
    xb=np.interp(YN,[300,303,320,340,360,395],[1180,1172,1122,1082,1052,1012]); t=1/(1+np.exp(-(XN-xb)/13)); base=wt*(1-t[...,None])+gr*t[...,None]
    grey=((src.max(2)-src.min(2))<22)&(XN>1000); wingk=poly([(x,y-1.4) for x,y in E_]+[(985,420),(1410,420)],.2)
    keep=wingk*cv2.GaussianBlur(((((src.max(2)-src.min(2))<30)&(lum(src)>95))|(lum(src)<22)).astype(np.float32),(0,0),.8)
    wm=winmask(WIN); m=poly(A_,.35)*np.clip((XN-985)/8,0,1)*(1-wm)*(1-np.clip(keep*1.6,0,1)); top=np.clip((YN-302.2)/1.6,0,1); a=mix(a,base,m*top)
    nw=1-wingk
    for c in WIN[2:]:
        sx=1343.2; M=np.float32([[1,0,(c-sx)*S],[0,1,-.9*S]]); a=mix(a,cv2.warpAffine(src,M,(WW,HH)),winmask([c],6.0,9.2,370.0)*nw)
    wm=np.maximum(wm,winmask(WIN[2:],6.0,9.2,370.0))
    # B: under the wing
    prot=(((src.max(2)-src.min(2))<26)&(lum(src)>88)).astype(np.uint8); prot=cv2.dilate(cv2.morphologyEx(prot,cv2.MORPH_OPEN,np.ones((5,5))),np.ones((3,3))); wb=winmask(WIB)
    mb=poly(B_,.3)*(1-cv2.GaussianBlur(prot.astype(np.float32),(0,0),.7))*(1-wb); yel=src[...,2]-src[...,0]; bad=(yel>-14)|((src[...,1]-src[...,2])<14)|(wb>.02)|(prot>0); bad=cv2.dilate(bad.astype(np.uint8),np.ones((3,3)))>0
    f=nconv(src,mb,bad,3.2); f=mix(f,cv2.GaussianBlur(f,(0,0),6),(mb>.5).astype(np.float32)); edge=np.clip((np.interp(YN,[405,436],[1400,1338])-XN)/18,0,1); a=mix(a,f,mb*edge)
    g="<defs><clipPath id='ca'><path d='"+pth(A_)+"Z'/></clipPath><clipPath id='cb'><path d='"+pth(B_)+"Z'/></clipPath><linearGradient id='lg' gradientUnits='userSpaceOnUse' x1='1005' y1='375' x2='1400' y2='375'><stop offset='0' stop-color='#d9ab55' stop-opacity='0'/><stop offset='.14' stop-color='#d9ab55' stop-opacity='.75'/><stop offset='.3' stop-color='#dcae58' stop-opacity='.95'/><stop offset='.66' stop-color='#d2a34d' stop-opacity='.8'/><stop offset='1' stop-color='#c99a45' stop-opacity='0'/></linearGradient></defs>"
    k=khatam(985,1405,298,495,30,np.deg2rad(-45),1.3); ra=art(g+f"<g clip-path='url(#ca)' fill='none' stroke='url(#lg)' stroke-linejoin='round'>{k}</g>",'a_fa'); rb=art(g+f"<g clip-path='url(#cb)' fill='none' stroke='url(#lg)' stroke-linejoin='round'>{k}</g>",'a_fb')
    ra[...,3]*=(m*top)*(1-wm); rb[...,3]*=mb*edge; sh=np.clip(lum(cv2.GaussianBlur(f,(0,0),6))/62,.6,1.15); a=over(a,ra); return over(a,rb,sh)
def build():
    a,L,R,_=hajj(); src=up(O+'hajj.png')
    # gold / light slivers left along the dorsal fillet
    fr=[(np.polyval(L,y)+9.2,y) for y in (236,228)][::-1]; e=[]
    n=cv2.resize(src,(2048,720),interpolation=cv2.INTER_AREA); bgc=n[285:300,1560:1640].mean((0,1))
    for y in range(238,303,3):
        xs=np.where(np.abs(n[y,1560:1780]-bgc).max(1)>30)[0]; xs=xs[xs+1560>1626+0] ; e.append((xs.min()+1560+.9,y+.5))
    reg=poly(e+[(1666,304.4),(1700,306.4),(1760,300),(1760,236)],.3); print('fillet',e[0],e[-1])
    u=a.copy(); bad=(a[...,2]-a[...,0]>-14)|(lum(a)>78)|(lum(a)<28); q=nconv(a,reg,bad,3); a=mix(a,q,reg)
    dk=np.zeros((HH,WW),np.uint8); cv2.polylines(dk,[np.round(np.array(e)*S*16).astype(np.int32)],False,255,3,cv2.LINE_AA,4); a=a*(1-.35*cv2.GaussianBlur(dk.astype(np.float32)/255,(0,0),1)[...,None])
    # rear body: clean green, whole stars instead of broken lines
    lo=smooth(LO); up_=smooth(UP); out=[(1735.6,311.2),(1727.5,327),(1718,344),(1708,361.5),(1698,378),(1688,391.4),(1668,411.4),(1648,427.6),(1628,441.2),(1605,453.8),(1580,464.6),(1560,471.8),(1535,479.4)]
    out=smooth(out); rear=[tuple(p) for p in out]+[(1541,481),(1560,477.6),(1580,474),(1600,470.4),(1640,461),(1680,450.6),(1720,440),(1760,428.6),(1800,416.6),(1850,401),(1900,385),(1947,371)]+[(1947,357),(1900,366),(1846,374.4),(1822,376.4),(1800,378),(1783,378),(1772,369),(1770,362),(1782,354.6),(1798,352),(1836,350.4),(1880,341.5),(1905,337.6),(1893,331),(1862,326.4),(1825,319.8),(1775,314.2)]
    r=np.maximum(poly(rear,.35),poly([(1529,479.6),(1550,472.6),(1556,478.4),(1532,482.8)],.3)); plate=poly([(1783,355),(1787,349),(1793,343),(1803,340.4),(1816,343),(1840,350.2),(1798,352.4)],.4)+poly([(1782,377.6),(1800,377.8),(1822,376.2),(1848,373.8),(1824,386.6),(1807,393.6),(1796,394),(1787,388)],.4)
    yel=a[...,2]-a[...,0]; bad=(yel>-14)|(plate>.05)|((a[...,1]-a[...,2])<14)|(YN>477)|(poly([(1655,345),(1690,345),(1690,408),(1655,408)])>.1); bad=cv2.dilate(bad.astype(np.uint8),np.ones((3,3)))>0; fill=nconv(a,r,bad,3.2); fill=mix(fill,cv2.GaussianBlur(fill,(0,0),7),r); a=mix(a,fill,np.clip(r,0,1))
    clip="<clipPath id='rr'><path d='"+pth(rear)+"Z'/></clipPath><clipPath id='bb'><path d='"+pth(list(up_)+list(lo))+"Z'/></clipPath>"
    # band: black silk, two pinstripes and one row-perfect star lattice that follows its slope
    mb=poly(list(up_)+list(lo),.3); belly=np.clip((YN-452)/40,0,1); base=np.array([34,29,27],np.float32)*(1-.35*belly[...,None]); sheen=np.exp(-((YN-330)/16)**2)*16+np.exp(-((YN-392)/40)**2)*7; blk=base+sheen[...,None]; a=mix(a,blk,mb)
    g="<linearGradient id='gd' gradientUnits='userSpaceOnUse' x1='1300' y1='490' x2='1700' y2='310'><stop offset='0' stop-color='#8d6426'/><stop offset='.45' stop-color='#d9a953'/><stop offset='1' stop-color='#f0cd84'/></linearGradient>"
    ang=np.deg2rad(-45)
    svg=f"<defs>{clip}{g}</defs><g clip-path='url(#bb)' fill='none' stroke='url(#gd)' stroke-linejoin='round'>{khatam(1290,1735,300,495,30,ang,1.35)}</g>"
    svg+=f"<g fill='none' stroke='url(#gd)' stroke-width='1.1'><path clip-path='url(#bb)' d='{pth(up_+np.array([2.6,2.6]))}'/><path clip-path='url(#bb)' d='{pth(lo-np.array([2.6,2.6]))}'/></g>"
    a2=over(a,art(svg,'a_band'))
    rs=f"<defs>{clip}<linearGradient id='fd' gradientUnits='userSpaceOnUse' x1='1690' y1='0' x2='1945' y2='0'><stop offset='0' stop-color='#d2a553' stop-opacity='.85'/><stop offset='.55' stop-color='#c79a48' stop-opacity='.55'/><stop offset='1' stop-color='#c79a48' stop-opacity='.35'/></linearGradient></defs><g clip-path='url(#rr)' fill='none' stroke='url(#fd)' stroke-linejoin='round'>{khatam(1535,1950,312,485,30,ang,1.2)}</g>"
    sh=np.clip(lum(cv2.GaussianBlur(fill,(0,0),6))/62,.55,1.25); st=art(rs,'a_rear'); st[...,3]*=np.clip((YN-318)/14,0,1); a2=over(a2,st,sh)
    # cabin windows that fall on the band, copied from the clean ones ahead of it
    wx,wy=1360.6,370.9
    for tx in ():
        M=np.float32([[1,0,(tx-wx)*S],[0,1,0]]); shf=cv2.warpAffine(a,M,(WW,HH)); k=((np.abs(XN-tx)/5.6)**2.6+(np.abs(YN-wy)/8.2)**2.6); a2=mix(a2,shf,np.clip((1-k)*4,0,1))
    s2=tidy(src); z=(YN>330)*(XN<1420)*(XN>1328); a2=mix(a2,s2,z.astype(np.float32)*(1-poly([(1284,490),(1382,473),(1430,458),(1430,495),(1284,495)]))); a2=front(a2,s2)
    # door frame back on top
    ring=poly([(1655.4,347),(1688.6,347),(1688.6,407.4),(1655.4,407.4)],.2)*(1-poly([(1659.4,350.6),(1685,350.6),(1685,402.2),(1659.4,402.2)],.2)); br=np.clip((lum(src)-95)/50,0,1)*((src.max(2)-src.min(2))<60); br=cv2.GaussianBlur(br.astype(np.float32),(0,0),.7); a2=mix(a2,src,ring*np.clip(br*1.5,0,1))
    dr="<rect x='1656.7' y='348.4' width='30.4' height='56.4' rx='3' fill='none' stroke='#dfe2e2' stroke-width='1.5'/><path d='M1655.6 405.6H1688.2' stroke='#9da2a4' stroke-width='1.8'/><rect x='1669.6' y='372' width='5' height='8' rx='2.4' fill='#2c3840' stroke='#c9cdcd' stroke-width='.8'/><path d='M1677.5 380.5h4.6' stroke='#e4e4df' stroke-width='1'/>"
    a2=over(a2,art(dr,'a_door')); return a2
if __name__=='__main__':
    a=build(); save(a,'hajj'); view(a,1260,290,480,220,4.1,'_h1.png'); view(a,980,280,500,230,4,'_h2.png'); view(a,1000,50,1040,560,1.9,'_h3.png')
