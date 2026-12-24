# plane mattes for the first part of the hero clip (every 3rd frame), so the 3D word can stand behind the aircraft
import cv2,numpy as np,onnxruntime as ort,time
W='/tmp/claude-0/s/000635512905/scratchpad/'; so=ort.SessionOptions(); so.intra_op_num_threads=4; so.enable_cpu_mem_arena=False
B=ort.InferenceSession(W+'hf/dl/biref_lite.onnx',so,providers=['CPUExecutionProvider']); bn=B.get_inputs()[0]
for i in range(1,68,3):
    a=cv2.imread(W+f'br/fr/hero/{i:03d}.jpg'); x=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1]/255.; x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    m=B.run(None,{bn.name:x})[-1].squeeze(); m=1/(1+np.exp(-m)) if m.min()<-.01 or m.max()>1.01 else m; cv2.imwrite(W+f'br/fr/hero/m{i:03d}.png',(cv2.resize(m,(1080,1920),interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype(np.uint8))
print('mattes ok')
