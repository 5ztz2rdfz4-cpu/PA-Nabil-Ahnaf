import cv2,numpy as np,onnxruntime as ort,sys
W='/tmp/claude-0/s/000635512905/scratchpad/'; so=ort.SessionOptions(); so.intra_op_num_threads=4; so.enable_cpu_mem_arena=False
B=ort.InferenceSession(W+'hf/dl/biref_lite.onnx',so,providers=['CPUExecutionProvider']); L=ort.InferenceSession(W+'hf/dl/lama.onnx',so,providers=['CPUExecutionProvider'])
ln=[i.name for i in L.get_inputs()]; bn=B.get_inputs()[0]
for n in sys.argv[1:]:
    a=cv2.imread(W+f'br/el/{n}.png'); H,Wd=a.shape[:2]; r=cv2.imread(W+f'br/ref/m_{n}.png',-1)[...,3]
    x=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1]/255.; x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float16 if 'float16' in bn.type else np.float32)
    m=B.run(None,{bn.name:x})[-1].astype(np.float32).squeeze(); m=1/(1+np.exp(-m)) if m.min()<-.01 or m.max()>1.01 else m
    m=cv2.resize(m,(Wd,H),interpolation=cv2.INTER_CUBIC).clip(0,1); cv2.imwrite(W+f'br/ref/b_{n}.png',(m*255).astype(np.uint8))
    u=np.maximum(m*255,r)>20; k=cv2.dilate(u.astype(np.uint8),np.ones((33,33))); s=cv2.resize(a,(512,512),interpolation=cv2.INTER_AREA); q=cv2.resize(k,(512,512),interpolation=cv2.INTER_NEAREST)
    o=L.run(None,{ln[0]:(s[...,::-1].transpose(2,0,1)[None]/255).astype(np.float32),ln[1]:q[None,None].astype(np.float32)})[0][0].transpose(1,2,0)[...,::-1]; o=o if o.max()>2 else o*255
    o=cv2.resize(o,(Wd,H),interpolation=cv2.INTER_CUBIC); w=np.clip(cv2.GaussianBlur(k.astype(np.float32),(0,0),8)*1.5,0,1)[...,None]; w=np.maximum(w,k[...,None])
    cv2.imwrite(W+f'br/el/p_{n}.png',(a*(1-w)+o*w).clip(0,255).astype(np.uint8)); d=((m>.5)!=(r>127)); print(n,'mask differ',round(d.mean()*100,2),flush=True)
