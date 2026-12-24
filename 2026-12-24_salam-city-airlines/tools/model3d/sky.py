import os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np,onnxruntime as ort,sys,glob,time
o=ort.SessionOptions(); o.intra_op_num_threads=int(sys.argv[2]); S=ort.InferenceSession(glob.glob('sr/*.onnx')[0],o,providers=['CPUExecutionProvider']); I=S.get_inputs()[0]; print(I.name,I.shape,I.type)
import OpenEXR
def rd(p):
    with OpenEXR.File(p) as q: c=q.channels(); return (c['RGB'].pixels if 'RGB' in c else c['RGBA'].pixels[...,:3] if 'RGBA' in c else np.dstack([c[k].pixels for k in 'RGB'])).astype(np.float32)[...,::-1]
def wr(p,x): OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':x[...,::-1].astype(np.float16).copy()}).write(p)
LO,HI=-9.,7.
enc=lambda x:(np.log2(np.maximum(x,2**LO))-LO)/(HI-LO); dec=lambda y:2**(y*(HI-LO)+LO)
def up(a,T=256,P=16):
    h,w=a.shape[:2]; out=np.zeros((h*4,w*4,3),np.float32); b=np.pad(a,((P,P),(0,0),(0,0)),'edge'); b=np.concatenate([b[:,-P:],b,b[:,:P]],1)
    for y in range(0,h,T):
        for x in range(0,w,T):
            t=b[y:y+T+2*P,x:x+T+2*P]; r=S.run(None,{I.name:t[...,::-1].transpose(2,0,1)[None].astype(np.float32)})[0][0].transpose(1,2,0)[...,::-1]; hh,ww=min(T,h-y),min(T,w-x); out[y*4:(y+hh)*4,x*4:(x+ww)*4]=r[P*4:(P+hh)*4,P*4:(P+ww)*4]
    return out
f=sys.argv[1]; t=time.time(); a=rd(glob.glob(f'hd/e/{f}*.exr')[0]); e=enc(a); lo,hi=np.percentile(e,.05),np.percentile(e,99.97); n=(e-lo)/(hi-lo); hot=n>1
u=up(np.clip(n,0,1)); print('1',time.time()-t,flush=True)
q=cv2.resize(u,(3072,1536),interpolation=cv2.INTER_AREA); band=q[int(1536*.30):int(1536*.86)]; v=up(np.clip(band,0,1)); print('2',time.time()-t,flush=True)
full=cv2.resize(u,(8192,4096),interpolation=cv2.INTER_CUBIC); y0=int(round(int(1536*.30)*4096/1536)); vb=cv2.resize(v,(8192,int(round(v.shape[0]*8192/v.shape[1]))),interpolation=cv2.INTER_AREA); m=np.ones(vb.shape[0],np.float32); m[:200]=np.linspace(0,1,200); m[-200:]=np.linspace(1,0,200); full[y0:y0+len(vb)]=full[y0:y0+len(vb)]*(1-m[:,None,None])+vb*m[:,None,None]
big=dec(np.clip(cv2.resize(np.where(hot,n,0).astype(np.float32),(8192,4096),interpolation=cv2.INTER_CUBIC),0,3)*(hi-lo)+lo); r=dec(full*(hi-lo)+lo); r=np.maximum(r,np.where(cv2.resize(hot.any(2).astype(np.float32),(8192,4096))[...,None]>.3,big,0))
wr(f'hd/x/{f}.exr',np.minimum(r,3000)); cv2.imwrite(f'hd/x/{f}.jpg',(np.clip(r/np.percentile(r,97),0,1)**(1/2.2)*255).astype(np.uint8)); print('ok',time.time()-t)
