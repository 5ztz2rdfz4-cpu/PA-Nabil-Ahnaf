# tampal logo sebenar, nama dan TikTok pada baju kosong; ikut cahaya kain
import sys;sys.path.insert(0,'.')
import cv2,numpy as np,json,subprocess,re,os
from brand import logo,text
G,Wh='#e2aa45','#ffffff';F5,F6,F8='Archivo-Exp500.ttf','Archivo-Exp600.ttf','Archivo-Exp800.ttf'
TK=re.search(r' d="([^"]+)"',open('npm/package/icons/tiktok.svg').read()).group(1)
def lg(cx,cy,w,parts,h0,h1,rot=0): k=w/1008;return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({k}) translate(-520 {-(h0+h1)/2})">{logo(G,Wh,parts)}</g>'
def nm(cx,cy,w,rot=0):
    _,a=text('Nabil Ahnaf',F6,0,0,100,track=1.2);k=w/a;d,_=text('Nabil Ahnaf',F8,0,0,100,track=1.5,anchor='c');return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({k}) translate(0 34)"><path d="{d}" fill="{Wh}"/></g>'
TG={'A':(600,'Montserrat-600.ttf',True),'B':(642,'Montserrat-700.ttf',True),'C':(744,'Montserrat-700.ttf',False)}
def tiktok(cx,cy,gaya,L=800):
    """baris TikTok ikut bahasa logo: tulisan di tengah, garis emas kiri kanan macam baris AUTOMOBILE; L = lebar SALAM"""
    w,fn,garis=TG[gaya];d,a=text('@salamauto.my',fn,0,0,100,track=5);ic=106;gap=30;full=ic+gap+a;k=w/full
    x,yb=cx-w/2,cy+76*k;t=''
    if garis:
        g=22;ym=yb-27*k;t=f'<path d="M{cx-L/2} {ym-2.4}H{x-g}V{ym+2.4}H{cx-L/2}ZM{cx+w/2+g} {ym-2.4}H{cx+L/2}V{ym+2.4}H{cx+w/2+g}Z" fill="{G}"/>'
    return t+f'<g transform="translate({x} {yb}) scale({k})"><g transform="translate(0 {-35-ic/2}) scale({ic/24})"><path d="{TK}" fill="{Wh}" stroke="{Wh}" stroke-width=".5" stroke-linejoin="round"/></g><g transform="translate({ic+gap} 0)"><path d="{d}" fill="{Wh}"/></g></g>'
def rend(svg,W,H,o):
    open(o+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{svg}</svg>')
    subprocess.run(['node','rsvg.cjs',os.path.abspath(o+'.svg'),o+'.png',str(W),str(H),'1'],check=True);return cv2.imread(o+'.png',-1).astype(np.float32)/255
def emas(c):
    """tukar emas pucat katalog -> emas logo #e2aa45, kekalkan bayang kain"""
    h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);w=np.clip((h[:,:,1]-.24)/.12,0,1)*np.clip((h[:,:,2]-.10)/.1,0,1)*((h[:,:,0]>22)&(h[:,:,0]<62))
    g=h.copy();g[:,:,0]=38.6;g[:,:,1]=np.clip(h[:,:,1]*1.62,0,.80);g[:,:,2]=np.clip(h[:,:,2]*1.06,0,1);w=cv2.GaussianBlur(w.astype(np.float32),(0,0),1)[:,:,None]
    return c*(1-w)+cv2.cvtColor(g.astype(np.float32),cv2.COLOR_HSV2BGR)*w
def warna(n,c,side,p):
    """tukar setiap design ke warna Salam (hitam, kelabu arang, emas logo) supaya yang dibanding cuma design"""
    H,W=c.shape[:2];yy,xx=np.mgrid[0:H,0:W];h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);V=h[:,:,2]
    leher=(yy<H*.24)&(abs(xx-W/2)<W*.16)&(side=='f')
    if n=='BS25069':                             # paip putih bahu -> emas
        k=.8*W/1200;d=V-cv2.GaussianBlur(V,(0,0),14);w=np.zeros((H,W),np.float32)
        for P in ([(372,103),(300,165),(240,228),(200,280),(165,340),(145,385),(133,430),(132,472)],[(832,90),(900,150),(960,215),(1010,285),(1050,350),(1075,405),(1090,465)]):
            P=np.array(P,float)*k+[W*.1,H*.05]
            if side=='b': P[:,0]=W-1-P[:,0]
            Y=np.arange(int(P[0,1]),int(P[-1,1]));X=np.interp(Y,P[:,1],P[:,0]);r=np.arange(-14,15)
            q=np.array([d[y,np.clip((x+r).astype(int),0,W-1)] for x,y in zip(X,Y)]).clip(0)+1e-4;q=q**2;f=(q*r).sum(1)/q.sum(1)
            f=np.convolve(np.pad(f,30,'edge'),np.ones(61)/61,'valid');X=X+f
            cv2.polylines(w,[np.round(np.stack([X,Y],1)*16).astype(np.int32)],False,1.,9,cv2.LINE_AA,4)
        if side=='b': w*=(cv2.imread(f'kosong_{n}_b.png',-1)[:,:,3]>0)
        w=cv2.GaussianBlur(w,(0,0),1)[:,:,None]
        g=np.array([0x45,0xaa,0xe2],np.float32)/255*np.clip(.55+cv2.GaussianBlur(V,(0,0),6)*1.1,0,.97)[:,:,None];return c*(1-w)+g*w
    if n=='BS24600': w=(V>.42)&(h[:,:,1]<.2)&(yy>H*.55)
    elif n=='BS25127':
        k=.4*W/1200;P=np.array([(-50,0),(1056,0),(1056,196),(890,415),(800,620),(755,780),(722,1130),(692,1240),(690,1560),(-50,1720)],float)*k+[0,H*.05]
        m=np.zeros((H,W),np.uint8)
        for Q in (P,np.stack([W-1-P[:,0],P[:,1]],1)): cv2.fillPoly(m,[Q.astype(np.int32)],1)
        w=np.clip((V-.24)/.1,0,1)*np.clip((.46-h[:,:,1])/.06,0,1)*m
    else: w=np.zeros((H,W),bool)
    w=cv2.GaussianBlur(w.astype(np.float32),(0,0),1.3)[:,:,None];c=c*(1-w)+(V[:,:,None]**1.25*np.array([.262,.25,.245],np.float32))*w
    return emas(c.astype(np.float32))
def kain(c,seed=3):
    r=np.random.default_rng(seed);n=cv2.GaussianBlur(r.normal(0,1,c.shape[:2]).astype(np.float32),(0,0),.9);n/=n.std()
    yy,xx=np.mgrid[0:c.shape[0],0:c.shape[1]];k=np.sin(xx*np.pi/3)*np.sin(yy*np.pi/3+(xx//6%2)*np.pi/2)   # rajut halus jersi
    Y=c.mean(2);return c*(1+(.018*n+.02*k)[:,:,None])+(.0035*n)[:,:,None]*(Y[:,:,None]<.5)
PILIH='B'
def go(n,side,gold=False,gaya=None,out=None):
    gaya=gaya or PILIH
    z=cv2.imread(f'kosong_{n}_{side}.png',-1).astype(np.float32)/255;a=z[:,:,3:];c=z[:,:,:3];p=json.load(open(f'pos_{n}.json'));H,W=c.shape[:2]
    if gold: c=warna(n,c,side,p).astype(np.float32)
    if side=='f':
        x,y=p['logo'];u,v=p['nama'];s=lg(x,y,300,('mark','salam','auto'),15,622,4)+nm(u,(v+y)/2,278,-3.5)
    else:
        x,y=p['belakang'];y+=95;w=800;h=w*671/1008;s=lg(x,y+h/2,w,('mark','salam','auto','tag'),15,686)+tiktok(x,y+h+62,gaya)
    A=rend(s,W,H,f'art_{n}_{side}');Y=cv2.cvtColor(c.astype(np.float32),cv2.COLOR_BGR2GRAY)
    al=A[:,:,3:];b=cv2.GaussianBlur(Y,(0,0),22);m=al[:,:,0]>.5;sh=1+(np.clip(b/np.median(b[m]),.55,1.35)-1)*.45
    if side=='b': yy=np.arange(H)[:,None];t=np.clip((yy-(y+h+20))/40,0,1);sh=sh*(1-t)+np.maximum(sh,1.0)*t      # teks TikTok putih penuh
    c=c*(1-al)+(A[:,:,:3]*.965*sh[:,:,None]).clip(0,1)*al
    c=kain(c.clip(0,1)**.90);o=np.dstack([c.clip(0,1),a]);cv2.imwrite(out or f'siap_{n}_{side}{"_emas" if gold else ""}.png',(o*255).round().astype(np.uint8))
if __name__=='__main__':
    for n in sys.argv[1:]:
        for s in 'fb':
            go(n,s,True)
