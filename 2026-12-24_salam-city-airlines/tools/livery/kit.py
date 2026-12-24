import cv2,numpy as np,subprocess,re
W='/tmp/claude-0/s/000635512905/scratchpad/'; O=W+'gen/ok/'; V2=W+'gen/v2/'; S=2; HH,WW=720*S,2048*S
def up(p): return cv2.resize(cv2.imread(p),(WW,HH),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
def poly(pts,feather=0.0):
    m=np.zeros((HH,WW),np.float32); cv2.fillPoly(m,[np.round(np.array(pts,np.float64)*S*16).astype(np.int32)],1.,cv2.LINE_AA,4); m=np.zeros((HH,WW),np.uint8) if 0 else m
    m8=np.zeros((HH,WW),np.uint8); cv2.fillPoly(m8,[np.round(np.array(pts,np.float64)*S*16).astype(np.int32)],255,cv2.LINE_AA,4); m=m8.astype(np.float32)/255
    return cv2.GaussianBlur(m,(0,0),feather*S) if feather else m
def mix(a,b,m): return a*(1-m[...,None])+b*m[...,None]
def edges(a,y0,y1,x0=1400,x1=2046,thr=26):
    """silhouette of the fin per native row: x of leading and trailing edge, as lines x=p*y+q"""
    n=cv2.resize(a,(2048,720),interpolation=cv2.INTER_AREA); d=np.abs(n-cv2.GaussianBlur(n[:,1300:1500].mean(1,keepdims=True),(1,31),0)).max(2); L=[];R=[];Y=[]
    for y in range(y0,y1):
        xs=np.where(d[y,x0:x1]>thr)[0]+x0
        if len(xs)>20: Y.append(y);L.append(xs.min());R.append(xs.max()+1)
    f=lambda v:np.polyfit(Y,v,1); 
    def rob(v):
        v=np.array(v,float);Yy=np.array(Y,float);k=np.ones(len(v),bool)
        for _ in range(4): p=np.polyfit(Yy[k],v[k],1); r=np.abs(np.polyval(p,Yy)-v); k=r<max(1.0,2*np.median(r))
        return p
    return rob(L),rob(R)
YY,XX=np.mgrid[0:HH,0:WW].astype(np.float32); XN=(XX+.5)/S; YN=(YY+.5)/S
def surf(a,region,good,basis,seed=0,noise=.7):
    """repaint a region with a smooth surface fitted to its clean paint"""
    sel=(region>.6)&good; ys,xs=np.where(sel); k=np.random.default_rng(seed).choice(len(ys),min(40000,len(ys)),replace=False); X=basis(XN[ys[k],xs[k]],YN[ys[k],xs[k]]); out=np.zeros_like(a); rs,cs=np.where(region>0); A=basis(XN[rs,cs],YN[rs,cs])
    for c in range(3):
        v=a[ys[k],xs[k],c]; w=np.ones(len(v))
        for _ in range(5): co=np.linalg.lstsq(X*w[:,None],v*w,rcond=None)[0]; r=np.abs(X@co-v); w=1/(1+(r/5)**2)
        out[rs,cs,c]=A@co
    n=cv2.GaussianBlur(np.random.default_rng(seed+1).normal(0,1,(HH,WW)).astype(np.float32),(0,0),.9); return np.clip(out+n[...,None]*noise*1.6,0,255)
def art(svg,name):
    """render SVG drawn in native 2048x720 coordinates → premultiplied-safe BGRA at working scale"""
    open(V2+name+'.html','w').write(f"<!doctype html><meta charset=utf8><style>{FONTS}html,body{{margin:0;background:transparent}}svg{{display:block}}</style><svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width=2048 height=720 viewBox='0 0 2048 720'>{svg}</svg>")
    subprocess.run(['node',V2+'shot.js',V2+name+'.html',V2+name+'.png','2048','720',str(S),'t'],check=True); return cv2.imread(V2+name+'.png',-1).astype(np.float32)
def over(a,r,shade=None,op=1.0):
    al=r[...,3:]/255*op; c=r[...,:3]
    if shade is not None: c=np.clip(c*shade[...,None],0,255)
    return a*(1-al)+c*al
import glob
FF={'riot':'protest-riot','rev':'protest-revolution','strike':'protest-strike','kaushan':'kaushan-script','pacifico':'pacifico','lobster':'lobster','knewave':'knewave'}
FONTS=''.join(f"@font-face{{font-family:'{k}';src:url(file://{glob.glob(W+'npm2/'+v+'/package/files/*latin-400-normal.woff2')[0]})}}" for k,v in FF.items())
for k,v in {'ruqaa':'aref-ruqaa','rakkas-ar':'rakkas','lalezar-ar':'lalezar'}.items(): FONTS+=f"@font-face{{font-family:'{k}';src:url(file://{sorted(glob.glob(W+'npm2/'+v+'/package/files/*arabic-*00-normal.woff2'))[-1]})}}"
def logo(name,x,y,w,pre=''):
    s=open(W+f'out/logo/{name}.svg').read(); vb=[float(q) for q in re.search(r'viewBox="([^"]+)"',s).group(1).split()]; body=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',s,flags=re.S)
    body=re.sub(r'id="([^"]+)"',lambda m:f'id="{pre}{m.group(1)}"',body); body=re.sub(r'url\(#([^)]+)\)',lambda m:f'url(#{pre}{m.group(1)})',body); return f"<svg x='{x}' y='{y}' width='{w}' height='{w*vb[3]/vb[2]}' viewBox='{' '.join(map(str,vb))}' overflow='visible'>{body}</svg>",w*vb[3]/vb[2]
def logomask(name,w):
    """alpha of a logo at native px width w, x4"""
    import cairosvg; b=cairosvg.svg2png(url=W+f'out/logo/{name}.svg',output_width=int(w*4)); return cv2.imdecode(np.frombuffer(b,np.uint8),-1)[...,3]
def centre(name,w,yc,Lp,Rp):
    """x,y so the logo's INK sits exactly midway between leading and trailing edge: the smallest gap on the left equals the smallest gap on the right"""
    m=logomask(name,w)>90; ys,xs=np.where(m); h=(ys.max()-ys.min()+1)/4; y=yc-(ys.max()+ys.min()+1)/8; r=np.unique(ys); gl=[];gr=[]
    for q in r: k=xs[ys==q]; yy=y+q/4; gl.append(k.min()/4-np.polyval(Lp,yy)); gr.append(np.polyval(Rp,yy)-(k.max()+1)/4)
    dx=(min(gr)-min(gl))/2; mass=xs.mean()/4+dx; ym=y+ys.mean()/4; return dx,y,min(gl)+dx,min(gr)-dx,mass-(np.polyval(Lp,ym)+np.polyval(Rp,ym))/2
def save(a,n):
    b=np.clip(a+.5,0,255).astype(np.uint8); cv2.imwrite(V2+n+'_4k.png',b); cv2.imwrite(V2+n+'.png',cv2.resize(b,(2048,720),interpolation=cv2.INTER_AREA))
def view(a,x,y,w,h,s,p): b=np.clip(a[int(y*S):int((y+h)*S),int(x*S):int((x+w)*S)],0,255).astype(np.uint8); cv2.imwrite(V2+p,cv2.resize(b,None,fx=s/S,fy=s/S,interpolation=cv2.INTER_CUBIC if s>S else cv2.INTER_AREA))
def grid(a,x,y,w,h,s,p,st=20):
    view(a,x,y,w,h,s,p); i=cv2.imread(V2+p)
    for g in range((x//st+1)*st,x+w,st): cv2.line(i,(int((g-x)*s),0),(int((g-x)*s),i.shape[0]),(200,200,200) if g%100 else (0,0,255),1); cv2.putText(i,str(g),(int((g-x)*s)+2,10),0,.38,(0,0,255),1)
    for g in range((y//st+1)*st,y+h,st): cv2.line(i,(0,int((g-y)*s)),(i.shape[1],int((g-y)*s)),(200,200,200) if g%100 else (0,0,255),1); cv2.putText(i,str(g),(2,int((g-y)*s)-2),0,.38,(0,0,255),1)
    cv2.imwrite(V2+p,i)
