import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,sosfiltfilt
V='/tmp/claude-0/s/000635512905/scratchpad/vid/'; SF='/tmp/claude-0/s/000635512905/scratchpad/kit/_kit/base/assets/sfx/'; SR=48000
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
def hp(x,f): return sosfilt(butter(2,f,'hp',fs=SR,output='sos'),x,axis=0)
def lp(x,f): return sosfilt(butter(2,f,'lp',fs=SR,output='sos'),x,axis=0)
def bp(x,a,b): return sosfilt(butter(2,(a,b),'bp',fs=SR,output='sos'),x,axis=0)
def add(bus,x,t,g=1.):
    i=int(round(t*SR)); a=max(0,-i); n=min(len(x)-a,len(bus)-max(i,0))
    if n>0: bus[max(i,0):max(i,0)+n]+=x[a:a+n]*g
def fades(x,a=.008,b=.02):
    x=x.copy(); n=int(a*SR); m=int(b*SR); x[:n]*=np.linspace(0,1,n)[:,None]; x[-m:]*=np.linspace(1,0,m)[:,None]; return x
def comp(x,th=-20,ratio=2.6,at=.006,rl=.12):
    e=np.abs(x).max(1); from scipy.ndimage import maximum_filter1d
    e=maximum_filter1d(e,int(.01*SR)); a=np.exp(-1/(rl*SR/64)); s=e[::64]; o=np.zeros_like(s); y=0.
    for i,v in enumerate(s): y=v if v>y else y*a+v*(1-a); o[i]=y
    o=np.interp(np.arange(len(e)),np.arange(len(s))*64,o); db=20*np.log10(o+1e-6); g=np.where(db>th,(th-db)*(1-1/ratio),0); return x*10**(g/20)[:,None]
def rmsdb(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
def voice(segs,T):
    """segs: (array, src0, src1, t)"""
    bus=np.zeros((int(T*SR),2)); act=np.zeros(len(bus))
    for x,a,b,t in segs:
        s=x[int(a*SR):int(b*SR)]; ed=max(rmsdb(s[:480]),rmsdb(s[-480:])); 
        if ed>-38: print('  cut not silent',round(a,2),round(b,2),round(ed,1))
        add(bus,fades(s),t); i=int(t*SR); act[i:i+len(s)]=1
    bus=hp(bus,75); m=bp(bus,2500,5500); bus=bus+m*.18; bus=comp(bus); return bus/np.abs(bus).max()*.80
def duck(v,depth_db=-8.5,look=.12,rel=.45):
    e=np.abs(v).max(1); from scipy.ndimage import maximum_filter1d,uniform_filter1d
    k=(maximum_filter1d(e[::48],250)>.02).astype(float); k=np.minimum(uniform_filter1d(k,260),1); k=np.interp(np.arange(len(e)),np.arange(len(k))*48,k); return 10**(depth_db*k/20)[:,None]
def loop(m,cuts,hit_tail,T,off=-.03):
    """join (a,b) bar spans on bar lines with 24 ms equal-power joins just before the downbeat"""
    out=np.zeros((int(T*SR)+SR,2)); t=0; pre=.05; xf=int(.024*SR); spans=cuts+[hit_tail]
    for i,(a,b) in enumerate(spans):
        s0=a+off-(pre if i else 0); s1=b+off-pre if i<len(spans)-1 else b; x=np.zeros((0,2)); i0=int(round(s0*SR)); seg=m[max(i0,0):int(round(s1*SR))+xf].copy(); lead=-min(i0,0)
        if i: r=np.sin(np.linspace(0,np.pi/2,xf))[:,None]; seg[:xf]*=r
        if i<len(spans)-1: seg[-xf:]*=np.cos(np.linspace(0,np.pi/2,xf))[:,None]
        add(out,seg,t-(pre if i else 0)+lead/SR); t+=b-a
    return out[:int(T*SR)]
S={}
def sfx(bus,n,t,g,peak=False,a=0,b=None,rate=1.,dec=0):
    """peak=True: t is where the loudest point lands"""
    if n not in S: S[n]=load(SF+n+'.mp3')
    x=S[n][int(a*SR):int(b*SR) if b else None]
    if rate!=1: k=np.arange(0,len(x)-1,rate); x=np.stack([np.interp(k,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    if dec: x=x*np.exp(-np.arange(len(x))/SR/dec)[:,None]
    x=fades(x,.004,.03)
    if peak: e=np.convolve(np.abs(x).max(1),np.ones(960)/960,'same'); t-=e.argmax()/SR
    add(bus,x,t,g)
def jet(T,pk,seed=3):
    r=np.random.default_rng(seed); n=int(T*SR); t=np.arange(n)/SR; w=r.standard_normal((n,2)); env=np.exp(-((t-pk)/(T*.30))**2)[:,None]; low=lp(w,240)*5; mid=bp(w,300,1500)*1.1; hi=bp(w,2200,5200)*.45*np.clip(1-(t-pk)/T*2,0,1)[:,None]; x=(low+mid+hi)*env; return fades(x/np.abs(x).max(),.2,.3)
def engine(T,pk):
    """race-car pass: doppler saw stack"""
    n=int(T*SR); t=np.arange(n)/SR; d=(t-pk)/.28; f=165*(1.10-.13*np.tanh(d)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*k+k*k*.7)/k**.85 for k in range(1,16)); x=np.tanh(x*.9); env=1/(1+d**2*.55); p=.5+.42*np.tanh(d); o=np.stack([x*np.sqrt(1-p),x*np.sqrt(p)],1)*env[:,None]; o=lp(hp(o,140),3600); return fades(o/np.abs(o).max(),.15,.25)
def master(mixes,out,T):
    x=sum(mixes); x=np.tanh(x*1.0/.95)*.95 if np.abs(x).max()>.95 else x
    p=out+'.raw.wav'; subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-',p],input=x.astype(np.float32).tobytes(),check=True)
    import json; r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):])
    subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-af',f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',out],check=True); print('in',j['input_i'],j['input_tp'])
