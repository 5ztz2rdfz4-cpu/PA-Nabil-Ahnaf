import cv2,numpy as np,onnxruntime as ort,json
S='/tmp/claude-0/s/000635512905/scratchpad/'
C={ # nose x, tail-cone end x, y top/bottom of cone end, fus top/bottom (constant part), fin: LEtop TEtop TEbot LElow
'base':dict(f='gen/row_A350-900.png',m='A350-900',tip=(1961,330,349),tb=(283,461),fin=[(1912,34),(1993,31),(1895,317),(1700,262)],wing=[(700,415),(760,383),(865,374),(1000,350),(1150,328),(1270,306),(1325,288),(1395,212),(1430,206),(1394,298),(1315,340),(1252,366),(1242,396),(1207,424),(1180,442),(1125,449),(1140,480),(690,480)],eng=(722,398,903,510),stab=[(1735,350),(1745,330),(1890,310),(2018,306),(2018,320),(1940,337),(1870,352),(1760,358)]),
'city':dict(f='gen/ok/city.png',f4='gen/v2/city_4k.png',m='city',tip=(1963,361,379),tb=(314,490),fin=[(1905,90),(1993,90),(1900,342),(1705,290)],wing=[(690,447),(750,413),(895,407),(1080,373),(1268,335),(1310,318),(1380,248),(1415,240),(1380,328),(1305,368),(1240,396),(1230,424),(1197,452),(1170,460),(1108,466),(1108,496),(680,496)],eng=(712,428,890,539),stab=[(1745,380),(1758,362),(1890,342),(2020,338),(2020,350),(1940,368),(1870,384),(1765,390)]),
'merah':dict(f='gen/ok/warisan.png',m='warisan',tip=(1977,372,388),tb=(321,489),fin=[(1933,83),(2014,81),(1914,352),(1745,287)],wing=[(735,455),(800,418),(940,419),(1180,378),(1423,335),(1470,306),(1540,248),(1602,238),(1537,334),(1462,356),(1382,389),(1335,409),(1296,446),(1252,462),(1185,480),(1190,508),(735,508)],eng=(758,440,928,548),stab=[(1782,392),(1792,372),(1920,352),(2038,348),(2038,360),(1960,376),(1890,392),(1800,400)]),
'river':dict(f='gen/ok/river.png',f4='gen/v2/river_4k.png',m='river',tip=(1933,370,386),tb=(326,492),fin=[(1858,108),(1934,105),(1855,346),(1685,275)],wing=[(700,440),(745,413),(872,416),(1100,373),(1325,330),(1350,322),(1415,260),(1468,250),(1412,336),(1332,360),(1274,389),(1230,414),(1186,450),(1110,458),(1090,500),(690,500)],eng=(717,434,895,539),stab=[(1718,392),(1730,372),(1870,352),(2014,345),(2014,356),(1920,376),(1850,392),(1740,398)]),
'hajj':dict(f='gen/ok/hajj.png',f4='gen/v2/hajj_4k.png',m='hajj',tip=(1955,354,371),tb=(298,483),fin=[(1895,72),(1974,70),(1892,328),(1745,238)],wing=[(630,470),(700,420),(905,401),(1110,361),(1318,320),(1390,294),(1440,235),(1498,224),(1453,322),(1374,350),(1284,400),(1234,430),(1165,470),(1066,478),(1062,498),(630,498)],eng=(720,424,893,540),stab=[(1765,375),(1778,355),(1890,334),(2028,324),(2028,336),(1930,358),(1850,374),(1785,382)]),
'visit':dict(f='gen/ok/visit.png',f4='gen/v2/visit_4k.png',m='visit',tip=(1884,383,399),tb=(326,496),fin=[(1788,96),(1862,93),(1783,362),(1625,275)],wing=[(690,440),(760,409),(880,413),(1039,373),(1191,332),(1448,263),(1500,238),(1525,243),(1402,318),(1274,368),(1246,391),(1176,426),(1126,455),(1064,468),(1052,502),(690,502)],eng=(712,422,880,532),stab=[(1668,392),(1680,374),(1790,358),(1970,342),(1970,354),(1860,380),(1780,392),(1690,398)]),
'palestine':dict(f='gen/ok/palestine.png',f4='gen/v2/palestine_4k.png',m='palestine',tip=(1964,384,412),tb=(310,484),fin=[(1893,72),(1964,69),(1880,350),(1700,268)],wing=[(655,440),(690,414),(800,408),(875,411),(1060,363),(1200,323),(1480,240),(1512,220),(1413,296),(1274,356),(1206,400),(1136,436),(1104,464),(1010,474),(1000,500),(645,500)],eng=(677,424,855,546),stab=[(1762,392),(1775,372),(1880,352),(2026,340),(2026,352),(1930,376),(1850,392),(1785,398)]),
'auto':dict(f='gen/ok/auto.png',f4='gen/v2/auto_4k.png',m='auto',tip=(1958,375,393),tb=(341,521),fin=[(1888,95),(1978,93),(1878,355),(1700,280)],wing=[(735,468),(780,440),(890,452),(1168,401),(1249,378),(1290,344),(1312,328),(1352,326),(1322,376),(1254,400),(1196,446),(1156,475),(1106,496),(1062,500),(1055,540),(700,540)],eng=(730,472,898,573),stab=[(1748,402),(1760,382),(1880,362),(2004,356),(2004,368),(1920,388),(1850,404),(1770,410)])}
C['hitam']=dict(C['merah'],f='gen/ok/warisan_hitam.png',m='hitam')
ses=None
def lama(a,m):
    global ses,nm
    if ses is None:
        so=ort.SessionOptions(); so.intra_op_num_threads=2; ses=ort.InferenceSession(S+'hf/dl/lama.onnx',so,providers=['CPUExecutionProvider']); nm=[i.name for i in ses.get_inputs()]
    o=ses.run(None,{nm[0]:(a[...,::-1].transpose(2,0,1)[None]/255).astype(np.float32),nm[1]:(m[None,None]>0).astype(np.float32)})[0][0].transpose(1,2,0)[...,::-1]; return o if o.max()>2 else o*255
def prof(c,m):
    b=m>110; nx=np.where(b[c['tb'][0]-40:c['tb'][1]+20].any(0))[0].min(); T,B=c['tb']; tx,ty0,ty1=c['tip']
    xs=np.arange(nx,tx+1); top=np.zeros(len(xs)); bot=np.zeros(len(xs)); a=c['fin'][2]
    fx=[]; fy=[]; gx=[]; gy=[]
    for x in range(nx,nx+330,6):
        r=np.where(b[200:c['tb'][1]+4,x])[0]+200
        fx.append(x); fy.append(max(r.min(),T))
    for x in range(nx,nx+90,5):
        r=np.where(b[200:,x])[0]+200; gx.append(x); gy.append(min(r.max(),B))
    finx=c['fin'][3][0]-40; fx+= [nx+400,finx,a[0],tx]; fy+=[T,T+5,a[1],ty0]
    gx+=[nx+190,1290]; gy+=[B,B]
    for x in range(1320,tx-6,20):
        r=np.where(b[c['tb'][0]:,x])[0]+c['tb'][0]; gx.append(x); gy.append(min(r.max(),B))
    gx.append(tx); gy.append(ty1)
    top=np.interp(xs,fx,fy); bot=np.interp(xs,gx,gy); k=np.array([.25,.5,.25]); 
    return nx,tx,xs,top+1.2,bot-1.2
def run(k):
    c=C[k]; a=cv2.imread(S+c['f']); m=cv2.imread(S+'hf/dl/m_'+c['m']+'.png',0); nx,tx,xs,top,bot=prof(c,m)
    q=cv2.imread(S+c['f4']) if 'f4' in c else cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    WW,HH=4096,512; s=(np.arange(WW)+.5)/WW; X=nx+s*(tx-nx); t=np.interp(X,xs,top); bb=np.interp(X,xs,bot); v=(np.arange(HH)+.5)/HH
    MX=np.repeat(X[None],HH,0); MY=t[None]+(bb-t)[None]*v[:,None]
    R=cv2.remap(q,(MX*2+.5).astype(np.float32),(MY*2+.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    M=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(M,[np.array(c['wing'],np.int32)],255); cv2.fillPoly(M,[np.array(c['stab'],np.int32)],255); M=cv2.dilate(M,np.ones((7,7)))
    RM=cv2.remap(M,MX.astype(np.float32),MY.astype(np.float32),cv2.INTER_LINEAR)
    # inpaint at half size with mirrored context
    r=cv2.resize(R,(2048,256),interpolation=cv2.INTER_AREA).astype(np.float32); rm=(cv2.resize(RM,(2048,256),interpolation=cv2.INTER_AREA)>20).astype(np.uint8)
    pad=lambda z:np.concatenate([z[127::-1],z,z[:127:-1]],0); P,Q=pad(r),pad(rm)
    x=0
    for x in list(range(576,1537,160))[::-1]:       # from the painted rear towards the front
        w=Q[:,x:x+512]; 
        if w.sum()==0: continue
        o=lama(P[:,x:x+512],w); fill=w.copy(); 
        if 576<x<1536: fill[:,:128]=0
        P[:,x:x+512]=np.where(fill[...,None]>0,o,P[:,x:x+512]); Q[:,x:x+512]=np.where(fill>0,0,w); e=P[128:384]; P=pad(e); Q=pad(Q[128:384])
    f=cv2.resize(P[128:384],(WW,HH),interpolation=cv2.INTER_CUBIC); al=cv2.GaussianBlur((RM>20).astype(np.float32),(0,0),2.5)[...,None]; al=np.maximum(al,(RM>20)[...,None]*1.)
    R=(R*(1-al)+f*al).clip(0,255).astype(np.uint8); cv2.imwrite(f'liv/{k}_body.png',R)
    # fin: straight leading/trailing lines
    A,Bt,D,L=[np.array(p,float) for p in c['fin']]; yb=D[1]; yt=A[1]; n=1024; tt=(np.arange(n)+.5)/n; y=yt+(yb-yt)*tt; le=A[0]+(L[0]-A[0])*(y-A[1])/(L[1]-A[1]); te=Bt[0]+(D[0]-Bt[0])*(y-Bt[1])/(D[1]-Bt[1]); u=(np.arange(n)+.5)/n
    pad_=3; X=(le+pad_)[:,None]+((te-pad_)-(le+pad_))[:,None]*u[None]; Y=np.repeat(np.maximum(y,yt+3)[:,None],n,1)
    F=cv2.remap(q,(X*2+.5).astype(np.float32),(Y*2+.5).astype(np.float32),cv2.INTER_CUBIC); cv2.imwrite(f'liv/{k}_fin.png',F)
    x0,y0,x1,y1=c['eng']; cy=(y0+y1)/2; xx=np.arange(x0,x1); rb=np.array([np.where(m[int(cy):y1+14,x]>110)[0].max() for x in xx],float); rb=np.minimum(np.polyval(np.polyfit(xx-x0,rb,3),xx-x0),(y1-y0)/2)-2
    NX=x0+(np.arange(768)+.5)/768*(x1-x0-1); rr=np.interp(NX,xx,rb); vv=(np.arange(384)+.5)/384*2-1; cv2.imwrite(f'liv/{k}_nac.png',cv2.remap(q,np.repeat((NX*2+.5)[None],384,0).astype(np.float32),((cy+rr[None]*vv[:,None])*2+.5).astype(np.float32),cv2.INTER_CUBIC))
    print(k,nx,tx,'fin asp',round((yb-yt)/((tx-nx)/65.6),2),flush=True); return dict(nx=int(nx),tx=int(tx))
if __name__=='__main__':
    import sys; [run(k) for k in (sys.argv[1:] or C)]; sys.exit()
    ks=list(C); r=[]
    for k in ks: r.append(np.hstack([cv2.resize(cv2.imread(f'liv/{k}_body.png'),(1560,170),interpolation=cv2.INTER_AREA),cv2.resize(cv2.imread(f'liv/{k}_fin.png'),(170,170),interpolation=cv2.INTER_AREA),cv2.resize(cv2.imread(f'liv/{k}_nac.png'),(270,170),interpolation=cv2.INTER_AREA)]))
    cv2.imwrite('_l.jpg',np.vstack(r))
