from geoz import *
G=W+'gen/'; AB=(0,0,1828,1028)
def aer(n,z,cx=.5,cy=.5): return kb(img(G+f'aerial_{n}.png'),z,cx,cy,AB,sharp=.15)
# outro frames (RGBA)
def outro(fr,t):
    i=min(int(round(t*24)),124); a=cv2.imread(V+f'fr/outro_city/{i:04d}.png',-1).astype(np.float32)
    if a.shape[2]==3: return a
    al=a[...,3:]/255; return fr*(1-al)+a[...,:3]*al
def big(fr,t,t0,t1,s,sub,y=700):
    if t<t0 or t>t1: return fr
    i=outc(seg(t,t0,t0+.5)); o=(1-seg(t,t1-.22,t1)); fr=bottom_shade(fr,i*o); im=text(s,800,118,(255,255,255),.0,shadow=14); fr=put(fr,im,96-24-40*(1-i),y-24,o,clip=i); i2=outc(seg(t,t0+.15,t0+.65)); L=int(150*i2)
    if L>2: fr[y+158:y+163,100:100+L]=np.array(GOLD2[::-1],np.float32)*o+fr[y+158:y+163,100:100+L]*(1-o)
    return put(fr,text(sub,500,36,CREAM,.01,shadow=8),100-24-24*(1-i2),y+182-24,i2*o)
def s1(t):
    z=1.02+.035*t/4.8; b=aer('before',z,.5,.5); k=io(seg(t,2.1,2.95))
    if k>0:
        d=aer('done',z,.5,.5); e=-140+(FW+280)*k; sl=(YY-FH/2)*.22; m=np.clip((e-(XX+sl))/26+.5,0,1)[...,None]; b=b*(1-m)+d*m; g=np.exp(-((XX+sl-e)/34)**2)*(1 if k<1 else 0); b=b+g[...,None]*np.array((150,215,255),np.float32)*1.05
    b=big(b,t,.12,2.35,'Sekarang','Ladang di Labu, Negeri Sembilan'); return big(b,t,2.45,4.75,'Akan Datang','Sebuah bandar bernama Salam City')
def s3(t):
    if t<6.8: return master(t*6.95/6.8)
    a=tilt((t-6.8)*1.7/1.45); k=seg(t,8.0,8.4); return fade(a,aer('before',1.02),io(k)) if k>0 else a
PH=(('Tanah dibuka','Tapak dibersihkan, jalan utama dibina',.35,1.6),('Tasik digali','1.55 km² tasik di tengah bandar',1.65,2.95),('Tiang pertama dipacak','Menara, stesen dan masjid naik serentak',3.0,4.55),('Sebuah bandar mula hidup','Salam City siap',4.6,7.55))
def s4(t):
    d1=121/24/1.27; d2=(111/24)/1.27
    def c(n,s): return kb(clip(n,s).astype(np.uint8),1.02+.02*t/7.8,.5,.5,AB)
    if t<d1-.15: fr=c('bina1',t*1.27)
    elif t<d1+.10: fr=fade(c('bina1',min(t*1.27,5.04)),c('bina2',max(0,(t-d1+.15)*1.27)),seg(t,d1-.15,d1+.10))
    else: fr=c('bina2',(t-d1+.15)*1.27)
    e=d1-.15+d2; 
    if t>e-.45: fr=fade(c('bina2',min((t-d1+.15)*1.27,111/24)),kb(img(G+'aerial_done.png'),1.02+.02*t/7.8,.5,.5,AB),io(seg(t,e-.45,e)))
    for a,b,q,r in PH: fr=lower(fr,t,q,r,a,b)
    # progress bar
    k=clamp(t/6.6); o=seg(t,.1,.5)*(1-seg(t,7.4,7.7)); 
    if o>0: y=1026; fr[y:y+4,96:FW-96]=fr[y:y+4,96:FW-96]*(1-.35*o)+255*.35*o; x=96+int((FW-192)*io(k)*.6+(FW-192)*k*.4); fr[y-1:y+5,96:x]=fr[y-1:y+5,96:x]*(1-o)+np.array(GOLD2[::-1],np.float32)*o
    return fr
@functools.lru_cache(8)
def dep(n):
    if n=='masjid': return blob(.47,.52,.26,.30)*.55+np.clip((YY/FH-.45)/.55,0,1)*.45
    if n=='pentadbiran': return np.clip((YY/FH-.30)/.70,0,1)**1.2
    if n=='dakwah': return blob(.22,.86,.30,.28)*.7+np.clip((YY/FH-.45)/.55,0,1)*.3+blob(.0,.35,.22,.5)*.35
    if n=='litar': return blob(.60,.86,.26,.20)*.85+blob(.05,.45,.38,.5)*.55
    if n=='rumah': return blob(.08,.55,.36,.6)*.75+np.clip((YY/FH-.55)/.45,0,1)*.45
S=lambda n:img(G+f'city/{n}.png')
def s5(t): return lower(dolly(S('masjid'),dep('masjid'),.05*io(t/3.8)+.012*t,(.47,.46),1.02+.012*t,(-26+16*t,0)),t,.3,3.5,'Masjid Agung','Di atas pulau, di tengah tasik')
def s6(t):
    k=io(seg(t,.95,2.35)); fr=kb(S('pentadbiran'),1.02+.012*t+.42*k,lerp(.5,.79,k),lerp(.5,.24,k),sharp=.25*k)
    fr=lower(fr,t,.25,1.45,'Pusat Pentadbiran','Seni bina Melayu, gaya baharu'); return lower(fr,t,1.5,2.95,'Pusat Perniagaan','0.96 km² pejabat, menara dan kedai')
def s7(t): return lower(dolly(S('dakwah'),dep('dakwah'),.05+.02*t,(.52,.45),1.03+.010*t,(18-14*t,0)),t,.3,2.95,'Pusat Dakwah','Ilmu, perpustakaan dan komuniti')
def s8(t):
    cc=lambda s:kb(clip('central',s).astype(np.uint8),1.0)
    if t<1.2+.22:
        a=lower(cc(t),t,.25,1.38,'Salam Central','LRT, BRT dan bas di satu tempat')
        return a if t<1.0 else zoomcut(a,transit(t-1.2) if t>1.2 else a,seg(t,.98,1.42),.4,.5)
    if t<3.42: a=transit(t-1.2); return a if t<3.2 else zoomcut(a,a,seg(t,3.18,3.62))
    b=lower(cc(2.35+(t-3.42)),t,3.6,5.95,'Bas ekspres antara bandar','Dari luar sampai terus ke tengah bandar')
    return b if t>3.62 else zoomcut(b,b,seg(t,3.18,3.62))
def leg(fr,t,t0,t1):
    o=seg(t,t0,t0+.3)*(1-seg(t,t1-.15,t1))
    if o>0:
        fr=bottom_shade(fr,o*.8); x=96
        for s,c,d in (('LRT Laluan 1',LN['L1'][1],0),('LRT Laluan 2',LN['L2'][1],.1),('BRT Salam',LN['BRT'][1],.55)):
            q=o*seg(t,t0+d,t0+d+.25); r=fr[964:972,x:x+50]; r*=(1-q); r+=np.array(c[::-1],np.float32)*q; fr=put(fr,text(s,700,34,shadow=6),x+66-24,943-24,q); x+=66+tw(s,700,34)+66
    return fr
_s8=s8
def s8(t): return leg(_s8(t),t,1.36,3.3)
def s9(t): return lower(kb(clip('merdeka',t+.02).astype(np.uint8),1.05+.004*t,.42,.0),t,.3,4.1,'Dataran Merdeka','Laluan perarakan, tiang bendera dan Balai Merdeka')
def s10(t):
    if t<2.62: 
        a=lower(kb(clip('airport',t).astype(np.uint8),1.0),t,.25,2.45,'Lapangan Terbang Antarabangsa','Salam City') if t<2.4 else kb(clip('airport',t).astype(np.uint8),1.0)
        return a if t<2.18 else zoomcut(a,runway(max(t-2.4,0)) if t>2.4 else a,seg(t,2.18,2.62),.5,.5)
    fr=runway(t-2.4); o=seg(t,2.9,3.3)*(1-seg(t,6.3,6.5)); return fr
def s11(t): return lower(dolly(S('litar2'),dep('litar'),.03+.055*t,(.72,.50),1.02+.02*t,(0,0)),t,.25,2.95,'Litar Salam','5.84 km, untuk hari litar dan perlumbaan')
def s12(t): return lower(kb(dolly(S('rumah2'),dep('rumah'),.02+.022*t,(.72,.50),1.0,(0,0)).clip(0,255).astype(np.uint8),1.045+.004*t,.48,.44),t,.3,3.75,'Taman perumahan','Setiap taman ada masjid sendiri')
def s13(t): return aer('done',1.12-.05*outc(clamp(t/2.6)),.5,.52)
CUT=[(0,s1),(4.8,zoom),(13.2,s3),(21.6,s4),(29.4,s5),(33.0,s6),(36.0,s7),(39.0,s8),(45.0,s9),(49.2,s10),(55.8,s11),(58.8,s12),(62.4,s13)]
TR={4.8:('star',.5,.46),29.4:('zoom',.52,.44),33.0:('star',.47,.42),36.0:('zoom',.9,.3),39.0:('star',.5,.45),45.0:('star',.62,.5),49.2:('zoom',.5,.45),55.8:('star',.5,.5),58.8:('zoom',.6,.6),62.4:('star',.72,.52)}
OUT=64.3; END=69.8; PRE,POST=.22,.33
def frame(t):
    if t>=OUT+.62: fr=np.zeros((FH,FW,3),np.float32); return outro(fr,t-OUT)
    i=max(j for j,(a,_) in enumerate(CUT) if t>=a-1e-6); a,f=CUT[i]
    fr=None
    for c,(m,cx,cy) in TR.items():
        if c-PRE<t<c+POST:
            j=[q for q,(b,_) in enumerate(CUT) if b==c][0]; k=(t-c+PRE)/(PRE+POST); A=CUT[j-1][1]; b0=CUT[j-1][0]; B=CUT[j][1]
            if m=='star': fr=starwipe(A(min(t,c+POST)-b0),B(max(t-c,0)),k,cx,cy)
            else: x=A(t-b0) if k<.5 else B(max(t-c,0)); fr=zoomcut(x,x,k,cx,cy)
            break
    if fr is None: fr=f(t-a)
    fr=grade(fr); fr=tag(fr,t,.78*seg(t,.4,.9)*(1-seg(t,OUT-.1,OUT+.2)))
    if t<.25: fr*=.35+.65*seg(t,0,.25)
    return outro(fr,t-OUT) if t>=OUT else fr
if __name__=='__main__':
    if sys.argv[1]=='pv':
        ts=[float(x) for x in sys.argv[3:]]; preview(frame,ts,V+sys.argv[2],cols=3,w=960)
    else: render(frame,0,END,V+'out/city')
