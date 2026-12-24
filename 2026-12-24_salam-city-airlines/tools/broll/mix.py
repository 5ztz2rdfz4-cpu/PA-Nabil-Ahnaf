import sys; sys.path.insert(0,'/tmp/claude-0/s/000635512905/scratchpad/vid')
from mix import *
from scipy.io import wavfile
W='/tmp/claude-0/s/000635512905/scratchpad/'; B=60/129.95; T=36.0; N=int(T*SR); f=np.zeros((N,2)); j=np.zeros((N,2)); m=load(W+'br/mu/bed.wav')[:N]; m=np.pad(m,((0,N-len(m)),(0,0))); m/=np.abs(m).max(); r=np.random.default_rng(7)
def clip(id,a,b,t0,g,pk=None,fi=.15,fo=.8,lpf=None,hpf=45,rate=1.,pan=None):
    x=load(W+f'hf/dl/jet/{id}.wav')[int(a*SR):int(b*SR)]
    if rate!=1: k=np.arange(0,len(x)-1,rate); x=np.stack([np.interp(k,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    x=hp(x,hpf); x=lp(x,lpf) if lpf else x; x=x/np.abs(x).max(); e=np.convolve((x**2).mean(1),np.ones(9600)/9600,'same')
    if pk is not None: t0=pk-e.argmax()/SR
    if t0<0: x=x[int(-t0*SR):]; t0=0
    x=fades(x,fi,fo)
    if pan: p=np.interp(np.arange(len(x))/SR+t0,[pan[0],pan[1]],[pan[2],pan[3]]); x=x*np.stack([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)],1)*1.3
    add(j,x,t0,g)
def s(n,t,g,**k): sfx(f,n,t,g,**k)
def noise(d,lo,hi,dec): n=int(d*SR); x=bp(r.standard_normal((n,2)),lo,hi)*np.exp(-np.arange(n)/SR/dec)[:,None]; return x/np.abs(x).max()
def wind(t,d,g,lo=300,hi=2600):
    n=int(d*SR); x=bp(r.standard_normal((n,2)),lo,hi)*np.sin(np.linspace(0,np.pi,n))[:,None]**2; add(f,x/np.abs(x).max(),t-d/2,g)
def ticks(t,d,k,g):
    for i in range(k): add(f,noise(.025,1800,7000,.005),t-d/2+d*i/k+r.uniform(-.006,.006),g*r.uniform(.6,1))
def shutter(t,g): add(f,noise(.05,2500,9000,.008),t,g); add(f,noise(.04,1500,6000,.006),t+.045,g*.6)
# --- take-off
s('impact-bass-1',0,.30); clip(242951,8,20,0,.34,fi=.02,fo=1.5,lpf=1400)
n=int(3.3*SR); tt=np.arange(n)/SR; ph=2*np.pi*np.cumsum(np.interp(tt,[0,1.3,3.3],[420,900,2100]))/SR; wh=(np.sin(ph)+.4*np.sin(2.01*ph)+.2*np.sin(3.02*ph))*np.interp(tt,[0,.4,1.5,2.9,3.3],[0,.25,.6,1,0]); add(j,np.stack([wh,wh*.92],1),0,.030)
s('whoosh-short',3*B,.34,peak=True); s('whoosh-short',4*B,.34,peak=True); clip(251962,12.8,21.5,None,.95,pk=7*B-.02,fi=.5,fo=2.2,pan=(2.3,4.2,.0,-.4)); s('whoosh',7*B,.40,peak=True); s('impact-bass-2',7*B,.30)
clip(251961,2,20,None,.42,pk=8.3*B,fi=1.0,fo=1.6); wind(9*B,1.3,.16); wind(11.4*B,1.4,.12,500,5000)
s('riser',12*B-.02,.30,peak=True); s('impact-bass-1',12*B,.62); s('whoosh-cinematic',12*B+.05,.34,peak=True)
for i in range(5): s('click-soft',12*B+.34+i*.05,.42); add(f,noise(.12,300,2400,.03),12*B+.33+i*.05,.09)
s('whoosh',16*B,.34,peak=True); s('sparkle',16*B+.25,.18); ticks(18*B,.36,16,.09); s('whoosh-short',18*B,.24,peak=True)
for i in range(6): s('whoosh-short',(20+i)*B,.36,peak=True); s('click-soft',(20+i)*B+.10,.45)
s('whoosh',26*B-.02,.42,peak=True)
for i in range(4): s('impact-bass-2',(26+i*.5)*B,.30 if i%2==0 else .16); shutter((26+i*.5)*B,.10)
# --- liveries
KD=['zoom','whip','tiles','whip','zoom','whip','tiles','whip']
for i,k in enumerate(KD):
    t=(28+2*i)*B
    if k=='tiles': ticks(t,.38,18,.10); s('whoosh-short',t,.24,peak=True)
    else: s('whoosh' if k=='whip' else 'whoosh-cinematic',t,.32,peak=True)
    s('impact-bass-2',t,.15); s('pop',t+.12,.12)
s('impact-bass-1',28*B,.34); clip(251962,13.2,18.5,None,.30,pk=32.3*B,fi=.4,fo=1.,lpf=2600); clip(251962,13.2,18.5,None,.30,pk=40.3*B,fi=.4,fo=1.,lpf=2600)
# --- fly with faith
wind(44*B,.9,.18)
for i in range(3): s('impact-bass-1' if i==2 else 'impact-bass-2',(44+i)*B+.10,.50 if i==2 else .40); s('whoosh-short',(44+i)*B+.02,.30,peak=True)
s('sparkle',46*B+.3,.20); clip(251962,12.8,21.5,None,.85,pk=49.0*B,fi=.4,fo=1.4,pan=(21.9,23.2,.8,-.8),rate=1.1)
clip(251961,2,20,None,.45,pk=51.2*B,fi=.5,fo=.9); ticks(52*B,.36,16,.09); s('whoosh-short',52*B,.25,peak=True)
for i in range(6): shutter((54+i/3)*B,.13); s('whoosh-short',(54+i/3)*B,.13,peak=True)
# --- touchdown: tyre chirp, thump, reverse thrust
def chirp(t,g,f0,pan):
    n=int(.42*SR); k=np.arange(n)/SR; fr=f0*(1+.16*np.exp(-k*9))+18*np.sin(2*np.pi*31*k)+np.interp(k,np.linspace(0,.42,60),r.uniform(-70,70,60)); ph=2*np.pi*np.cumsum(fr)/SR; x=np.sin(ph)+.55*np.sin(2*ph+.4)+.35*np.sin(3*ph); ns=bp(r.standard_normal((n,1)),900,5200)[:,0]; ns/=np.abs(ns).max(); x=(x*.20*(1+1.6*ns)+ns*.95)*np.minimum(k/.012,1)*np.exp(-k*8.5); add(f,np.stack([x*(1-pan),x*(1+pan)],1),t,g)
chirp(56*B+.02,.20,930,-.35); chirp(56*B+.075,.17,1040,.35); s('impact-bass-1',56*B,.62); s('impact-bass-2',56*B+.06,.30); add(f,lp(noise(1.2,30,160,.45),160),56*B+.02,.42)
clip(251961,2,20,None,.60,pk=59*B,fi=.7,fo=1.2,lpf=5200); clip(242951,8,14,56*B+.1,.30,fi=.2,fo=1.2,lpf=1200); wind(62*B,.9,.18)
s('whoosh',64*B,.30,peak=True); s('whoosh-short',65*B,.28,peak=True); s('whoosh',66*B,.30,peak=True); clip(251962,13.2,18.5,None,.40,pk=67*B,fi=.4,fo=1.)
for i in range(8): shutter((68+i*.5)*B,.13); s('whoosh-short',(68+i*.5)*B,.13,peak=True)
s('riser',72*B-.03,.42,peak=True); s('impact-bass-1',72*B,.85); s('impact-bass-2',72*B+.02,.45); s('whoosh-cinematic',72*B,.40,peak=True); s('sparkle',72*B+.28,.34)
for i in range(5): s('click-soft',72*B+.36+i*.07,.38)
s('sparkle',72*B+1.15,.20); s('whoosh-short',72*B+1.0,.12,peak=True)
fo=np.interp(np.arange(N)/SR,[0,T-.9,T-.05,T],[1,1,0,0])[:,None]
# the music keeps the lead; it only makes a little room for the big jet moments
e=np.abs(lp(j+f,4000)).max(1); from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=uniform_filter1d(maximum_filter1d(e[::48],120),160); g=10**(-np.clip((e-.35)*7,0,3.2)/20); g=np.interp(np.arange(N),np.arange(len(g))*48,g)[:,None]
x=(m*g*.80+j*.72+f*.34)*fo; x=np.tanh(x*1.05)/1.02; x/=np.abs(x).max()/.89
for n,b in (('musik',m*.8),('jet',j*.72),('sfx',f*.34)): print(n,[float(round(rmsdb(b[int(a*SR):int(c*SR)]),1)) for a,c in ((0,1.4),(1.4,3.3),(4.2,5.5),(5.54,7.4),(12.9,20.3),(22,23.2),(25.86,28.6),(33.2,35))])
wavfile.write(W+'br/mu/mix_raw.wav',SR,x.astype(np.float32)); print('mix ok')
