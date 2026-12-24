import sys; sys.path.insert(0,'/tmp/claude-0/s/000635512905/scratchpad/vid')
from film_air import *
from PIL import Image
import multiprocessing as mp, json
H_='/tmp/claude-0/s/000635512905/scratchpad/hf/'
SRC={**{k:('gen/ok/'+k+'.png','gen/v2/'+k+'_4k.png') for k in ('visit','palestine','river','hajj','city','auto')},'merah':('gen/ok/warisan.png',None),'hitam':('gen/ok/warisan_hitam.png',None),**{k:('gen/row_'+k+'.png',None) for k in LEN}}
CL={'visit':[(770,318,250,130),(700,405,215,145),(1420,322,250,190)],'palestine':[(680,312,410,120),(1545,300,310,150),(690,395,215,150)],'river':[(245,318,600,160),(1330,300,520,215),(680,425,190,130)],
 'merah':[(255,330,430,105),(1250,330,480,170),(745,425,215,130)],'hitam':[(255,330,430,105),(1250,330,480,170),(745,425,215,130)],'hajj':[(1330,298,260,190),(1560,298,260,190),(705,405,220,150)],'city':[(1140,372,620,130),(745,322,280,75),(700,400,230,150)],'auto':[(1100,355,740,155),(715,450,205,140),(890,322,260,70)]}
TAIL={'visit':(1560,72,330,300),'palestine':(1640,58,340,300),'river':(1600,88,350,300),'merah':(1690,70,335,300),'hitam':(1690,70,335,300),'hajj':(1690,60,300,260),'city':(1690,72,320,270),'auto':(1680,78,320,280)}
def one(k):
    p,p4=SRC[k]; a=cv2.imread(W+p).astype(np.float32); H,Wd=a.shape[:2]
    mk={'777-9':'777','merah':'warisan'}.get(k,k); m=cv2.imread(H_+'dl/m_'+mk+'.png',0).astype(np.float32)/255; m=np.clip((m-.22)/.56,0,1); m=m*m*(3-2*m)
    n,l,st,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8)); j=1+np.argmax(st[1:,4]); keep=cv2.dilate((l==j).astype(np.uint8),np.ones((7,7))); m=m*keep; x,y,w,h,_=st[j]
    r_,bg,_=ratio(W+p); r=np.clip(r_/np.maximum(bg,1),0,1.2).mean(2); yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32); yb=y+h
    sh=np.clip((yy-(yb-26))/14,0,1)*np.clip((yb+46-yy)/40,0,1)*np.clip((xx-x+30)/90,0,1)*np.clip((x+w+30-xx)/90,0,1); s=np.clip((1-cv2.GaussianBlur(r,(0,0),1.6)-.015)*1.15,0,.85)*sh
    def rgba(img,mm,bgc):
        F=(img-(1-mm[...,None])*bgc)/np.maximum(mm[...,None],.12); F=np.where(mm[...,None]>.985,img,F).clip(0,255); return F
    F=rgba(a,m,bg if bg.shape==a.shape else a); al=m+(1-m)*s; C=F*(m/np.maximum(al,1e-4))[...,None]
    y0,y1,x0,x1=max(y-4,0),min(yb+40,H),max(x-14,0),min(x+w+14,Wd)
    out=np.dstack([C[...,::-1],al*255])[y0:y1,x0:x1].clip(0,255).astype(np.uint8); Image.fromarray(out,'RGBA').save(H_+f'as/p/{k}.webp',quality=94,method=4)
    info={'w':int(x1-x0),'h':int(y1-y0),'foot':int(yb-y0),'nose':int(x-x0),'len':int(w)}
    if k in CL:
        b=cv2.imread(W+p4).astype(np.float32) if p4 else cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); m2=cv2.resize(m,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1); B2=cv2.resize(bg,(b.shape[1],b.shape[0])); G2=rgba(b,m2,B2)
        for i,(cx,cy,cw,ch) in enumerate(CL[k]+[TAIL[k]]):
            q=np.dstack([G2[...,::-1],m2*255])[cy*2:(cy+ch)*2,cx*2:(cx+cw)*2].clip(0,255).astype(np.uint8); Image.fromarray(q,'RGBA').save(H_+f'as/c/{k}_{i}.webp',quality=93)
    return k,info
if __name__=='__main__':
    ks=list(SRC); R=dict(mp.get_context('fork').Pool(3).map(one,ks,chunksize=1)); json.dump(R,open(H_+'as/planes.json','w')); print(R)
    T=[]
    for k in ks:
        im=Image.open(H_+f'as/p/{k}.webp'); b=Image.new('RGBA',im.size,(120,170,210,255) if k!='auto' else (240,236,226,255)); b.alpha_composite(im); T.append(cv2.resize(np.array(b.convert('RGB'))[...,::-1],(640,int(640*im.size[1]/im.size[0])),interpolation=cv2.INTER_AREA)[:175])
    T=[cv2.copyMakeBorder(t,0,180-t.shape[0],0,0,cv2.BORDER_CONSTANT) for t in T]; T+= [T[0]*0]*((-len(T))%3); cv2.imwrite(H_+'_pl.png',np.vstack([np.hstack(T[i:i+3]) for i in range(0,len(T),3)]))
