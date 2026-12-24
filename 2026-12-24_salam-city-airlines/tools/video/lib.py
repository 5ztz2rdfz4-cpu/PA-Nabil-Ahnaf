import re
import cv2,numpy as np,math,sys,functools,subprocess,os
from PIL import Image,ImageDraw,ImageFont
W='/tmp/claude-0/s/000635512905/scratchpad/'; V=W+'vid/'; FPS=24; FW,FH=1920,1080
cv2.setNumThreads(1)
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def seg(t,a,b): return clamp((t-a)/(b-a)) if b>a else float(t>=a)
def io(x): return x*x*x*(x*(6*x-15)+10)          # smootherstep
def outc(x): return 1-(1-x)**3
def inc(x): return x**3
def back(x,s=1.6): x-=1; return 1+(s+1)*x**3+s*x*x
def lerp(a,b,k): return a+(b-a)*k
@functools.lru_cache(512)
def font(wt,size): return ImageFont.truetype(W+f'fonts/Montserrat-{wt}.ttf',size)
def cap(s):
    # every on-screen word starts with a capital; units stay as they are
    return ' '.join(w if re.fullmatch(r'(km|m)²?[,.]?',w) else re.sub(r'(^|(?<=[-(·]))([a-z])(?=[A-Za-z]|$)',lambda q:q.group(2).upper(),w) for w in s.split(' '))
@functools.lru_cache(1024)
def text(s,wt,size,col=(255,255,255),track=0.0,shadow=0):
    """RGBA float premultiplied-ready (BGR order) image of a line of text; origin = (pad, baseline box)"""
    s=cap(s); f=font(wt,size); tr=track*size; xs=[]; x=0
    for i,c in enumerate(s): xs.append(x); x+=f.getlength(s[i:i+2])-f.getlength(s[i+1:i+2])+tr if i+1<len(s) else f.getlength(c)
    pad=24; w=int(x)+2*pad+2; h=int(size*1.36)+2*pad
    m=Image.new('L',(w*2,h*2),0); d=ImageDraw.Draw(m); f2=font(wt,size*2)
    for c,q in zip(s,xs): d.text(((pad+q)*2,pad*2),c,font=f2,fill=255)
    a=cv2.resize(np.array(m),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    out=np.zeros((h,w,4),np.float32); out[...,:3]=np.array(col[::-1],np.float32); out[...,3]=a
    if shadow:
        sh=cv2.GaussianBlur(a,(0,0),shadow)*.75; al=a+sh*(1-a); out[...,:3]=out[...,:3]*(a/np.maximum(al,1e-4))[...,None]; out[...,3]=al
    return out
def tw(s,wt,size,track=0.0): return text(s,wt,size,track=track).shape[1]-50
def put(fr,im,x,y,op=1.0,clip=None):
    """alpha-over RGBA (straight) at int pos; clip=(x0f,x1f) horizontal reveal fraction"""
    if op<=0.003: return fr
    h,w=im.shape[:2]; xi,yi=int(math.floor(x)),int(math.floor(y)); fx,fy=x-xi,y-yi
    if fx or fy: im=cv2.warpAffine(im,np.float32([[1,0,fx],[0,1,fy]]),(w+1,h+1),flags=cv2.INTER_LINEAR); h,w=im.shape[:2]
    x0,y0,x1,y1=max(xi,0),max(yi,0),min(xi+w,fr.shape[1]),min(yi+h,fr.shape[0])
    if x1<=x0 or y1<=y0: return fr
    p=im[y0-yi:y1-yi,x0-xi:x1-xi]; a=p[...,3:]*op
    if clip is not None:
        g=np.clip((clip*(w+60)-(np.arange(x0-xi,x1-xi)))/60,0,1).astype(np.float32); a=a*g[None,:,None]
    r=fr[y0:y1,x0:x1]; r*=(1-a); r+=p[...,:3]*a; return fr
def star(cx,cy,r,rot=0,n=8,inner=.765): # khatam
    return np.array([(cx+(r if i%2==0 else r*inner)*math.cos(math.radians(rot)+i*math.pi/n),cy+(r if i%2==0 else r*inner)*math.sin(math.radians(rot)+i*math.pi/n)) for i in range(2*n)],np.float32)
def poly(mask,pts,val=1.0): cv2.fillPoly(mask,[np.round(pts*16).astype(np.int32)],val,cv2.LINE_AA,4)
def line(mask,pts,th,val=1.0,closed=False): cv2.polylines(mask,[np.round(np.asarray(pts)*16).astype(np.int32)],closed,val,th,cv2.LINE_AA,4)
def over(fr,mask,col,op=1.0):
    a=(mask*op)[...,None]; fr*=(1-a); fr+=np.array(col[::-1],np.float32)*a; return fr
GOLD=(214,164,76); GOLD2=(242,206,132); CREAM=(249,245,234); GREEN=(15,67,53); NAVY=(16,31,69)
@functools.lru_cache(8)
def grad(side='bottom',h=420,op=.72):
    g=np.zeros((FH,FW),np.float32); g[FH-h:]=np.linspace(0,1,h)[:,None]**1.4*op; return g
def bottom_shade(fr,k,col=(4,14,12)):
    if k<=0: return fr
    g=grad(); s=slice(FH-420,FH); a=(g[s]*k)[...,None]; fr[s]*=(1-a); fr[s]+=np.array(col[::-1],np.float32)*a; return fr
def lower(fr,t,t0,t1,title,sub,x=96,y=868,size=60):
    """lower third: star + gold rule + title/sub; in at t0, gone by t1"""
    if t<t0 or t>t1: return fr
    i=outc(seg(t,t0,t0+.55)); o=1-inc(seg(t,t1-.3,t1)); k=min(i,o); fr=bottom_shade(fr,k)
    sc=back(seg(t,t0,t0+.5)); m=np.zeros((90,90),np.float32); r=21*max(sc,.01)
    pts=star(45,45,r,rot=-90*(1-i)+22.5); poly(m,pts); m2=np.zeros_like(m); poly(m2,star(45,45,r*.46,rot=90*(1-i))); st=np.zeros((90,90,4),np.float32); st[...,:3]=np.array(GOLD[::-1],np.float32); st[...,3]=np.clip(m-m2,0,1)
    fr=put(fr,st,x-45+10,y-45+42,o)
    fr=put(fr,text(title,700,size,shadow=9),x+48-24-26*(1-i),y-24,o,clip=i)
    L=int(tw(title,700,size)*outc(seg(t,t0+.12,t0+.75))); 
    if L>2: fr[y+84:y+87,x+48:x+48+L]=fr[y+84:y+87,x+48:x+48+L]*(1-o)+np.array(GOLD[::-1],np.float32)*o
    i2=outc(seg(t,t0+.22,t0+.8)); fr=put(fr,text(sub,500,28,CREAM,.02,shadow=7),x+48-24-18*(1-i2),y+98-24,o*i2); return fr
def tag(fr,t,op=.8,s='VISUALISASI KONSEP'):
    im=text(s,600,18,(255,255,255),.16,shadow=5); return put(fr,im,FW-96-im.shape[1]+24,984-24,op)
@functools.lru_cache(64)
def img(p): 
    a=cv2.imread(p); assert a is not None,p; return a
@functools.lru_cache(24)
def clipframe(name,i): return cv2.imread(V+f'fr/{name}/{i:04d}.jpg')
NF=dict(bina1=122,bina2=122,airport=121,central=121,merdeka=121)
def clip(name,s,blend=True):
    """source-time s (sec) at 24 fps, linear blend when between frames"""
    n=NF[name]; p=clamp(s*24+1,1,n); i=int(p); f=p-i
    if not blend or f<.04 or i>=n: return clipframe(name,min(i+(f>=.5),n) if not blend else i).astype(np.float32)
    return cv2.addWeighted(clipframe(name,i),1-f,clipframe(name,i+1),f,0).astype(np.float32)
def kb(im,z,cx=.5,cy=.5,box=None,dx=0,dy=0,sharp=0):
    """virtual camera: z>=1, centre in normalised coords of box (x0,y0,x1,y1)"""
    H,Wd=im.shape[:2]; x0,y0,x1,y1=box or (0,0,Wd,H); s=FW/(x1-x0)*z; w,h=FW/s,FH/s
    X=clamp(x0+cx*(x1-x0)-w/2+dx,x0,x1-w); Y=clamp(y0+cy*(y1-y0)-h/2+dy,y0,y1-h)
    M=np.float32([[s,0,-X*s+(s-1)/2],[0,s,-Y*s+(s-1)/2]]); o=cv2.warpAffine(im,M,(FW,FH),flags=cv2.INTER_CUBIC if s<1.6 else cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    if sharp: o=cv2.addWeighted(o,1+sharp,cv2.GaussianBlur(o,(0,0),1.3),-sharp,0)
    return o.astype(np.float32)
YY,XX=np.mgrid[0:FH,0:FW].astype(np.float32)
def dolly(im,depth,k,focus,base=1.0,pan=(0,0),extra=None):
    """smooth-depth dolly: scale about focus by base*(1+k*depth) ; depth 0 far..1 near (FHxFW smooth)"""
    fx,fy=focus[0]*FW,focus[1]*FH; s=1/(base*(1+k*depth)); mx=fx+(XX-fx)*s+pan[0]*(.35+depth); my=fy+(YY-fy)*s+pan[1]*(.35+depth)
    if extra is not None: mx=mx+extra[0]; my=my+extra[1]
    o=cv2.remap(im,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); return cv2.addWeighted(o,1.25,cv2.GaussianBlur(o,(0,0),1.2),-.25,0).astype(np.float32)
def blob(cx,cy,rx,ry): return np.exp(-(((XX/FW-cx)/rx)**2+((YY/FH-cy)/ry)**2)).astype(np.float32)
def starwipe(a,b,k,cx=.5,cy=.5):
    """b revealed through a growing 8-point star with gold rims"""
    if k<=0: return a
    if k>=1: return b
    R=lerp(0,1500,k**1.7); m=np.zeros((FH,FW),np.float32); rot=22.5+40*(1-k); P=star(cx*FW,cy*FH,R,rot); poly(m,P); fr=a*(1-m[...,None])+b*m[...,None]
    for q,th,op in ((1.0,9,1.),(1.07,4,.8),(1.14,2,.55)):
        l=np.zeros((FH,FW),np.float32); line(l,star(cx*FW,cy*FH,R*q,rot),th,closed=True); fr=over(fr,l,GOLD2 if q==1 else GOLD,op*(1-k**4))
    return fr
def zoomcut(a,b,k,cx=.5,cy=.45):
    """cross-zoom: a accelerates in, b settles, radial blur"""
    if k<=0: return a
    if k>=1: return b
    src=a if k<.5 else b; e=inc(k*2) if k<.5 else 1-outc((k-.5)*2); amt=e*.38; z0=1+(e*.35 if k<.5 else e*.18); im=src
    # two passes = 80 effective samples, so the streaks are continuous
    for n,am,zz in ((10,amt/10,1.0),(10,amt,z0)):
        acc=np.zeros_like(a)
        for i in range(n): z=zz*(1+am*i/n); acc+=cv2.warpAffine(im,np.float32([[z,0,(1-z)*cx*FW],[0,z,(1-z)*cy*FH]]),(FW,FH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        im=acc/n
    return im
def fade(a,b,k): return a*(1-k)+b*k
def grade(fr,vig=.16):
    return fr*VIG(vig)
@functools.lru_cache(4)
def VIG(v): 
    r=((XX/FW-.5)**2*1.1+(YY/FH-.5)**2*1.3); return (1-v*np.clip(r*2.1-.12,0,1))[...,None].astype(np.float32)
def render(frame,T0,T1,out,jobs=4):
    """frame(t)->float BGR; parallel chunks, near-lossless intermediate"""
    n0,n1=round(T0*FPS),round(T1*FPS); ks=np.linspace(n0,n1,jobs*3+1).round().astype(int); parts=list(zip(ks[:-1],ks[1:])); pids=[]; import multiprocessing as mp
    def work(q):
        while True:
            j=q.get()
            if j is None: return
            a,b=parts[j]; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{FW}x{FH}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','ultrafast','-crf','6','-pix_fmt','yuv444p',f'{out}.{j:02d}.mkv'],stdin=subprocess.PIPE)
            for i in range(a,b): p.stdin.write(np.clip(frame(i/FPS)+np.random.default_rng(i).random((FH,FW,1),dtype=np.float32)*1.6-.3,0,255).astype(np.uint8).tobytes())
            p.stdin.close(); assert p.wait()==0
    ctx=mp.get_context('fork'); q=ctx.Queue(); [q.put(j) for j in range(len(parts))]; [q.put(None) for _ in range(jobs)]; ps=[ctx.Process(target=work,args=(q,)) for _ in range(jobs)]; [p.start() for p in ps]; [p.join() for p in ps]; assert all(p.exitcode==0 for p in ps),[p.exitcode for p in ps]
    open(out+'.txt','w').write(''.join(f"file '{out}.{j:02d}.mkv'\n" for j in range(len(parts))))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',out+'.txt','-c','copy',out+'.mkv'],check=True); [os.remove(f'{out}.{j:02d}.mkv') for j in range(len(parts))]
def preview(frame,ts,path,cols=3,w=960):
    im=[cv2.resize(np.clip(frame(t)+.5,0,255).astype(np.uint8),(w,w*9//16),interpolation=cv2.INTER_AREA) for t in ts]
    while len(im)%cols: im.append(np.zeros_like(im[0]))
    cv2.imwrite(path,np.vstack([np.hstack(im[i:i+cols]) for i in range(0,len(im),cols)]),[1,92])
