import cv2,numpy as np,onnxruntime as ort,sys,time
W='/tmp/claude-0/s/000635512905/scratchpad/'; so=ort.SessionOptions(); so.intra_op_num_threads=4
s=ort.InferenceSession(W+'hf/dl/biref_lite.onnx',so,providers=['CPUExecutionProvider']); inp=s.get_inputs()[0]; print(inp.shape,inp.type)
def matte(a):
    x=cv2.resize(a[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255; x=(x-[.485,.456,.406])/[.229,.224,.225]; o=s.run(None,{inp.name:x.transpose(2,0,1)[None].astype(np.float32)})[-1][0,0]; o=1/(1+np.exp(-o)) if o.min()<-.01 or o.max()>1.01 else o; return cv2.resize(o,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
for p,n in [q.split('=') for q in sys.argv[1:]]:
    t=time.time(); a=cv2.imread(W+p); m=matte(a); cv2.imwrite(W+'hf/dl/m_'+n+'.png',(m*255).astype(np.uint8)); print(n,a.shape,round(time.time()-t,1),flush=True)
