# clean runway plate: the aircraft is taken out of the line-up photo, only used far out of focus
import cv2,numpy as np,onnxruntime as ort
W='/tmp/claude-0/s/000635512905/scratchpad/'; so=ort.SessionOptions(); so.enable_cpu_mem_arena=False; so.intra_op_num_threads=2; L=ort.InferenceSession(W+'hf/dl/lama.onnx',so,providers=['CPUExecutionProvider']); f32=np.float32
a=cv2.imread('el/lineup.png')[...,:3]; h,w=a.shape[:2]; k=1.6; m=np.zeros((h,w),np.uint8)
for P in ([(265,680),(300,625),(335,608),(352,600),(354,530),(366,530),(368,600),(400,615),(430,650),(452,690),(450,740),(560,730),(720,712),(720,752),(668,745),(674,790),(655,835),(610,848),(565,830),(556,790),(505,780),(505,875),(445,878),(385,890),(330,890),(270,878),(205,875),(210,782),(155,775),(155,810),(130,840),(90,845),(55,815),(52,760),(0,745),(0,715),(150,728),(272,745)],): cv2.fillPoly(m,[np.round(np.array(P)*k).astype(np.int32)],1)
m=cv2.dilate(m,np.ones((17,17),np.uint8)); y0=int(500*k); y1=y0+w; c=a[y0:y1]; mm=m[y0:y1]
x=cv2.resize(c,(512,512),interpolation=cv2.INTER_AREA)[...,::-1].astype(f32).transpose(2,0,1)[None]/255; q=(cv2.resize(mm,(512,512),interpolation=cv2.INTER_NEAREST)>0).astype(f32)[None,None]
n=[i.name for i in L.get_inputs()]; o=L.run(None,{n[0]:x,n[1]:q})[0][0].transpose(1,2,0); o=o*255 if o.max()<=1.5 else o; o=cv2.resize(o[...,::-1].astype(f32),(w,w),interpolation=cv2.INTER_CUBIC); e=cv2.GaussianBlur(mm.astype(f32),(0,0),5)[...,None]; b=a.astype(f32); b[y0:y1]=c*(1-e)+o*e
cv2.imwrite('el/p_lineup.png',b.clip(0,255).astype(np.uint8)); cv2.imwrite('_a.jpg',cv2.resize(b.clip(0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA))
