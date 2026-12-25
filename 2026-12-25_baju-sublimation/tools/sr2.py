import onnxruntime as ort,cv2,numpy as np,sys,time
s=ort.InferenceSession('mdl/sr.onnx');i=s.get_inputs()[0];print(i.name,i.shape,i.type)
def up(im,T=128,o=12):
    h,w=im.shape[:2];p=cv2.copyMakeBorder(im,o,T,o,T,cv2.BORDER_REFLECT_101);st=T-2*o
    A=np.zeros((p.shape[0]*4,p.shape[1]*4,3),np.float32);W=np.zeros(A.shape[:2]+(1,),np.float32)
    r1=np.clip((np.minimum(np.arange(T*4),np.arange(T*4)[::-1])+.5-16)/64,1e-4,1);wt=(r1[:,None]*r1[None])[:,:,None].astype(np.float32)
    for y in range(0,h,st):
        for x in range(0,w,st):
            t=p[y:y+T,x:x+T,::-1].astype(np.float32).transpose(2,0,1)[None]/255
            r=s.run(None,{i.name:t})[0][0].transpose(1,2,0)[:,:,::-1]
            A[y*4:(y+T)*4,x*4:(x+T)*4]+=r*wt;W[y*4:(y+T)*4,x*4:(x+T)*4]+=wt
    out=(A/W)[o*4:(o+h)*4,o*4:(o+w)*4]
    return (out.clip(0,1)*255).round().astype(np.uint8)
# kawasan perlu sahaja: baju depan + kolar belakang
B={'BS25182':((345,292,935,1010),(545,90,740,215)),'BS25127':((335,295,940,1025),(530,90,745,215)),'BS24600':((345,308,930,1022),(540,90,735,215)),'BS25069':((375,248,970,975),(560,45,760,165)),'BS25038':((375,262,970,992),(560,60,760,180))}
for n,bs in B.items():
    t=time.time();im=cv2.imread(f'src/{n}.jpg');o=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
    for x0,y0,x1,y1 in bs: o[y0*4:y1*4,x0*4:x1*4]=up(im[y0:y1,x0:x1])
    cv2.imwrite(f'sr_{n}.png',o[160:4120]);print(n,time.time()-t,flush=True)
