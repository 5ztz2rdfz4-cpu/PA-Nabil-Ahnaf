import sys; sys.path.insert(0,'/tmp/claude-0/s/000635512905/scratchpad/vid')
from film_air import *
O=W+'pdf/im/'
def cut(p,col,out,target):
    """aircraft on an exact flat page colour, cropped, plane length = target px"""
    import film_air as F; col=np.array(col[::-1],np.float32)
    pl=plane(p).copy(); pl[641:]=np.minimum(pl[641:],1); H,Wd=pl.shape[:2]; d=np.abs(pl-1).max(2)>.004; ys,xs=np.where(d); x0,x1,y0,y1=max(xs.min()-6,0),min(xs.max()+7,Wd),max(ys.min()-6,0),min(ys.max()+7,H); im=pl[y0:y1,x0:x1]*col
    # guarantee an exact match to the page colour on the border
    m=np.zeros(im.shape[:2],np.float32); m[5:-5,5:-5]=1; m=cv2.blur(m,(9,9))[...,None]; im=col*(1-m)+im*m; cv2.imwrite(O+out,np.clip(im+.5,0,255).astype(np.uint8)); print(out,im.shape)
for f in FL: cut(G+'row_'+f[4]+'.png',(246,244,238),'f_'+f[4]+'.png',0)
import multiprocessing as mp
def one(s): cut(G+'ok/'+s[0]+'.png',s[4],'s_'+s[0]+'.png',0)
mp.get_context('fork').Pool(4).map(one,list(SP)+[('warisan_hitam','','','',(242,236,222))])
for n,q in (('hero_777',92),('hero_a350',92),('hero_palestine',92)): cv2.imwrite(O+n+'.jpg',cv2.imread(G+n+'.png'),[1,q])
