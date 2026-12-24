import json,re,numpy as np
from shapely.geometry import Polygon,MultiPolygon,LineString,Point,box
from shapely.ops import unary_union
from shapely import affinity
P=json.load(open('/tmp/claude-0/s/000635512905/scratchpad/logo/paths.json'))
def flat(d,n=10):
    polys=[]
    for s in [x for x in d.split('Z') if x.strip()]:
        t=re.findall(r'[MLC]|-?\d+\.?\d*',s); i=0; pts=[]; cmd=None
        while i<len(t):
            if t[i] in 'MLC': cmd=t[i]; i+=1; continue
            if cmd in 'ML': pts.append((float(t[i]),float(t[i+1]))); i+=2
            else:
                p0=np.array(pts[-1]); c=np.array(list(map(float,t[i:i+6]))).reshape(3,2); i+=6
                for u in np.linspace(0,1,n+1)[1:]:
                    pts.append(tuple((1-u)**3*p0+3*(1-u)**2*u*c[0]+3*(1-u)*u*u*c[1]+u**3*c[2]))
        polys.append(Polygon(pts).buffer(0))
    return polys
def xor(ps):
    ps=sorted(ps,key=lambda p:-p.area); r=ps[0]
    for p in ps[1:]: r=r.symmetric_difference(p)
    return r
gold=flat(P['gold'])[1:]; letter=flat(P['letter'])[1:]
S1=max(gold,key=lambda g:g.area)
g=sorted(gold,key=lambda g:-g.area)
RIB,SWO,FOOT = [x for x in g if x.bounds[0]<200 and x.bounds[1]<60][0],[x for x in g if x.bounds[2]>900][0],[x for x in g if x.bounds[2]<400][0]
A=unary_union(letter)
SALAM=[p.simplify(.35) for p in flat(P['salam'])[1:]]; SALAM=unary_union(SALAM)
def cub(p0,p1,p2,p3,n=40):
    u=np.linspace(0,1,n)[:,None]; p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    return [tuple(x) for x in ((1-u)**3*p0+3*(1-u)**2*u*p1+3*(1-u)*u*u*p2+u**3*p3)]
def d(geom,pr=2):
    out=[]
    gs=geom.geoms if hasattr(geom,'geoms') else [geom]
    for q in gs:
        if q.is_empty or q.geom_type!='Polygon': continue
        for r in [q.exterior,*q.interiors]:
            c=list(r.coords)[:-1]; out.append('M'+'L'.join(f'{x:.{pr}f} {y:.{pr}f}' for x,y in c)+'Z')
    return ''.join(out)
def clean(geom,a=25):
    gs=geom.geoms if hasattr(geom,'geoms') else [geom]
    return unary_union([q for q in gs if q.geom_type=='Polygon' and q.area>a])
