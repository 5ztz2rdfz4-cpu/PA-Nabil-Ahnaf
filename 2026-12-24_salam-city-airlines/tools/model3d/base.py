import cairosvg,json,cv2,numpy as np,re,sys
S='/tmp/claude-0/s/000635512905/scratchpad/'
s=open(S+'hf/film/assets/data.js').read(); L=json.JSONDecoder().raw_decode(s[s.index('window.LOGO=')+12:])[0]
W,H=8192,1024; kx=W/1917; ky=H/175.6; X=lambda x:(x-44)*kx; Y=lambda y:(y-284.2)*ky
from svgpathtools import parse_path
def bb(d): b=parse_path(d).bbox(); return b
def cr(p):
    d=f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(len(p)-1):
        a=p[max(i-1,0)];b=p[i];c=p[i+1];e=p[min(i+2,len(p)-1)]; d+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d
def band(u,l,f): 
    a=[(X(x),Y(y)) for x,y in u]; b=[(X(x),Y(y)) for x,y in l][::-1]; return f'<path d="{cr(a)}L{b[0][0]:.1f} {b[0][1]:.1f}{cr(b)[cr(b).index("C"):]}Z" fill="{f}"/>'
Wd=' '.join(w['d'] for w in L['W']); xs=[bb(w['d']) for w in L['W']]; wx0=min(b[0] for b in xs); wx1=max(b[1] for b in xs); wy0=min(b[2] for b in xs); wy1=max(b[3] for b in xs); ab=bb(L['air']); print('W',wx0,wx1,wy0,wy1,'air',ab)
def text(flip=False):
    # wordmark as on every other picture of this livery: SALAM 308-902 / 313-373, AIRLINES below left, gold line
    f=lambda x:(2*605-x) if flip else x
    def place(d,b,x0,x1,y0,y1,c):
        sx=(x1-x0)/(b[1]-b[0]); sy=(y1-y0)/(b[3]-b[2])
        if flip: x0m,sxm=f(x0),-sx
        else: x0m,sxm=x0,sx
        return f'<path transform="translate({X(x0m):.2f} {Y(y0):.2f}) scale({sxm*kx:.5f} {sy*ky:.5f}) translate({-b[0]:.3f} {-b[2]:.3f})" d="{d}" fill="{c}"/>'
    o=place(Wd,(wx0,wx1,wy0,wy1),310,900,313.5,372.5,'#14235c')+place(L['air'],ab,312,590,389,406,'#14235c')
    a,b=sorted((f(604),f(722))); return o+f'<rect x="{X(a):.1f}" y="{Y(396):.1f}" width="{(b-a)*kx:.1f}" height="{3*ky:.1f}" fill="url(#g)"/>'
def body(flip):
    o=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e3b25a"/><stop offset=".5" stop-color="#cf9a44"/><stop offset="1" stop-color="#e8bd68"/></linearGradient><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#f3f5f9"/><stop offset="1" stop-color="#e3e7ee"/></linearGradient><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16276a"/><stop offset="1" stop-color="#101d50"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#b)"/>'
    nv=[(1215,466),(1330,458),(1430,436),(1510,396),(1580,344),(1650,280)]
    o+=f'<path d="{cr([(X(x),Y(y)) for x,y in nv])}L{W} {Y(280)}L{W} {H+20}L{X(1215)} {H+20}Z" fill="url(#n)"/>'
    o+=band([(1130,452),(1240,441),(1350,415),(1440,372),(1510,322),(1552,280)],[(1160,466),(1290,456),(1400,430),(1490,388),(1570,335),(1636,280)],'url(#g)')
    o+=band([(1090,437),(1210,424),(1320,398),(1410,357),(1480,309),(1514,280)],[(1090,440),(1212,430),(1325,404),(1417,364),(1488,316),(1528,280)],'#16276a')
    return o
def fit(flip):
    o=''
    def door(x,dark,h=(318,386)): 
        c='#c7cfe0' if dark else '#a3adbf'; w=26; r=f'<rect x="{X(x-w/2):.1f}" y="{Y(h[0]):.1f}" width="{w*kx:.1f}" height="{(h[1]-h[0])*ky:.1f}" rx="16" fill="none" stroke="{c}" stroke-width="7"/>'
        return r+f'<rect x="{X(x-3):.1f}" y="{Y(345):.1f}" width="{6*kx:.1f}" height="{9*ky:.1f}" rx="10" fill="#1b2433"/>'+f'<rect x="{X(x-9):.1f}" y="{Y(362):.1f}" width="{18*kx:.1f}" height="{3*ky:.1f}" rx="4" fill="{c}"/>'
    D=[(241,0),(633,0),(1190,0),(1616,1)]; p=15.57; x=270
    while x<1590:
        if all(abs(x-d[0])>21 for d in D):
            nav=x>1575-0 or (x>1478 and x<1500 and 0); fr='#b9c2d2' if x<1560 else '#8d9bc0'
            o+=f'<rect x="{X(x-4.4):.1f}" y="{Y(348.6):.1f}" width="{8.8*kx:.1f}" height="{12.2*ky:.1f}" rx="17" fill="{fr}"/><rect x="{X(x-3.3):.1f}" y="{Y(349.8):.1f}" width="{6.6*kx:.1f}" height="{9.8*ky:.1f}" rx="13" fill="#151c2b"/><rect x="{X(x-3.3):.1f}" y="{Y(349.8):.1f}" width="{6.6*kx:.1f}" height="{3.4*ky:.1f}" rx="13" fill="#33405c"/>'
        x+=p
    for d,k in D: o+=door(d,k)
    for x in (150,300,470,700,860,1050,1260,1420,1560,1700): o+=f'<rect x="{X(x):.1f}" y="0" width="2.6" height="{H}" fill="{"#fff" if x>1640 else "#22304f"}" opacity=".16"/>'
    for y in (300,425): o+=f'<rect x="0" y="{Y(y):.1f}" width="{W}" height="2.4" fill="#22304f" opacity=".10"/>'
    for x,y in ((330,440),(334,440),(470,446),(560,441),(700,438)): o+=f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="9" height="14" fill="#5b6880" opacity=".8"/>'
    return o
for fl,n in ((0,'base_body'),(1,'baseR_body')):
    sv=body(fl)+text(fl)+fit(fl)+'</svg>'; cairosvg.svg2png(bytestring=sv.encode(),write_to=f'liv/{n}.png',output_width=W,output_height=H)
# fin: drawn flat in photo space, then sheared into the fin rectangle
k=8; fx0,fy0,fw,fh=1600,20,420,310
gd=''.join(f'<path d="{d}"/>' for d in L['gold']); ad=''.join(f'<path d="{d}"/>' for d in L['A']); bs=[bb(d) for d in L['gold']+L['A']]; b=(min(q[0] for q in bs),max(q[1] for q in bs),min(q[2] for q in bs),max(q[3] for q in bs)); print('mark',b)
def fin(flip):
    lw=158; sc=lw/(b[1]-b[0]); lh=(b[3]-b[2])*sc; cx,cy=1871,182
    tr=f'translate({(cx-fx0)*k} {(cy-fy0)*k}) scale({(-1 if flip else 1)*sc*k} {sc*k}) translate({-(b[0]+b[1])/2} {-(b[2]+b[3])/2})'
    o=f'<svg xmlns="http://www.w3.org/2000/svg" width="{fw*k}" height="{fh*k}"><defs><linearGradient id="n" x1="0" y1="0" x2="1" y2=".4"><stop offset="0" stop-color="#1a2d78"/><stop offset=".55" stop-color="#14235f"/><stop offset="1" stop-color="#101c4e"/></linearGradient><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{b[0]}" y1="{b[3]}" x2="{b[1]}" y2="{b[2]}"><stop offset="0" stop-color="#b9822f"/><stop offset=".35" stop-color="#e9bf6b"/><stop offset=".65" stop-color="#cf9a44"/><stop offset="1" stop-color="#f0cd80"/></linearGradient></defs><rect width="100%" height="100%" fill="url(#n)"/>'
    P=lambda x,y:f'{(x-fx0)*k:.0f} {(y-fy0)*k:.0f}'
    o+=f'<path d="M{P(1948,58)}L{P(1848,300)}M{P(1948,58)}L{P(1985,62)}M{P(1900,176)}L{P(1945,180)}" stroke="#8ea0d8" stroke-opacity=".30" stroke-width="5" fill="none"/>'
    return o+f'<g transform="{tr}"><g fill="url(#g)" fill-rule="evenodd">{gd}</g><g fill="#fff" fill-rule="evenodd">{ad}</g></g></svg>'
from tex import C
c=C['base']; A,Bt,D,Lw=[np.array(p,float) for p in c['fin']]; n=2048; tt=(np.arange(n)+.5)/n; y=A[1]+(D[1]-A[1])*tt; le=A[0]+(Lw[0]-A[0])*(y-A[1])/(Lw[1]-A[1]); te=Bt[0]+(D[0]-Bt[0])*(y-Bt[1])/(D[1]-Bt[1]); u=(np.arange(n)+.5)/n
for fl,nm in ((0,'base_fin'),(1,'baseR_fin')):
    im=cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=fin(fl).encode()),np.uint8),1); xx=le[:,None]+(te-le)[:,None]*u[None]; yy=np.repeat(y[:,None],n,1)
    cv2.imwrite(f'liv/{nm}.png',cv2.remap(im,((xx-fx0)*k).astype(np.float32),((yy-fy0)*k).astype(np.float32),cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE))
nac='<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="512"><defs><linearGradient id="n" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#17296f"/><stop offset="1" stop-color="#111f56"/></linearGradient></defs><rect width="1024" height="512" fill="url(#n)"/><rect width="70" height="512" fill="#c9ced6"/><rect x="70" width="60" height="512" fill="#d6a24c"/><rect x="560" width="3" height="512" fill="#7f90c8" opacity=".5"/><rect x="560" y="300" width="464" height="3" fill="#7f90c8" opacity=".4"/></svg>'
cairosvg.svg2png(bytestring=nac.encode(),write_to='liv/base_nac.png')
r=np.vstack([cv2.resize(cv2.imread('liv/base_body.png'),(2000,250),interpolation=cv2.INTER_AREA),cv2.resize(cv2.imread('liv/baseR_body.png'),(2000,250),interpolation=cv2.INTER_AREA)]); f=np.hstack([cv2.resize(cv2.imread(f'liv/{q}_fin.png'),(500,500)) for q in ('base','baseR')]+[cv2.resize(cv2.imread('liv/base_nac.png'),(1000,500))]); cv2.imwrite('_b.jpg',np.vstack([r,f]))
