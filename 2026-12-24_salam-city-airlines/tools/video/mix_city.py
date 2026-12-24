from mix import *
T=69.8; vo=load(V+'vo_city.mp3'); hk=load(V+'vo_hook.mp3'); mu=load(V+'music.wav')
seg=[(hk,0,len(hk)/SR,.05)]
for a,b,t0,t in ((4.60,10.87,4.7,5.9),(10.87,17.08,10.9,13.3),(17.08,23.62,17.1,21.8),(23.62,26.83,23.65,29.6),(26.83,29.68,26.85,33.1),(29.68,32.33,29.7,36.2),(32.33,38.08,32.35,39.15),(38.08,41.78,38.1,45.25),(41.78,47.98,41.8,49.35),(47.98,50.57,48.,56.05),(50.57,54.53,50.6,58.95),(54.53,len(vo)/SR,54.55,65.25)): seg.append((vo,a,b,t+a-t0))
v=voice(seg,T); m=loop(mu,[(0,28.8),(9.6,28.8),(12.0,28.8)],(28.8,36.0),T); m/=np.abs(m).max(); tl=np.interp(np.arange(len(v))/SR,[64.75,65.0,67.9,68.3],[1,.95,.95,1]); m=m*.62*duck(v)*tl[:,None]
f=np.zeros_like(v)
sfx(f,'whoosh',2.5,.34,True); sfx(f,'sparkle',2.55,.10)
for c in (4.8,33.0,39.0,45.0,55.8,62.4): sfx(f,'whoosh',c+.05,.30,True); sfx(f,'sparkle',c+.05,.05)
for c in (29.4,36.0,40.2,42.4,49.2,51.6,58.8): sfx(f,'whoosh-short',c+.02,.34,True)
sfx(f,'whoosh-cinematic',8.1,.24,True); sfx(f,'whoosh-cinematic',11.3,.20,True); sfx(f,'whoosh-cinematic',20.9,.22,True)
sfx(f,'pop',8.95,.20); sfx(f,'pop',10.6,.14)
for t0 in (1.2,1.5,1.7,2.0,2.2,2.5,2.7,2.85,3.1,3.55,4.0,4.5): sfx(f,'click-soft',13.2+t0*6.8/6.95,.16)
for c in (13.2+4.95*.978,): sfx(f,'ping',c,.10)
for c in (54.2,54.95): sfx(f,'ping',c,.13)
sfx(f,'riser',25.4,.15,a=6.0,b=10.0); sfx(f,'impact-bass-1',29.4,.26,b=1.5,dec=.35)
add(f,jet(3.4,1.6),49.1,.17); add(f,engine(3.0,1.25),55.7,.075); add(f,engine(2.4,1.0),56.75,.05)
sfx(f,'riser',61.7,.20,a=6.9,b=10.0); sfx(f,'impact-bass-2',64.72,.36,b=1.6,dec=.28); sfx(f,'sparkle',66.6,.16)
fo=np.ones(len(v)); n=int(.9*SR); fo[-n:]=np.linspace(1,0,n)**1.3
master([(v+m+f)*fo[:,None]],V+'out/city.wav',T)
np.save(V+'_v.npy',v[::48,0]); 
a=np.abs(v).max(1)>.02; from scipy.ndimage import maximum_filter1d
a=np.interp(np.arange(len(v)),np.arange(len(v[::480]))*480,maximum_filter1d(a[::480].astype(float),9))>.5
b=m+f
print('voice',round(rmsdb(v[a]),1),'bg under voice',round(rmsdb(b[a]),1),'music gaps',round(rmsdb(b[~a]),1))
print('outro',round(rmsdb(v[int(65.25*SR):int(68.2*SR)]),1),round(rmsdb(b[int(65.25*SR):int(68.2*SR)]),1))
for s in range(0,69,5): w=slice(s*SR,(s+5)*SR); print(s,round(rmsdb(v[w]),1),round(rmsdb(b[w]),1),end=' | ')
