# Kontur huruf Archivo Expanded Black -> JSON untuk teks 3D (ExtrudeGeometry)
import json,sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.basePen import BasePen
f=TTFont(sys.argv[1]);f=instantiateVariableFont(f,{'wdth':125,'wght':900});gs=f.getGlyphSet();cm=f.getBestCmap();U=f['head'].unitsPerEm
class P(BasePen):
    def __init__(s,g):super().__init__(g);s.c=[]
    def _moveTo(s,p):s.c.append([p])
    def _lineTo(s,p):s.c[-1].append(p)
    def _qCurveToOne(s,a,b):
        p=s.c[-1][-1]
        for i in range(1,7):
            t=i/6;s.c[-1].append(((1-t)**2*p[0]+2*t*(1-t)*a[0]+t*t*b[0],(1-t)**2*p[1]+2*t*(1-t)*a[1]+t*t*b[1]))
    def _curveToOne(s,a,b,c):
        p=s.c[-1][-1]
        for i in range(1,9):
            t=i/8;s.c[-1].append(tuple((1-t)**3*p[k]+3*t*(1-t)**2*a[k]+3*t*t*(1-t)*b[k]+t**3*c[k] for k in(0,1)))
def area(c):return sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c)))/2
def inside(p,c):
    r=False
    for i in range(len(c)):
        a,b=c[i],c[i-1]
        if(a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:r=not r
    return r
O={}
for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,?!&/-+ ":
    n=cm.get(ord(ch))
    if not n:continue
    p=P(gs);gs[n].draw(p);C=[]
    for c in p.c:
        if c[0]==c[-1]:c=c[:-1]
        d=[c[0]]
        for q in c[1:]:
            if abs(q[0]-d[-1][0])+abs(q[1]-d[-1][1])>1:d.append(q)
        if len(d)>2:C.append(d)
    if C:
        sg=1 if area(max(C,key=lambda c:abs(area(c))))>0 else -1
        outs=[c for c in C if area(c)*sg>0];holes=[c for c in C if area(c)*sg<0]
    else:outs=holes=[]
    r=lambda c:[[round(x/U,4),round(y/U,4)] for x,y in c]
    O[ch]={'w':gs[n].width/U,'s':[{'p':r(o),'h':[r(h) for h in holes if inside(h[0],o)]} for o in outs]}
json.dump({'cap':f['OS/2'].sCapHeight/U,'g':O},open(sys.argv[2],'w'),separators=(',',':'))
