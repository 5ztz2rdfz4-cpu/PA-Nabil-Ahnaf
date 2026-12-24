import sys; sys.path.insert(0,'/tmp/claude-0/s/000635512905/scratchpad/vid')
from mix import *
W='/tmp/claude-0/s/000635512905/scratchpad/'; T=45.6; N=int(T*SR); f=np.zeros((N,2)); j=np.zeros((N,2)); BAR=2.4
mu=load(W+'vid/music.wav'); m=loop(mu,[(0,28.8),(14.4,28.8)],(28.8,36.0),T); m/=np.abs(m).max()
# the music goes "under glass" while the app is tapped and while we dive through the window
t=np.arange(N)/SR; g=np.interp(t,[0,8.35,8.6,9.35,9.6,38.45,38.8,39.35,39.6],[0,0,.85,.7,0,0,.8,.6,0])[:,None]; m=m*(1-g)+lp(lp(m,520),520)*g*1.1
fo=np.interp(t,[0,44.0,45.55,45.6],[1,1,0,0])[:,None]; m*=fo
def clip(id,a,b,t0,g,pk=None,fi=.15,fo=.8,lpf=None,hpf=45,rate=1.):
    """slice of a real recording; pk = film time at which its loudest moment lands"""
    x=load(W+f'hf/dl/jet/{id}.wav')[int(a*SR):int(b*SR)]
    if rate!=1: k=np.arange(0,len(x)-1,rate); x=np.stack([np.interp(k,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    x=hp(x,hpf); x=lp(x,lpf) if lpf else x; x=x/np.abs(x).max(); e=np.convolve((x**2).mean(1),np.ones(9600)/9600,'same')
    if pk is not None: t0=pk-e.argmax()/SR
    if t0<0: x=x[int(-t0*SR):]; t0=0
    add(j,fades(x,fi,fo),t0,g)
def s(n,t,g,**k): sfx(f,n,t,g,**k)
r=np.random.default_rng(7)
def noise(d,lo,hi,dec): n=int(d*SR); x=bp(r.standard_normal((n,2)),lo,hi)*np.exp(-np.arange(n)/SR/dec)[:,None]; return x/np.abs(x).max()
# 1 the fly-by
clip(251962,12.8,21.5,None,.80,pk=.75,fi=.03,fo=2.4); clip(242951,8.0,20,None,.34,pk=2.0,fi=.6,fo=3.0,lpf=900)
s('whoosh-cinematic',.55,.30,peak=True); s('whoosh',2.3,.20,peak=True)
for i in range(9): s('click-soft',1.32+i*.13,.10+.012*i)
# 2 the app
s('whoosh-short',4.62,.42,peak=True)
for i in range(4): s('pop',4.92+i*.1,.24)
for i in range(6): s('key-press',5.82+i*.12,.42)
s('sparkle',7.05,.14); s('click-soft',8.30,.75); s('pop',8.34,.28); s('whoosh-cinematic',8.98,.30,peak=True); s('impact-bass-1',9.58,.24)
# 3 the route
clip(401255,0,5.8,None,.30,pk=11.0,fi=.5,fo=1.2); s('ping',12.0,.42); s('whoosh-short',12.2,.24,peak=True)
for i in range(7): s('pop',12.68+i*.1,.17,rate=1+.05*i)
clip(251962,13.2,18.5,None,.62,pk=14.45,fi=.25,fo=1.0,rate=1.12); s('impact-bass-1',14.45,.28)
# 4 the fleet
for i in range(1,6): s('whoosh-short',14.42+i*1.2,.33,peak=True); s('click-soft',14.55+i*1.2,.34); 
# 5 the collections: transition + two aircraft each
def wipe(t): s('whoosh',t+.36,.30,peak=True); s('impact-bass-2',t+.62,.18)
wipe(21.27); clip(251961,2,22,None,.30,pk=21.95,fi=.4,fo=1.0); clip(235956,0,30,None,.24,pk=23.0,fi=.5,fo=1.1)
for t in (22.38,22.50,23.42,23.55): s('pop',t,.20)
s('whoosh-cinematic',25.15,.40,peak=True)
for i in range(12): add(f,noise(.03,1500,6000,.006),24.95+i*.045,.055)
s('click-soft',26.22,.75); s('sparkle',26.55,.26); s('whoosh-short',27.15,.34,peak=True)
for t in (27.22,27.32,27.42,27.52): s('pop',t,.20)
s('whoosh-cinematic',28.72,.30,peak=True); clip(262753,10,22,None,.78,pk=29.05,fi=.5,fo=2.2)
s('whoosh-short',30.35,.36,peak=True); clip(251964,12,21,None,.20,pk=30.8,fi=.4,fo=1.0)
for t in (30.78,30.92): s('pop',t,.20)
wipe(32.07); clip(251961,2,22,None,.28,pk=32.75,fi=.4,fo=1.0); clip(235956,0,30,None,.24,pk=33.85,fi=.5,fo=1.1)
for t in (33.18,33.30,34.22,34.35): s('pop',t,.20)
# 6 the boarding pass
s('whoosh',36.05,.42,peak=True); s('ping',37.40,.34); s('impact-bass-2',37.90,.34); add(f,noise(.09,180,1400,.02),37.90,.30)
ding=load(W+'hf/dl/jet/88787.wav'); ding=hp(ding[int(3.2*SR):int(5.6*SR)],120); ding/=np.abs(ding).max(); add(f,fades(ding,.01,.6),38.02,.24)
x=noise(.42,1800,9000,.30)*np.abs(np.interp(np.arange(int(.42*SR)),np.arange(0,int(.42*SR),260),r.random(len(np.arange(0,int(.42*SR),260))))[:,None])**1.6; add(f,fades(x,.01,.1),38.48,.17)
s('riser',39.52,.13,peak=True); s('whoosh-cinematic',39.42,.18,peak=True)
# 7 the closing
clip(251962,13.0,18.5,None,.46,pk=40.75,fi=.5,fo=1.3,rate=1.15); s('sparkle',40.35,.24); s('whoosh-short',41.25,.28,peak=True)
def clack(t,g):
    n=int(.05*SR); q=np.arange(n)/SR; k=bp(r.standard_normal((n,2)),900,5200)*np.exp(-q/.0055)[:,None]; b=np.sin(2*np.pi*(210+40*r.random())*q)*np.exp(-q/.010); y=k/np.abs(k).max()*.8+b[:,None]*.5; p=r.uniform(.35,.65); add(f,y*[1.3*(1-p)+.2,1.3*p+.2],t,g)
for i in range(5):
    for k in range(7+i): clack(41.4+i*.05+(k+1)*.082,.15 if k<6+i else .30)
s('impact-bass-1',43.18,.27); s('sparkle',43.10,.30)
fo2=np.interp(np.arange(N)/SR,[0,45.0,45.6],[1,1,0])[:,None]; f*=fo2; j*=fo2
# music ducks a little under the loud passes
e=np.convolve(np.abs(j).max(1)[::480],np.ones(30)/30,'same'); dk=10**(-np.interp(np.arange(N),np.arange(len(e))*480,np.clip(e/.35,0,1))*3.2/20)[:,None]
from scipy.io import wavfile
M=m*.88*dk; J=j*.62; F=f*.62; master([M,J,F],W+'hf/film/assets/audio.wav',T)
def db(x,a,b): return round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-6),1)
print('   t  music  jet   fx'); 
for a in np.arange(0,45.6,1.2): print(f'{a:5.1f}',db(M,a,a+1.2),db(J,a,a+1.2),db(F,a,a+1.2))
