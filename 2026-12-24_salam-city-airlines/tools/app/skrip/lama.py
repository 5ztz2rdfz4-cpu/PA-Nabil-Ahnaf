import cv2,numpy as np,onnxruntime as ort
W='/tmp/claude-0/s/000635512905/scratchpad/'; so=ort.SessionOptions(); so.intra_op_num_threads=4
s=ort.InferenceSession(W+'hf/dl/lama.onnx',so,providers=['CPUExecutionProvider']); names=[i.name for i in s.get_inputs()]; print([(i.name,i.shape) for i in s.get_inputs()])
def lama(a,m):
    o=s.run(None,{names[0]:(a[...,::-1].transpose(2,0,1)[None]/255).astype(np.float32),names[1]:(m[None,None]>0).astype(np.float32)})[0][0].transpose(1,2,0)[...,::-1]; return o if o.max()>2 else o*255
for n,p in (('ha','hero_a350'),('hp','hero_palestine')):
    a=cv2.imread(W+'gen/'+p+'.png').astype(np.float32); H,Wd=a.shape[:2]; m=cv2.dilate((cv2.imread('dl/m_'+n+'.png',0)>8).astype(np.uint8),np.ones((31,31)))
    q=lama(cv2.resize(a,(512,512),interpolation=cv2.INTER_AREA),cv2.resize(m,(512,512),interpolation=cv2.INTER_NEAREST)); up=cv2.resize(q,(Wd,H),interpolation=cv2.INTER_CUBIC)
    k=cv2.GaussianBlur(m.astype(np.float32),(0,0),9)[...,None]; k=np.clip(k*1.6,0,1); k=np.maximum(k,m[...,None]*1.0) ; o=a*(1-k)+up*k
    # second pass: tiles at 2x the resolution, only the middle of the hole stays from the first pass
    b=cv2.resize(o,(1024,576),interpolation=cv2.INTER_AREA); mm=cv2.resize(m,(1024,576),interpolation=cv2.INTER_NEAREST); acc=np.zeros((576,1024,3),np.float32); w=np.zeros((576,1024,1),np.float32); win=np.outer(np.hanning(514)[1:-1],np.hanning(514)[1:-1])[...,None].astype(np.float32)+1e-3
    for y in (0,64):
        for x in (0,128,256,384,512):
            t=b[y:y+512,x:x+512]; mt=mm[y:y+512,x:x+512].copy(); st=np.zeros_like(mt); st[:, (np.arange(512)//64)%2==((x//128)%2)]=1; r=lama(t,mt*st); acc[y:y+512,x:x+512]+=r*win; w[y:y+512,x:x+512]+=win
    b2=acc/w; up2=cv2.resize(b2,(Wd,H),interpolation=cv2.INTER_CUBIC); o2=a*(1-k)+up2*k
    cv2.imwrite('dl/plate_'+n+'.png',o2.clip(0,255).astype(np.uint8)); cv2.imwrite('dl/plate1_'+n+'.png',o.clip(0,255).astype(np.uint8)); print(n,flush=True)
