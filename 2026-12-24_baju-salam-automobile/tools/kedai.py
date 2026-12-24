# PDF untuk kedai: seni sulaman kemeja sahaja (logo, nama, tulisan belakang), vektor, saiz sebenar.
import sys;sys.argv=['x','kemeja_none'] if False else ['x']
from brand import logo,text
from designer import page,b64
GD,WH,BD,BH,BT='#e2aa45','#f4f3ef','#2e2f32','#1f2022','#3a3b40'
LW,NW,BW=100,100,280                                   # lebar sebenar (mm)
def art_logo(x,y,w):                                    # x,y = kiri atas
    k=w/1007.1;return f'<g transform="translate({x} {y}) scale({k}) translate(-16.3 -15.6)">{logo(GD,WH,("mark","salam","auto"))}</g>',606.4*k
def art_name(x,y,w):
    d,_=text('Nabil Ahnaf','Archivo-Exp600.ttf',0,0,26,track=26*.012,anchor='c');k=w/177.5
    return f'<g transform="translate({x} {y}) scale({k}) translate(87.7 19.1)"><path d="{d}" fill="{WH}"/></g>',19.4*k
def art_back(x,y,w):
    k=w/1007.1;g=f'<g transform="translate({x} {y}) scale({k}) translate(-16.3 -433.7)">{logo(GD,WH,("salam","auto"))}</g>'
    T='Your Trusted Automotive Partner';_,a=text(T,'Archivo-Exp500.ttf',0,0,100,track=1.5);z=w/a*100
    b=y+w*157/520;d,_=text(T,'Archivo-Exp500.ttf',x+w/2,b,z,track=z*.015,anchor='c');return g+f'<path d="{d}" fill="{WH}"/>',w*157/520
def bar(x,y): return f'<path d="M{x} {y-1.5}V{y+1.5}M{x} {y}H{x+50}M{x+50} {y-1.5}V{y+1.5}" stroke="#9a9fa8" stroke-width=".35" fill="none"/>'
def pg(bg,svg,labels):
    t=''.join(f'<{e} style="left:{x}mm;top:{y}mm">{s}</{e}>' for e,x,y,s in labels)
    return f'<section style="background:{bg}"><svg viewBox="0 0 297 210">{svg}</svg>{t}</section>'
chip=lambda c:f'<i style="background:{c}"></i>'
warna=chip(GD)+'Emas '+GD.upper()+'&emsp;'+chip(WH)+'Putih '+WH.upper()
css=f"""@font-face{{font-family:Ar;src:url(data:font/ttf;base64,{b64(open('Archivo-Exp600.ttf','rb').read())})}}
@font-face{{font-family:Am;src:url(data:font/ttf;base64,{b64(open('Archivo-Exp500.ttf','rb').read())})}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:Am;color:#f4f3ef;-webkit-print-color-adjust:exact}}
section{{width:297mm;height:210mm;position:relative;overflow:hidden;break-after:page}}section:last-child{{break-after:auto}}.t{{color:#16181c;background:#d8dbde}}
svg,img{{position:absolute;inset:0;width:297mm;height:210mm}}h1,p{{position:absolute;white-space:nowrap}}
h1{{font:600 15pt Ar;letter-spacing:-.01em}}p{{font-size:10pt;color:#c9ccd2;line-height:1.5}}.t p{{color:#3f444d}}
table{{position:absolute;left:118mm;top:30mm;width:167mm;border-collapse:collapse}}td{{padding:0;height:30.5mm;vertical-align:middle;border-top:.25mm solid #b4b9bf}}tr:first-child td{{border-top:0}}
td:first-child{{width:30mm}}b{{display:block;width:23mm;height:23mm;border-radius:2mm}}h2{{font:600 11.5pt Ar;letter-spacing:-.005em}}td span{{display:block;font-size:9pt;color:#3f444d;margin-top:1mm;line-height:1.4}}
td:last-child{{width:56mm;font-size:9.5pt;line-height:1.55;color:#16181c;white-space:nowrap}}td:last-child em{{font-style:normal;display:inline-block;width:16mm;color:#5b616b}}
i{{display:inline-block;width:4mm;height:4mm;border-radius:50%;margin-right:1.6mm;vertical-align:-.7mm}}"""
# depan: logo kiri, nama kanan, poket bawah nama (dilihat dari depan); jarak ikut design
import re as _re
from compose import ppath,PX,PY,PWD,PHT
MMU=115/PWD                                             # mm bagi satu unit design (poket 11.5 cm)
lx,nx=28,172;ny=57                                     # ny = garis dasar nama
l,lh=art_logo(lx,62,LW);n,nh=art_name(nx,ny-NW*19.1/177.5,NW)
px=nx+NW/2;py=ny+(PY-700)*MMU
pk=f'<g transform="translate({px} {py}) scale({MMU}) translate({-PX} {-PY})" fill="none" stroke="#8b9099"><path d="{ppath()}Z" stroke-width=".7"/><path d="{ppath(4.5,1)}M{PX-PWD/2+5} {PY+44}H{PX+PWD/2-5}" stroke-width=".5" stroke-dasharray="4 2.4"/></g>'
b,bh=art_back(8.5,62,BW)
foot=[('p',12,190,warna),('p',235,190,'Skala Sebenar: 5 cm')]
h=f'<!doctype html><meta charset=utf-8><title>Sulaman Kemeja Salam Automobile</title><style>{css}</style>'
foot1=[('p',12,190,warna),('p',100,190,'Skala Sebenar: 5 cm')]
h+=pg(BD,l+n+pk+bar(100,187),[('h1',12,9.5,'Kemeja: Bahagian Depan'),('p',12,17.5,'Kiri Dan Kanan Dilihat Dari Depan Baju'),('p',lx,130,'Logo, Sebelah Kiri<br>Lebar 10 cm'),('p',nx,ny-29,'Nama, Sebelah Kanan, Atas Poket<br>Lebar 10 cm'),('p',px-46,py+58,'Poket, Bawah Nama<br>11.5 cm x 13 cm')]+foot1)
h+=pg(BH,b+bar(235,187),[('h1',12,9.5,'Kemeja: Bahagian Belakang'),('p',8.5,62+bh+9,'Tengah Belakang, Atas Garis Emas<br>Lebar 28 cm')]+foot)
im=page(('','kemeja_f_gelap','kemeja_b_gelap'))
h+=f'<section class="t"><img src="{im}"><h1 style="left:12mm;top:9.5mm">Kedudukan Pada Baju</h1><p style="left:7.5mm;width:138mm;top:195.5mm;text-align:center">Depan</p><p style="right:7.5mm;width:138mm;top:195.5mm;text-align:center">Belakang</p></section>'

import io
from PIL import Image
def kod(c):
    r=tuple(int(c[i:i+2],16) for i in(1,3,5));m=max(r)/255;k=[round(100*(1-v/255/m)) for v in r]+[round(100*(1-m))]
    return c.upper(),' '.join(map(str,r)),' '.join(map(str,k))
W=[(BD,'Arang','Kain badan, lengan dan poket'),(BH,'Hitam','Kain bahu, kolar dan<br>bahagian atas belakang'),(GD,'Emas','Garis bahu, garis belakang, simbol S<br>dan garis tepi Automobile'),(WH,'Putih Lembut','Nama, tulisan Salam Automobile,<br>simbol A dan tagline'),(BT,'Kelabu Gelap','Butang')]
rows=''
for c,n,u in W:
    x,r,k=kod(c);print(n,x,'RGB',r,'CMYK',k)
    rows+=f'<tr><td><b style="background:{c}"></b><td><h2>{n}</h2><span>{u}</span><td><em>HEX</em>{x}<br><em>RGB</em>{r}<br><em>CMYK</em>{k}'
def baju(n):
    o=io.BytesIO();a=Image.open(f'out/{n}.png').resize((1000,1250),3);a.save(o,'PNG');return 'data:image/png;base64,'+b64(o.getvalue())
im2=''.join(f'<img src="{baju(n)}" style="inset:auto;left:21mm;top:{y}mm;width:72mm;height:90mm">' for n,y in(('kemeja_f_gelap',19),('kemeja_b_gelap',108)))
h+=f'<section class="t">{im2}<h1 style="left:12mm;top:9.5mm">Kod Warna Kemeja</h1><table>{rows}</table><p style="left:118mm;top:190mm;font-size:8.5pt">CMYK ialah anggaran. Padankan benang dan kain dengan kad warna kedai.</p></section>'
open('pdf/kedai.html','w').write(h);print('tinggi mm: logo',round(lh,1),'nama',round(nh,1),'belakang',round(bh,1))
