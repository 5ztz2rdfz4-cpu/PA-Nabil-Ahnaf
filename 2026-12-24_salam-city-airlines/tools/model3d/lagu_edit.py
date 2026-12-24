# 36.2 s edit: song 9.179.. ; at video 24.01 jump 5 bars so that the song's own ending lands on 33.24
import numpy as np, subprocess, scipy.signal as s, scipy.io.wavfile as w
SR=48000; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','mu/funk.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
bt=60/129.95; T0=9.179; cut=13*4*bt; J=5*4*bt   # cut after 13 bars
i=lambda t:int(round(t*SR))
A=a[i(T0):i(T0+cut)+i(.03)].copy(); m=a.mean(1)
# fine alignment of the jump by correlation of the beat before the splice
ref=m[i(T0+cut-bt):i(T0+cut)]; best=max(range(-900,901,4),key=lambda d:float(np.dot(ref,m[i(T0+cut-bt+J)+d:i(T0+cut-bt+J)+d+len(ref)]))/np.sqrt((m[i(T0+cut-bt+J)+d:i(T0+cut-bt+J)+d+len(ref)]**2).sum()+1e-9)); print('jump offset',best/SR)
b0=i(T0+cut+J)+best; Bx=a[b0-i(.012):].copy(); n=i(.012); o=np.zeros((i(cut)+len(Bx),2),np.float32); k=i(cut)-n
fo=np.sqrt(np.linspace(1,0,2*n))[:,None]; fi=np.sqrt(np.linspace(0,1,2*n))[:,None]
o[:k]=A[:k]; o[k:k+2*n]=A[k:k+2*n]*fo; o[k:k+2*n]+=Bx[:2*n]*fi; o[k+2*n:k+len(Bx)]=Bx[2*n:]
D=36.0; o=o[:i(D)]; f=np.ones(len(o)); f[-i(1.6):]=np.cos(np.linspace(0,np.pi/2,i(1.6)))**1.5; o*=f[:,None]; w.write('mu/bed.wav',SR,o)
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-5); mm=o.mean(1); lo=s.sosfilt(s.butter(4,140,'low',fs=SR,output='sos'),mm)
for q in range(20): print(q,round(q*4*bt,2),' '.join(f'{db(mm[i((q*4+j)*bt):i((q*4+j+1)*bt)]):.0f}/{db(lo[i((q*4+j)*bt):i((q*4+j+1)*bt)]):.0f}' for j in range(4) if (q*4+j+1)*bt<D))
# 1/8 grid of kick energy, for placing cuts
