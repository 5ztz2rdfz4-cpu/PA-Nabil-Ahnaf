from plan import *
import cairosvg, cv2, numpy as np
X0,Y0,X1,Y1=1480,1960,2560,2600   # crop for plan (1080x640)
def p(g,f,st='none',sw=0,op=1,ex=''):
    gs=g.geoms if hasattr(g,'geoms') else [g]; o=''
    for q in gs:
        if q.geom_type=='Polygon':
            for r in [q.exterior,*q.interiors]: o+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords)+'Z'
        else: o+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q.coords)
    return f'<path d="{o}" fill="{f}" fill-rule="evenodd" stroke="{st}" stroke-width="{sw}" opacity="{op}" stroke-linejoin="round" {ex}/>'
def solid():
    s=p(B,'#5f8a4e')
    for h in HOUS:
        s+=p(h.intersection(B),'#c98b6b'); c=h.centroid
        for k in (.8,.6,.4): s+=p(affinity.scale(h,k,k).exterior,'none','#efe6d8',2)
        for a in range(0,360,45): s+=p(LineString([c.coords[0],pol(c.coords[0],h.bounds[2]-c.x,a+22.5)]).intersection(h),'none','#efe6d8',1.6)
        s+=p(c.buffer(6),'#3f7d46')+p(c.buffer(2.4),'#2f9a9a')
    s+=p(ring(C,90,144).intersection(B),'#8fae7a')+p(CBD,'#c9ccd2')+p(LAKE,'#2e7f95')+p(ISL,'#efe7d2')+p(star(C,30,rot=22.5),'#ffffff')+p(Point(C).buffer(10),'#1f8f86')
    for a in AXIS: s+=p(a,'none','#f3efe6',7)
    s+=p(RING,'none','#f3efe6',4)
    s=s+p(AIRP,'#a9b48c')+p(APRON,'#b9bcc0')+p(TWY,'#8f9398')+p(R1,'#4c5056')+p(R2,'#4c5056')+p(TERM,'#f7f7f5')
    s+=p(TRACK,'none','#eae4d6',11)+p(TRACK,'none','#43464c',5.5)
    # roads
    for ln in ([(1790,2225),(1850,2300),(1787,2325)],): pass
    s+=p(LineString([(1787,2310),pol(C,150,180)]),'none','#f3efe6',4)+p(LineString([pol(C,150,-52),(2130,2178),(2182,2158)]),'none','#f3efe6',4)+p(LineString([pol(C,150,0),(2150,2322)]),'none','#f3efe6',5)+p(LineString([(1738,2150),(1800,2215),pol(C,150,215)]),'none','#f3efe6',4)
    return s
def svg(inner,W_=2160): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {X1-X0} {Y1-Y0}">{inner}</svg>'
def rast(inner,k=2):
    b=cairosvg.svg2png(bytestring=svg(inner).encode(),output_width=(X1-X0)*k,output_height=(Y1-Y0)*k); return cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)
if __name__=='__main__':
    S='/tmp/claude-0/s/000635512905/scratchpad/sat/L4.png'; a=cv2.imread(S)[Y0:Y1,X0:X1]; a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    r=rast(solid()).astype(np.float32); al=r[...,3:]/255; c=(a*(1-al)+r[...,:3]*al).astype(np.uint8); cv2.imwrite('plan_ref.png',c); print(c.shape)
