import sys; sys.path.insert(0,'/tmp/claude-0/s/000635512905/scratchpad/gen/v2')
from kit import *
def lum(a): return a@np.array([.114,.587,.299],np.float32)
def hinge(L,R,y0,y1,u,col1='#000',col2='#fff',o1=.38,o2=.16):
    P=lambda y,k:(np.polyval(L,y)*(1-k)+np.polyval(R,y)*k); a,b=P(y0,u),P(y1,u-.0)
    return f"<path d='M{a:.1f} {y0}L{b:.1f} {y1}' stroke='{col1}' stroke-opacity='{o1}' stroke-width='.9'/><path d='M{a+.95:.1f} {y0}L{b+.95:.1f} {y1}' stroke='{col2}' stroke-opacity='{o2}' stroke-width='.6'/>"
def finbasis(L,R):
    def f(x,y): l=L[0]*y+L[1]; r=R[0]*y+R[1]; u=(x-l)/(r-l); v=(y-200)/100; return np.stack([np.ones_like(u),u,u*u,u**3,v,v*u,v*v],-1)
    return f
def hajj():
    a=up(O+'hajj.png'); L,R=edges(a,95,215)
    lead=[(np.polyval(L,y)+o,y) for y,o in ((86,12),(100,10),(140,10),(180,10),(215,10),(236,9))]
    top=[(1903,74.5),(1911,72.4),(1930,71),(1974.5,69.6)]
    reg=lead[::-1]+top+[(np.polyval(R,y)-1.6,y) for y in (80,200,328)]+[(1893.5,329.2),(1862,324.6),(1825,318),(1775,312.4),(1730,308.6),(1700,306.4),(1666,304),(1650,303)]+[(1671.5,299),(1690,291.4),(1708,278.6),(1726.5,262.6),(1740.5,248)]
    m=poly(reg,.35); hsv=cv2.cvtColor(np.clip(a/255,0,1),cv2.COLOR_BGR2HSV); g=(hsv[...,0]>135)&(hsv[...,0]<185)&(hsv[...,1]>.55)&(lum(a)>32)&(lum(a)<95); g=cv2.erode(g.astype(np.uint8),np.ones((5,5)))>0
    q=surf(a,m,g&(YN<300)&(XN>1760),finbasis(L,R)); 
    # soft studio sheen along the leading third, as on the other tails
    l=L[0]*YN+L[1]; r=R[0]*YN+R[1]; u=(XN-l)/(r-l); sh=np.exp(-((u-.26)/.10)**2)*np.clip((YN-80)/60,0,1)*np.clip((312-YN)/50,0,1); q=q+sh[...,None]*np.array([13,17,12],np.float32)
    a=mix(a,q,m)
    # fin root line
    w=150; dx,y,gl,gr,ms=centre('salam-airlines_on-dark_mark',w,221,L,R); print('hajj gaps',round(gl,1),round(gr,1),'mass off',round(ms,1))
    s,_=logo('salam-airlines_on-dark_mark',dx+2.5,y,w)
    a=over(a,art(hinge(L,R,71,322,.63)+hinge(L,R,150,316,.50,o1=.2,o2=.07)+"<path d='M1650 303C1690 305 1730 309 1775 313S1862 325 1895 330.4' fill='none' stroke='#001a12' stroke-opacity='.55' stroke-width='1.1'/>"+s,'a_hajj'))
    # stabiliser cut-out plate: same green as the body around it
    b=a.copy(); pl=[(1787,360),(1789,350),(1794,344.5),(1803,342),(1815,345),(1836,350.6),(1800,356)]; p2=[(1790,378),(1791,387),(1797,391.5),(1806,391),(1822,384.5),(1845,374.6),(1830,374.4),(1800,376)]
    return a,L,R,(pl,p2)
def city():
    a=up(O+'city.png'); L,R=edges(a,95,250)
    # paint the whole fin fresh: old logo, dark halo and stray marks go
    P=[(np.polyval(L,y)+3.0,y) for y in (100,150,200,250)][::-1]+[(1901,92.6),(1905,91.6),(1993.8,91.4)]+[(np.polyval(R,y)-1.6,y) for y in (96,200,338)]+[(1892,341.4),(1864,338.6),(1822,336),(1772,331),(1722,327.4),(1690,324.6),(1672,322.6)]+[(1690,311),(1706,298),(1722,281)]
    m=poly(P,.35); hsv=cv2.cvtColor(np.clip(a/255,0,1),cv2.COLOR_BGR2HSV); g=(hsv[...,0]>140)&(hsv[...,0]<185)&(hsv[...,1]>.45)&(lum(a)<82); g=cv2.erode(g.astype(np.uint8),np.ones((5,5)))>0; halo=((XN-1838)/105)**2+((YN-232)/52)**2<1; tr=XN>(np.polyval(R,0)+R[0]*YN-9)
    def B(x,y): l=L[0]*y+L[1]; r=R[0]*y+R[1]; u=(x-l)/(r-l); v=(y-200)/100; return np.stack([np.ones_like(u),u,u*u,u**3,np.exp(-((u-.17)/.07)**2),np.exp(-((u-.17)/.07)**2)*v,v,v*u,v*v],-1)
    q=surf(a,m,g&~halo&~tr,B); a=mix(a,q,m)
    # belly line behind the stabiliser: take out the bump
    ex=np.array([1800,1818.6,1848,1880,1915,1952.7]); ey=np.array([421.2,416.0,408.2,400.0,391.4,382.4]); X=np.arange(1806,1951,.5); Y=np.interp(X,ex,ey); Y=cv2.GaussianBlur(Y.reshape(1,-1).astype(np.float32),(41,1),0)[0]
    reg=list(zip(X,Y))+[(1951,420),(1806,424)]; mb=poly(reg,.3); bg=np.zeros_like(a)
    for i in range(1800*S,1960*S): bg[:,i]=a[430*S:446*S,i].mean(0)
    bg=cv2.GaussianBlur(bg,(0,0),6); n=cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,(HH,WW)).astype(np.float32),(0,0),.9); c=np.clip((X[-1]-XN)/3,0,1); mb=mb*np.clip((XN-1806)/6,0,1)*c; a=mix(a,bg+n[...,None],mb)
    w=146; dx,y,gl,gr,ms=centre('salam-city_on-dark_mark',w,224,L,R); dx+=3; print('city gaps',round(gl,1),round(gr,1),'mass off',round(ms,1),'xy',round(dx,1),round(y,1))
    s,h=logo('salam-city_on-dark_mark',dx,y,w); a=over(a,art(hinge(L,R,92,334,.60)+hinge(L,R,150,330,.47,o1=.22,o2=.08)+"<path d='M1672 322.8C1720 327 1780 331.6 1822 336S1880 340.6 1902 342.6' fill='none' stroke='#001a12' stroke-opacity='.5' stroke-width='1.1'/>"+s,'a_city')); return a,L,R
if __name__=='__main__':
    a,L,R,_=hajj(); view(a,1560,60,460,360,2.6,'_t1.png'); save(a,'hajj')
    c,L,R=city(); view(c,1560,60,460,380,2.6,'_t2.png'); save(c,'city')
    x,y=cv2.imread('_t1.png'),cv2.imread('_t2.png'); h=max(x.shape[0],y.shape[0]); f=lambda i:cv2.copyMakeBorder(i,0,h-i.shape[0],0,8,cv2.BORDER_CONSTANT,value=(255,255,255)); cv2.imwrite('_t.png',np.hstack([f(x),f(y)]))
