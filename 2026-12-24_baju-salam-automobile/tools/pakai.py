# Kembalikan muka asal (piksel gambar asal) ke atas gambar cubaan pakai, dan tulis semula nama dengan font sebenar.
import cv2, numpy as np, sys, subprocess, os
from brand import text
A=cv2.cvtColor(cv2.cvtColor(np.array(__import__('PIL.Image',fromlist=['x']).open('site/img/founder-nabil-blazer.webp').convert('RGB')),cv2.COLOR_RGB2BGR),cv2.COLOR_BGR2BGRA)[:,:,:3]
W,H=1744,2048
def head(img):
    o=cv2.resize(A,(W,H),interpolation=cv2.INTER_CUBIC)
    g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(0,0),2.5).astype(np.float32)
    m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(800,460),(255,330),-14,0,360,255,-1)
    M=np.eye(2,3,dtype=np.float32)
    s=.5;I,O,mm=[cv2.resize(x,None,fx=s,fy=s) for x in (g(img),g(o),m)]
    cc,M=cv2.findTransformECC(I,O,M,cv2.MOTION_AFFINE,(3,300,1e-7),mm,5)
    M[:,2]/=s;print('ECC',round(cc,4),M.round(3).tolist())
    w=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    # topeng: rambut, telinga, muka hingga garis dagu (ruang gambar asal 1090x1281)
    P=np.array([[350,215],[338,275],[362,330],[374,345],[378,400],[412,436],[428,440],[446,486],[486,522],[545,540],[600,530],[640,498],[664,448],[676,370],[688,330],[690,265],[680,200],[640,140],[560,82],[500,78],[430,105],[380,160]],np.float32)*1.6
    P=np.c_[P,np.ones(len(P),np.float32)]@cv2.invertAffineTransform(M).T
    k=np.zeros((H,W),np.float32);cv2.fillPoly(k,[P.round().astype(np.int32)],1.0,cv2.LINE_AA)
    k=cv2.GaussianBlur(k,(0,0),7)
    # kulit leher dan lengan ikut tona muka asal
    fm=(cv2.GaussianBlur(k,(0,0),3)>.99)&(np.arange(H)[:,None]>400)
    def skin(x):
        y=cv2.cvtColor(x,cv2.COLOR_BGR2YCrCb).astype(np.float32);return ((y[:,:,1]>139)&(y[:,:,1]<180)&(y[:,:,2]>85)&(y[:,:,2]<122)&(y[:,:,0]>35)&(y[:,:,0]<205))
    sk=skin(img)&(np.arange(H)[:,None]>400);ff=fm&sk&skin(w);gn=np.median(w[ff],0)/np.median(img[ff],0);print('gain kulit',gn.round(3))
    q=cv2.morphologyEx(sk.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));n_,l_,st_,_c=cv2.connectedComponentsWithStats(q)
    for i in range(1,n_):
        if st_[i,4]<9000:q[l_==i]=0
    q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((41,41)));q=cv2.GaussianBlur(q.astype(np.float32),(0,0),5)[:,:,None]
    img=(img*(1-q)+img*gn*q).clip(0,255).astype(np.uint8)
    # samakan warna tahap rendah supaya sempadan leher tak nampak
    mk=(k>.98);lw,li=w.astype(np.float32),img.astype(np.float32)
    band=((k>.05)&(k<.95)&(np.arange(H)[:,None]>620));d=np.median((li-lw)[band],0);print('beza warna leher',d.round(1))
    ramp=np.clip((np.arange(H)[:,None]-560)/280,0,1)[:,:,None];lw=lw+d*ramp*.35
    us=lw+.45*(lw-cv2.GaussianBlur(lw,(0,0),1.6))
    return (us*k[:,:,None]+li*(1-k[:,:,None])).clip(0,255).astype(np.uint8)
def rename(img,box,ink,quad=None,size=1.0,dark=True):
    x0,y0,x1,y1=box;R=img[y0:y1,x0:x1];g=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY).astype(np.float32);bg=cv2.medianBlur(R,5);bgm=cv2.GaussianBlur(g,(0,0),40)
    t=(g-bgm) if dark else (bgm-g);m=(t>28).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(m);
    for i in range(1,n):
        if st[i,4]<12:m[l==i]=0
    ys,xs=np.where(m);print('nama',xs.min()+x0,ys.min()+y0,xs.max()+x0,ys.max()+y0)
    r=cv2.minAreaRect(np.c_[xs,ys].astype(np.float32));(cx,cy),(a,b),an=r
    if a<b:a,b=b,a;an-=90
    if an>45:an-=90
    if an<-45:an+=90
    print('sudut',round(an,1),'lebar',round(a),'tinggi',round(b))
    mk=cv2.dilate(m,np.ones((9,9),np.uint8));f=cv2.inpaint(R,mk,7,cv2.INPAINT_TELEA).astype(np.float32)
    rng=np.random.default_rng(4);dn=g-cv2.GaussianBlur(g,(0,0),3)     # tekstur kain semula
    tex=np.roll(dn*(mk==0),(int(b*1.6),0),(0,1));f=f+(cv2.GaussianBlur(mk.astype(np.float32),(0,0),2)*tex)[:,:,None]
    out=img.copy();out[y0:y1,x0:x1]=f.clip(0,255)
    d,w=text('Nabil Ahnaf','Archivo-Exp600.ttf',0,0,30,track=.36,anchor='c');k=a*size/w
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><g transform="translate({cx+x0} {cy+y0}) rotate({an}) scale({k}) translate(0 10.5)"><path d="{d}" fill="{ink}"/></g></svg>'
    open('art/nm.svg','w').write(svg);subprocess.run(['node','rsvg.cjs',os.path.abspath('art/nm.svg'),'art/nm.png',str(W),str(H),'1'],check=True)
    N=cv2.imread('art/nm.png',-1).astype(np.float32);al=cv2.GaussianBlur(N[:,:,3:],(0,0),.7)[:,:,None]/255*.96
    col=N[:,:,:3].copy();col[:]=[int(ink[i:i+2],16) for i in (5,3,1)]
    Y=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype(np.float32);sh=np.clip(Y/np.maximum(cv2.GaussianBlur(Y,(0,0),25),4),.7,1.25)[:,:,None]
    return (out*(1-al)+(col*(1+(sh-1)*.5)).clip(0,255)*al).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    n=sys.argv[1];im=cv2.imread(f'raw/pakai_{n}.png')[:,:,:3]
    im=head(im)
    if n=='polo': im=rename(im,(590,1080,800,1170),'#f1f1ef',dark=True)
    if n=='kemeja': im=rename(im,(612,1118,832,1212),'#f1f1ef',dark=True)
    if n=='cotton' and len(sys.argv)>2: im=rename(im,tuple(map(int,sys.argv[2].split(','))),'#24262c',dark=False)
    cv2.imwrite(f'out/pakai_{n}.png',im)
