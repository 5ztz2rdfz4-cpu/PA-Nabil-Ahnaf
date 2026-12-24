from mix import *
T=31.4; vo=load(V+'vo_air.mp3'); mu=load(V+'music.wav')
seg=[(vo,a,b,t+a-s0) for a,b,s0,t in ((0,3.2,0,.25),(3.2,7.0,3.44,5.0),(7.0,10.94,7.12,12.35),(10.94,len(vo)/SR,11.0,26.95))]
v=voice(seg,T); m=loop(mu,[(0,9.6),(12.0,28.8)],(28.8,36.0),T); m/=np.abs(m).max(); tl=np.interp(np.arange(len(v))/SR,[26.45,26.7,29.6,30.0],[1,.95,.95,1]); m=m*.62*duck(v)*tl[:,None]
f=np.zeros_like(v)
add(f,jet(3.6,1.3),-.3,.20)
for c in (2.4,4.8,24.6): sfx(f,'whoosh',c+.05,.30,True)
for c in (4.8,24.6): sfx(f,'sparkle',c+.05,.05)
for i in range(1,6): sfx(f,'whoosh-short',4.8+i*1.2+.02,.30,True)
sfx(f,'whoosh',12.0,.26,True)
for i in range(1,7): sfx(f,'whoosh-short',12.0+i*1.8+.02,.34,True)
for i in range(7): sfx(f,'ping',12.0+i*1.8+.42,.05)
for i in range(6): sfx(f,'click-soft',4.8+i*1.2+.3,.14)
add(f,jet(3.0,1.2),24.2,.17)
sfx(f,'riser',23.3,.20,a=6.9,b=10.0); sfx(f,'impact-bass-2',26.32,.36,b=1.6,dec=.28); sfx(f,'sparkle',28.2,.16)
fo=np.ones(len(v)); n=int(.9*SR); fo[-n:]=np.linspace(1,0,n)**1.3
master([(v+m+f)*fo[:,None]],V+'out/air.wav',T)
from scipy.ndimage import maximum_filter1d
a=np.abs(v).max(1)>.02; a=np.interp(np.arange(len(v)),np.arange(len(v[::480]))*480,maximum_filter1d(a[::480].astype(float),9))>.5; b=m+f
print('voice',round(rmsdb(v[a]),1),'bg under voice',round(rmsdb(b[a]),1),'gaps',round(rmsdb(b[~a]),1)); o=slice(int(26.95*SR),int(29.7*SR)); print('outro',round(rmsdb(v[o]),1),round(rmsdb(b[o]),1))
