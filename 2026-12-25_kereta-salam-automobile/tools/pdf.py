import base64,cv2,numpy as np
from seni import *
import komp
b64=lambda b:base64.b64encode(b).decode();f=lambda n:b64(open(n,'rb').read())
def ft(n,ar,x0=0,x1=1,yc=.5,w=2400):
    i=cv2.imread(f'siap_{n}.png');H,W=i.shape[:2];a,b=int(x0*W),int(x1*W);h=int((b-a)/ar)
    if h>H: h=H;c=(a+b)//2;a=c-int(H*ar/2);b=a+int(H*ar)
    t=int(np.clip(yc*H-h/2,0,H-h));i=i[t:t+h,a:b]
    if i.shape[1]>w: i=cv2.resize(i,(w,int(w/ar)),interpolation=cv2.INTER_AREA)
    return 'data:image/jpeg;base64,'+b64(cv2.imencode('.jpg',i,[1,91])[1].tobytes())
css=f"""@font-face{{font-family:Ar;src:url(data:font/ttf;base64,{f('Ar600.ttf')})}}@font-face{{font-family:Am;src:url(data:font/ttf;base64,{f('Ar500.ttf')})}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:Am;color:#16181c;-webkit-print-color-adjust:exact}}
section{{width:297mm;height:210mm;position:relative;overflow:hidden;background:rgb(216,219,222);break-after:page}}section:last-child{{break-after:auto}}section>*{{position:absolute}}
h1{{font:600 17pt/1.15 Ar;letter-spacing:-.012em;left:12mm;top:9.5mm}}.s{{font-size:9.6pt;line-height:1.5;color:#3f444d;left:12mm;top:18mm;width:273mm}}.c{{font-size:9pt;color:#3f444d}}
h2{{font:600 11.5pt/1.3 Ar}}.k p{{font-size:9.8pt;line-height:1.55;color:#3f444d;margin-top:1.6mm}}img{{display:block}}
table{{border-collapse:collapse}}td{{border-top:.25mm solid #aeb3ba;padding:1.9mm 4mm 1.9mm 0;font-size:9.2pt;line-height:1.45;vertical-align:top}}td:first-child{{font:600 9.4pt/1.45 Ar;width:46mm}}
i{{display:inline-block;width:3.6mm;height:3.6mm;border-radius:50%;margin-right:1.4mm;vertical-align:-.6mm}}"""
im=lambda s,x,y,w,h:f'<img src="{s}" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm">'
cap=lambda t,x,y,w=80:f'<p class="c" style="left:{x}mm;top:{y}mm;width:{w}mm">{t}</p>'
def satu(n,t,s,**k): return f'<section>{im(ft(n,273/169,**k),12,29,273,169)}<h1>{t}</h1><p class="s">{s}</p></section>'
h=f'<!doctype html><html lang="ms"><meta charset=utf-8><title>Design Kereta Salam Automobile</title><style>{css}</style>'
h+=f'<section><h1>Overview: Kereta Salam Automobile</h1><p class="s">Perodua Alza 1.5 AV, GearUp, hitam. Logo di pintu depan, TikTok dan website di pintu belakang, satu jalur emas ikut lengkung huruf S pada logo.</p>'
h+=im(ft('kanan',273/92,0,1,.61),12,29,273,92)+im(ft('f',122/76,yc=.555,w=1800),12,124,122,76)+im(ft('r',148/76,yc=.572,w=1900),137,124,148,76)
h+=cap('Depan',12,201.5)+cap('Belakang',137,201.5)+'</section>'
h+=satu('kanan','Sisi Kanan','Tepat dari tepi. TikTok dan website mula rapat dengan garis tengah pintu, huruf dibesarkan supaya orang dalam kereta sebelah boleh baca.',yc=.60)
h+=satu('kiri','Sisi Kiri','Susunan sama macam sebelah kanan, jalur dicermin supaya sentiasa naik ke arah belakang.',yc=.60)
h+=satu('f','Depan','Logo di bonet, menghadap orang yang berdiri di depan kereta.',yc=.555)
h+=satu('r','Belakang','Logo dan QR di cermin, TikTok dan website di bawah nombor plat. QR sisi nampak sekali.',yc=.5)
h+=satu('depan','Depan Tepat','Dari paras mata, logo di bonet nampak leper sebab bonet memang rebah. Kalau tengok dari atas sikit, bentuknya penuh.',yc=.48)
# QR
z=cv2.imread('siap_r.png');cv2.imwrite('siap_qrz.png',z[375:735,1700:2410])
z=cv2.imread('siap_kiri.png');cv2.imwrite('siap_qrs.png',z[1510:2150,1980:2980])
h+=f'<section><h1>QR Ke Website</h1><p class="s">QR yang sama di cermin belakang dan di kedua-dua sisi. Semua terus buka website.</p>{im(ft("qrz",150/76,w=1900),12,30,150,76)}{im(ft("qrs",119/76,w=1700),166,30,119,76)}'
h+=cap('Cermin Belakang',12,107.5)+cap('Sisi',166,107.5)
K=[('Kenapa Website','Dalam website dah ada butang WhatsApp dan TikTok sekali. Orang scan sekali, dia pilih sendiri nak tengok kereta, tengok video atau terus tanya.'),
('Kenapa Bukan TikTok','@salamauto.my pendek, orang boleh ingat dan cari sendiri. Alamat website panjang, jadi website yang lebih perlukan QR.'),
('Bila Orang Boleh Scan','Masa kereta parking, dari jarak satu dua meter. QR sisi duduk rendah sikit, jadi orang kena tunduk. Masa kereta bergerak, orang baca TikTok dan website.')]
for k,(a,b) in enumerate(K): h+=f'<div class="k" style="left:{12+k*93}mm;top:124mm;width:84mm"><h2>{a}</h2><p>{b}</p></div>'
h+='</section>'
# kedai
import re
def bb(L): return L
h+='<section><h1>Untuk Kedai Sticker</h1><p class="s">Ukuran sebenar dalam mm. Seni vektor SVG saiz sebenar ada sekali dengan fail ni.</p>'
T='font-family="Am" font-size="46" fill="#c9ccd2"'
def dim(x0,x1,y,t,anc='middle'): return f'<path d="M{x0} {y}H{x1}M{x0} {y-16}v32M{x1} {y-16}v32" stroke="#8d939c" stroke-width="4" fill="none"/><text x="{(x0+x1)/2}" y="{y+58}" {T} text-anchor="middle">{t}</text>'
x,y,w=LOGO;kx,ka,kb,kl=KON
h+=f'<svg viewBox="330 -790 3120 1010" style="left:12mm;top:28mm;width:273mm;height:88.4mm;background:#1b1c1f">{sisi(True)}{dim(x-w/2,x+w/2,-600,"")}<text x="{x}" y="-625" {T} text-anchor="middle">Logo {w}</text>{dim(kx-kl/2,kx+kl/2,-640,"")}<text x="{kx}" y="-665" {T} text-anchor="middle">TikTok Dan Website {kl}</text>{dim(470,3325,130,"Jalur 2,855")}</svg>'
dot=lambda c:f'<i style="background:{c}"></i>{c.upper()}'
rows=[('Pintu Depan','Logo penuh dengan tagline, lebar 650'),('Pintu Belakang',f'TikTok dan website, lebar {kl}, rata kiri. QR 190 x 222 di bawahnya'),('Bonet','Logo tanpa tagline, lebar 620, di tengah'),
('Cermin Belakang','Logo dengan tagline, lebar 300. QR 158 x 185, alas putih, jangan kecilkan'),('Boot, Bawah Nombor Plat','TikTok dan website, lebar 745')]
rows2=[('Warna',f'Emas {dot("#e2aa45")}<br>Putih {dot("#ffffff")}<br>Kelabu arang {dot("#41444a")}'),('Jenis Sticker','Vinyl potong ikut bentuk, warna cat kereta kekal. Jalur emas elok guna vinyl gloss.'),('Sebelum Potong','Ukur semula atas kereta sebenar. Kedudukan dalam PDF ni dikira daripada gambar, boleh lari sikit.'),('Peraturan','Tanya JPJ dan PBT dulu tentang sticker iklan pada kereta. Aku tak jumpa peraturan rasmi yang jelas.')]
tb=lambda r,x,w:f'<table style="left:{x}mm;top:121mm;width:{w}mm">'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in r)+'</table>'
h+=tb(rows,12,130)+tb(rows2,154,131)+'</section>'
open('kereta.html','w').write(h)
import os;os.makedirs('svg',exist_ok=True)
def sv(n,b,s): 
    x,y,w,hh=b;open(f'svg/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {hh}" width="{w}mm" height="{hh}mm">{s}</svg>')
sv('sisi-kiri',(440,-740,2920,860),sisi(True));sv('sisi-kanan',(-3360,-740,2920,860),sisi(False))
sv('bonet',(-320,-10,640,400),lg(0,0,620,('mark','salam','auto')));sv('cermin-belakang-logo',(-170,-5,350,250),lg(5,0,300,('mark','salam','auto'))+tag(5,lgh(300,False)+18.6,300))
sv('cermin-belakang-qr',(0,0,158,185),qr(0,0,158));sv('pintu-belakang',(0,-10,760,150),komp.belakang_bawah())
