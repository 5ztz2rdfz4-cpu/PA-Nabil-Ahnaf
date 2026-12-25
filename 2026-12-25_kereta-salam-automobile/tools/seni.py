import re,subprocess,cv2,numpy as np,segno
from scipy.interpolate import PchipInterpolator,CubicSpline
from brand import logo,text
G,Wh,CH='#e2aa45','#ffffff','#41444a'
TK=re.search(r' d="([^"]+)"',open('../npm/si/package/icons/tiktok.svg').read()).group(1)
URL='salamautomobile.github.io'
def lg(cx,top,w,parts=('mark','salam','auto','tag'),h0=15):
    k=w/1008;return f'<g transform="translate({cx} {top}) scale({k}) translate(-520 {-h0})">{logo(G,Wh,parts)}</g>'
def lgh(w,tag=True): return w/1008*(671 if tag else 607)
def ik(kind,x,yc,s):
    if kind=='tt': return f'<g transform="translate({x} {yc-s/2}) scale({s/24})"><path d="{TK}" fill="{Wh}" stroke="{Wh}" stroke-width=".5" stroke-linejoin="round"/></g>'
    return f'<g transform="translate({x} {yc-s/2}) scale({s/24})" fill="none" stroke="{Wh}" stroke-width="2.1"><circle cx="12" cy="12" r="10.6"/><ellipse cx="12" cy="12" rx="4.7" ry="10.6"/><path d="M1.6 12H22.4M3.1 6.6H20.9M3.1 17.4H20.9" stroke-width="1.8"/></g>'
def baris(kind,s,cx,yc,L,garis=0):
    """ikon + tulisan tepat selebar L; garis = panjang garis emas kiri kanan macam baris AUTOMOBILE"""
    d,a=text(s,'Montserrat-700.ttf',0,0,100,track=1);ic=104;gap=32;g=0;W=L-2*garis if garis else L;k=W/(ic+gap+a);x=cx-W/2
    t=ik(kind,x,yc,ic*k)+f'<g transform="translate({x+(ic+gap)*k} {yc+35.5*k}) scale({k})"><path d="{d}" fill="{Wh}"/></g>'
    if garis:
        h=L*.0055;q=L*.032;t+=f'<path d="M{cx-L/2} {yc-h/2}H{x-q}V{yc+h/2}H{cx-L/2}ZM{x+W+q} {yc-h/2}H{cx+L/2}V{yc+h/2}H{x+W+q}Z" fill="{G}"/>'
    return t,ic*k
def kontak(x0,ya,yb,L):
    """TikTok + website: ikon sama besar, huruf sama besar, rata kiri, tiada garis"""
    d,a=text(URL,'Montserrat-700.ttf',0,0,100,track=1);d,b=text('@salamauto.my','Montserrat-700.ttf',0,0,100,track=1);w=L*(b+136)/(a+136)
    return baris('tt','@salamauto.my',x0+w/2,ya,w)[0]+baris('web',URL,x0+L/2,yb,L)[0]
def tag(cx,yb,w): return f'<path d="{text("YOUR TRUSTED AUTOMOTIVE PARTNER","Montserrat-600.ttf",cx-w/2,yb,w*.0405,width=w)[0]}" fill="{Wh}"/>'
QR=segno.make('https://salamautomobile.github.io/',error='q',micro=False)
def qr(x,y,w,label=True):
    m=[list(r) for r in QR.matrix];n=len(m);q=w*.075;c=(w-2*q)/n;h=w*(1.17 if label else 1);d=''.join(f'M{x+q+i*c:.3f} {y+q+j*c:.3f}h{c*1.01:.3f}v{c*1.01:.3f}h{-c*1.01:.3f}z' for j,r in enumerate(m) for i,v in enumerate(r) if v)
    t=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.05}" fill="#fff"/><path d="{d}" fill="#0c0d0f"/>'
    if label: t+=f'<path d="{text("Scan Website Kami","Montserrat-700.ttf",x+w/2,y+w*1.09,w*.092,width=w*.85,anchor="c")[0]}" fill="#0c0d0f"/>'
    return t
BZ=np.array([(470,8),(2411,149),(2360,-450),(3325,-672)],float)
def pita(off0,off1,tebal=78,n=220,B=BZ,t0=0,t1=1):
    """jalur bertirus ikut satu lengkung S (bahasa jalan dalam huruf S logo)"""
    t=np.linspace(t0,t1,n)[:,None];p=(1-t)**3*B[0]+3*(1-t)**2*t*B[1]+3*(1-t)*t*t*B[2]+t**3*B[3]
    d=3*(1-t)**2*(B[1]-B[0])+6*(1-t)*t*(B[2]-B[1])+3*t*t*(B[3]-B[2]);d/=np.linalg.norm(d,axis=1,keepdims=True);N=np.stack([-d[:,1],d[:,0]],1)
    u=np.linspace(0,1,n);w=(np.sin(np.pi*u**1.25)**.85*tebal)[:,None]
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in np.vstack([p+N*w*off0,(p+N*w*off1)[::-1]]))+'Z'
def corak(m=1):
    s=f'<path d="{pita(-.92,-.58)}" fill="{CH}"/><path d="{pita(-.5,.40)}" fill="{G}"/><path d="{pita(.54,.67)}" fill="{Wh}"/>'
    return s if m>0 else f'<g transform="scale(-1 1)">{s}</g>'
LOGO=(975,-540,650);KON=(2004.5,-528,-406,885);QS=(1562,-344,190)
def sisi(kiri=True,bahagian=('corak','logo','kontak','qr')):
    m=1 if kiri else -1;s=''
    if 'corak' in bahagian: s+=corak(m)
    if 'logo' in bahagian:
        x,y,w=LOGO;s+=lg(m*x,y,w,('mark','salam','auto'))+tag(m*x,y+lgh(w,False)+w*.062,w)
    if 'kontak' in bahagian:
        x,a,b,L=KON;s+=kontak(m*x-L/2,a,b,L)
    if 'qr' in bahagian:
        x,y,w=QS;s+=qr(x if kiri else -x-w,y,w)
    return s
def rend(s,x,y,w,h,k,o):
    open(o+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}">{s}</svg>')
    subprocess.run(['node','svg.cjs',o+'.svg',o+'.png',str(w),str(h),str(k)],check=True);return cv2.imread(o+'.png',-1)
