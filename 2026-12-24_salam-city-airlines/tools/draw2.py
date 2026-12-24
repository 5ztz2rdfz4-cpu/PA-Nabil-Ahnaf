from plan2 import *
X0,Y0,X1,Y1=1480,1960,2560,2600
def p(g,f,st='none',sw=0,op=1,ex=''):
    if g.is_empty: return ''
    gs=g.geoms if hasattr(g,'geoms') else [g]; o=''
    for q in gs:
        if q.geom_type=='Polygon':
            for r in [q.exterior,*q.interiors]: o+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in r.coords)+'Z'
        elif q.geom_type in('LineString','LinearRing'): o+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in q.coords)
    return f'<path d="{o}" fill="{f}" fill-rule="evenodd" stroke="{st}" stroke-width="{sw}" opacity="{op}" stroke-linejoin="round" {ex}/>'
rng=np.random.default_rng(7)
ROOF=['#b5644a','#a9583f','#c0745a','#9c5a48','#b98267','#8f6a5a']
def rows(poly,a,wv,pitch=7.0,seg=20):
    """streets + terrace strips following a gently warped grid"""
    c=poly.centroid; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); W=lambda s,t:(c.x+s*ca-(t+wv*90*math.sin(s/38))*sa, c.y+s*sa+(t+wv*90*math.sin(s/38))*ca)
    s=p(poly,'#7f9b66'); inn=poly.buffer(-2.2); st='';ro=''
    park=[Point(W(rng.uniform(-60,60),rng.uniform(-40,40))).buffer(rng.uniform(6,9)) for _ in range(5)]; parks=unary_union(park).intersection(inn); keep=inn.difference(parks.buffer(1.5))
    for i,t in enumerate(np.arange(-130,130,pitch)):
        L=LineString([W(x,t) for x in np.arange(-150,150,4)]).intersection(keep); st+=p(L,'none','#a7a9a8',1.5)
        for k in(-1,1):
            for x in np.arange(-150,150,seg):
                g=LineString([W(x+2+q*(seg-4),t+k*2.35) for q in (0,.33,.66,1)]); g=g.intersection(keep)
                if g.length>4: ro+=p(g,'none',ROOF[rng.integers(6)],2.1)
    for x in np.arange(-150,150,seg): st+=p(LineString([W(x,t) for t in np.arange(-130,130,4)]).intersection(keep),'none','#b9b9b4',1.6 if (round(x/seg)%3) else 2.4)
    for q in park:
        q=q.intersection(inn)
        if q.area>60: st+=p(q,'#4f8a45')
    m=min((q for q in park if q.intersection(inn).area>90),key=lambda q:q.distance(c),default=None)
    if m: st+=p(m.centroid.buffer(3.2),'#efe9da')+p(m.centroid.buffer(1.5),'#2b8f8c')
    return s+ro+st
def grid(poly,a,bw,bh,road,cols,frac=(.35,.8),bg='#c4c7c6',sh=0):
    c=poly.centroid; s=p(poly,bg); R=lambda g:affinity.translate(affinity.rotate(g,a,origin=(0,0)),c.x,c.y)
    for x in np.arange(-150,150,bw+road):
        for y in np.arange(-150,150,bh+road):
            b=R(box(x,y,x+bw,y+bh)).intersection(poly.buffer(-1.4))
            if b.area<bw*bh*.35: continue
            if rng.random()<.12: s+=p(b,'#5f9450'); continue
            s+=p(b,'#9fb48b' if rng.random()<.3 else '#b9c0b0')
            for (fx,fy) in ((.27,.27),(.73,.27),(.27,.73),(.73,.73)):
                if rng.random()<.12: continue
                w=bw*rng.uniform(.26,.42); h=bh*rng.uniform(.26,.42); g=R(box(x+bw*fx-w/2,y+bh*fy-h/2,x+bw*fx+w/2,y+bh*fy+h/2)).intersection(poly.buffer(-1))
                if sh: s+=p(affinity.translate(g,sh*rng.uniform(.4,1),sh*rng.uniform(.4,1)*.8),'#4a5550',op=.7)
                s+=p(g,cols[rng.integers(len(cols))])
    return s
def solid():
    s=p(B,'#3f7443')
    s+=p(LAKE.buffer(9).intersection(B),'#7fa869')
    for h,a,w in HOUS: s+=rows(h,a,w)
    s+=grid(FLAT[0],0,16,13,3,['#d8d2c4','#c9b8a4','#b9a392'],sh=2)
    s+=grid(CBD,0,17,15,3.4,['#dfe5ea','#9fb4c4','#7f97aa','#eef0ef','#c9d3d9'],sh=5)
    s+=grid(IND,-14,24,15,3.6,['#f3f4f4','#e3e7ea','#cfd8dd'],bg='#b4b8b2',sh=1)
    s+=grid(ACITY,-34,18,15,3.6,['#f1efe9','#dfe3e6','#b7c5cf'],bg='#bfc3bf',sh=2)
    s+=p(SPORT,'#86a86d')+p(affinity.scale(Point(1762,2170).buffer(1),13,17),'#eceeef')+p(affinity.scale(Point(1762,2170).buffer(1),7,11),'#4f9a45')+p(box(1741,2190,1754,2206),'#c9ccca')+p(box(1772,2192,1782,2206),'#4f9a9a')
    # administrative precinct : symmetric along the boulevard
    s+=p(ADM,'#93b07b')
    for y,w in ((2134,15),(2153,14)):
        x=np.interp(y,*np.array(BLVD.coords).T[::-1]); 
        for k in(-1,1):
            g=box(-w/2,-5,w/2,5).difference(box(-w/2+3,-2.2,w/2-3,2.2)); g=affinity.translate(g,x+k*(w/2+7),y); s+=p(affinity.translate(g,1.4,1.2),'#4a5550',op=.6)+p(g,'#ece4d2')+p(affinity.translate(box(-2,-1.6,2,1.6),x+k*(w/2+7),y-5),'#8a5a3c')
    g=affinity.translate(box(-20,-6,20,6).union(Point(0,0).buffer(9)),1898,2124); 
    # dakwah centre : arcaded quads + small mosque + madinatul-ilm library ; university
    for Z,a in ((DAK,2),(UNI,3)):
        s+=p(Z,'#8fae76'); c=Z.centroid
        for dx in(-28,-9,10,29):
            for dy in(-14,13):
                g=box(-7.4,-6.4,7.4,6.4); g=affinity.translate(affinity.rotate(g.difference(box(-4,-3.2,4,3.2)),a),c.x+dx,c.y+dy)
                if Z.contains(g): s+=p(affinity.translate(g,1.2,1),'#4a5550',op=.55)+p(g,'#efe6d0' if Z is DAK else '#c98d6a')
        if Z is DAK: s+=p(Point(c.x,c.y).buffer(5.4),'#ffffff')+p(Point(c.x,c.y).buffer(2.8),'#2b8f8c')
    # lake + mosque peninsula
    s+=p(LAKE,'#2b6f7c')+p(ISL,'#a9c08f')
    oct8=lambda r,rot=0:Polygon([(C[0]+r*(1 if i%2==0 else .78)*math.cos(math.radians(rot+i*22.5)),C[1]+r*(1 if i%2==0 else .78)*math.sin(math.radians(rot+i*22.5))) for i in range(16)])
    s+=p(oct8(22),'#f1ead8')+p(affinity.translate(box(-10,-10,10,10),*C),'#ffffff')+p(Point(C).buffer(6.6),'#2b8f8c')
    for dx in(-11,11):
        for dy in(-11,11): s+=p(Point(C[0]+dx,C[1]+dy).buffer(1.5),'#ffffff')
    # dataran merdeka + balai perbarisan
    s+=p(DAT,'#e9dfc8')
    for k in (.72,.42): s+=p(affinity.scale(DAT,k,k),'none','#c9a56a',.9)
    s+=p(Point(1912,2198).buffer(3.2),'#b3302c')+p(affinity.translate(BALAI,2,1.6),'#4a5550',op=.6)+p(BALAI,'#f6efe0')+p(affinity.scale(BALAI,.45,.96),'#b8863b')
    # salam central
    s+=p(CEN,'#b9bcb8')+p(affinity.translate(box(1805,2241,1846,2257),1.8,1.6),'#4a5550',op=.6)+p(box(1805,2241,1846,2257),'#f7f6f1')+p(box(1805,2247.6,1846,2250.4),'#c79a48')+''.join(p(affinity.rotate(box(x,2261,x+2.2,2270),20),'#eceeee') for x in range(1806,1846,4))
    # airport
    s+=p(AIRP,'#9fae7e')+p(APRON,'#b9bcc0')+p(TWY,'#8f9398')+p(R1,'#43464c')+p(R2,'#43464c')+p(TERM,'#f7f7f5')
    for g in MRO+CARGO: s+=p(g.buffer(3),'#b4b8ba')+p(g,'#eef1f3')
    for g in (SPK,SPN): s+=p(g,'#7fae62')
    for g in SPD: s+=p(affinity.translate(g,1.2,1),'#4a5550',op=.6)+p(g,'#f4ead2')
    for g in SPC: s+=p(g,'#a9adae')
    # circuit
    s+=p(TRACK.buffer(16).intersection(B),'#6f9a5a')+p(TRACK,'none','#eae4d6',9)+p(TRACK,'none','#43464c',4.6)+p(affinity.translate(affinity.rotate(box(-30,-2.6,30,2.6),3.5),1640,2050.5),'#f3f3f0')
    # roads
    for r in XR: s+=p(r.intersection(B.buffer(2)),'none','#dcdad2',3.6)
    s+=p(BLVD,'none','#5f9450',9)+p(BLVD,'none','#e7e3d8',6.4)+p(BLVD,'none','#5f9450',1.4)
    s+=p(EXP.intersection(B.buffer(60)),'none','#d9d8d4',6)+p(EXP.intersection(B.buffer(60)),'none','#6b7a62',.9)
    for q in ((1792,2112),(1792,2292)): s+=p(Point(q).buffer(9),'none','#d9d8d4',2.4)
    for r in (L1,L2): s+=p(affinity.translate(r,.9,1),'none','#4a5550',1.3,.5)+p(r,'none','#f4f4f1',1.5)
    for k,L in (('L1',L1),('L2',L2)):
        for n,q in STN[k][(1 if k=='L1' else 0):]:
            t=L.project(Point(q)); a,b=L.interpolate(t-1),L.interpolate(t+1); th=math.degrees(math.atan2(b.y-a.y,b.x-a.x)); g=affinity.translate(affinity.rotate(box(-6,-2.2,6,2.2),th),L.interpolate(t).x,L.interpolate(t).y); s+=p(affinity.translate(g,1.2,1),'#4a5550',op=.6)+p(g,'#ffffff')
    return s
def svg(inner): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {X1-X0} {Y1-Y0}">{inner}</svg>'
def rast(inner,k=2):
    b=cairosvg.svg2png(bytestring=svg(inner).encode(),output_width=(X1-X0)*k,output_height=(Y1-Y0)*k); return cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)
def base(k=2):
    a=np.load('/tmp/claude-0/s/000635512905/scratchpad/sat/P4.npy')[Y0:Y1,X0:X1]; return cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
if __name__=='__main__':
    r=rast(solid()).astype(np.float32); al=r[...,3:]/255; c=(base()*(1-al)+r[...,:3]*al).astype(np.uint8); cv2.imwrite('plan_ref2.png',c)
    H=unary_union([h for h,_,_ in HOUS]+FLAT); tot=km(B); cov=unary_union([H,CBD,ADM,DAK,UNI,IND,AIRP,LAKE])
    for n,g in dict(boundary=B,housing=H,cbd=CBD,admin=ADM,dakwah=DAK,uni=UNI,industry=IND,airportcity=ACITY,sport=SPORT,airport=AIRP,lake=LAKE.difference(ISL),mosque=ISL,circuit=TRACK.convex_hull.buffer(12),overlap_out=cov.difference(B)).items(): print(f'{n:12s}{km(g):6.2f} km2')
    print('track km',TRACK.length*M/1e3,'runway',RL*M/1e3)
