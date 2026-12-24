"""Salam City masterplan in L4 pixel space (3840 px, 0.32 deg; ~9.27 m/px)"""
import numpy as np, math
from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
M=9.27
# boundary (follows the estate blocks south of Labu town)
B=Polygon([(1536,1992),(1690,2024),(1800,2035),(1960,2056),(2000,2110),(2090,2090),(2180,2155),(2300,2165),(2497,2190),(2500,2320),(2487,2560),(2380,2568),(2090,2560),(2085,2525),(1716,2525),(1716,2440),(1790,2380),(1790,2225),(1545,2222)])
C=(1958,2322)          # city core / mosque
def pol(c,r,a): return (c[0]+r*math.cos(math.radians(a)),c[1]+r*math.sin(math.radians(a)))
def star(c,R,k=.7654,n=8,rot=0):
    r=R*k; return Polygon([pol(c,R if i%2==0 else r,rot+i*180/n) for i in range(2*n)])
def ring(c,r1,r2): return Point(c).buffer(r2,96).difference(Point(c).buffer(r1,96))
LAKE=star(C,90).buffer(3).buffer(-1); ISL=star(C,42)
# airport : runways 14/32, parallel to KLIA
ang=math.radians(56); u=np.array([math.cos(ang),math.sin(ang)]); v=np.array([-u[1],u[0]])   # u along runway (down-right), v to the lower-left
AC=np.array([2300,2362.])
def rect(c,L,Wd):
    c=np.array(c); return Polygon([tuple(c+u*s*L/2+v*t*Wd/2) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))])
RL=372; SEP=128
R1=rect(AC-v*SEP/2,RL,6.5); R2=rect(AC+v*SEP/2,RL,6.5)
APRON=rect(AC,250,74); TERM=unary_union([rect(AC,150,9),rect(AC-u*62,9,60),rect(AC,9,66),rect(AC+u*62,9,60)])
AIRP=rect(AC,410,190).intersection(B.buffer(-4))
TWY=unary_union([rect(AC-v*(SEP/2-13),RL-10,3),rect(AC+v*(SEP/2-13),RL-10,3)]+[rect(AC+u*s+v*t*(SEP/2-6),3,16) for s in (-175,-90,0,90,175) for t in (-1,1)])
# circuit (NW block) smooth closed loop
from scipy.interpolate import splprep,splev
tp=np.array([(1570,2052),(1650,2046),(1735,2060),(1762,2090),(1742,2118),(1690,2112),(1668,2132),(1705,2152),(1768,2150),(1776,2182),(1735,2202),(1650,2196),(1628,2166),(1604,2150),(1578,2176),(1556,2160),(1562,2110),(1552,2076)])
tp=(tp-tp.mean(0))*.74+np.array([1662,2118]);tck,_=splprep(np.vstack([tp,tp[:1]]).T,s=18,per=True); TR=np.array(splev(np.linspace(0,1,500),tck)).T
TRACK=LineString(TR)
CBD=ring(C,97,140).intersection(Polygon([C,pol(C,400,-150),pol(C,400,-90),pol(C,400,-30)])).intersection(B)
# housing "kampung" petals
H=[(1862,2108,47),(1958,2112,44),(2082,2148,43),(1765,2481,41),(1842,2487,36),(2085,2490,36),(2172,2478,48),(2446,2262,42)]
HOUS=[star((x,y),r,.80,8,22.5) for x,y,r in H if r]
AXIS=[LineString([pol(C,42,a),pol(C,150,a)]) for a in (-90,0,90,180)]
RING=Point(C).buffer(150,96).exterior
print('area km2',B.area*M*M/1e6,'runway km',RL*M/1000,'sep km',SEP*M/1000,'track km',TRACK.length*M/1000)
