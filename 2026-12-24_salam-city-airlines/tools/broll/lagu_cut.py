import numpy as np, scipy.signal as s, subprocess, scipy.io.wavfile as w
SR=48000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','mu/funk.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
m=a.mean(1); B,A=s.butter(4,200/(SR/2)); l=np.abs(s.lfilter(B,A,m)); hp=s.butter(4,3000/(SR/2),'high'); h=np.abs(s.lfilter(*hp,m))
env=lambda x:np.convolve(x,np.ones(96)/96,'same')
L,H=env(l),env(h)
def on(t):   # strongest rise within +-40 ms
    r=[]
    for E in (L,H):
        k=int((t-.05)*SR); seg=E[k:k+int(.1*SR)]; d=seg[480:]-seg[:-480]; j=np.argmax(d); r.append((round((k+j+240)/SR,4),round(float(d[j]),3)))
    return r
bt=60/129.95
for i in range(0,27): t=7.332+i*4*bt; print(i,round(t,3),on(t))
print('end',on(51.65))
