import base64,io,json
from PIL import Image,ImageFilter
b64=lambda b:base64.b64encode(b).decode()
BG=(216,219,222)
def shirt(n,s,h,q=90):
    a=Image.open(f'siap_{n}_{s}.png').convert('RGBA');w=round(a.width*h/a.height);a=a.resize((w,h),Image.LANCZOS);z=Image.new('RGBA',(w,int(h*1.05)),(0,0,0,0));z.paste(a,(0,0));a=z;h0,h=h,a.height;p=Image.new('RGB',(w,h),BG)
    m=Image.new('L',(w//4,h//4),0);m.paste(a.getchannel('A').resize((w//4,h//4)).crop((0,0,w//4-2,h//4-4)),(2,4));m=m.filter(ImageFilter.GaussianBlur(h/420)).point(lambda v:int(v*.28)).resize((w,h));p.paste((40,44,52),(0,0),m)
    p.paste(a,(0,0),a);o=io.BytesIO();p.save(o,'JPEG',quality=q,subsampling=0);return f'data:image/jpeg;base64,{b64(o.getvalue())}',w/h0
def im(n,s,x,y,hmm,res=1900):
    u,r=shirt(n,s,res);return f'<img src="{u}" style="left:{x-hmm*r/2:.2f}mm;top:{y}mm;height:{hmm*1.05:.2f}mm">'
f=lambda n:b64(open(n,'rb').read())
css=f"""@font-face{{font-family:Ar;src:url(data:font/ttf;base64,{f('Archivo-Exp600.ttf')})}}@font-face{{font-family:Am;src:url(data:font/ttf;base64,{f('Archivo-Exp500.ttf')})}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:Am;color:#16181c;-webkit-print-color-adjust:exact}}
section{{width:297mm;height:210mm;position:relative;overflow:hidden;background:rgb{BG};break-after:page}}section:last-child{{break-after:auto}}
section>*{{position:absolute}}h1{{font:600 17pt/1.15 Ar;letter-spacing:-.012em;left:12mm;top:10mm}}.s{{font-size:10pt;line-height:1.5;color:#3f444d;left:12mm;top:18.5mm;width:273mm}}
.c{{font-size:9.5pt;color:#3f444d;text-align:center;width:60mm}}h2{{font:600 11pt/1.25 Ar}}.k p{{font-size:9.4pt;line-height:1.5;color:#3f444d;margin-top:1.5mm}}
table{{border-collapse:collapse;left:12mm;top:32mm;width:273mm}}td{{border-top:.25mm solid #aeb3ba;padding:4.2mm 4mm 4.2mm 0;font-size:10pt;line-height:1.5;vertical-align:top}}td:first-child{{font:600 10.5pt/1.5 Ar;width:62mm}}
i{{display:inline-block;width:4mm;height:4mm;border-radius:50%;margin-right:1.6mm;vertical-align:-.7mm}}"""
def duo(n,t,s,sf=''):
    return f'<section>{im(n,"f"+sf,79,35,160)}{im(n,"b"+sf,218,35,160)}<h1>{t}</h1><p class="s">{s}</p><p class="c" style="left:49mm;top:198mm">Depan</p><p class="c" style="left:188mm;top:198mm">Belakang</p></section>'
R=[('BS25182','_emas','Paling Sesuai','Dada dan atas belakang hitam kosong, jadi logo dan nama terus nampak. Emas dan kelabu arang memang keluarga warna logo.'),
('BS25069','','Paling Kemas','Semua gelap, logo paling menyerlah. Kurangnya: tak ada emas langsung. Minta paip putih ditukar ke emas.'),
('BS24600','','Boleh, Kena Ubah','Corak lengkung ngam dengan bentuk S logo. Tapi sisi putih nampak terang. Minta tukar ke kelabu gelap.'),
('BS25038','','Kurang Sesuai','Kuning di bahu lari daripada emas logo. Corak tribal ramai dan tak nampak macam automotif.'),
('BS25127','','Paling Tak Sesuai','Lengan krim, sedangkan kau nak tema gelap. Ada tiga corak, tagline belakang jadi tenggelam.')]
h=f'<!doctype html><meta charset=utf-8><title>Baju Sublimation Salam Automobile</title><style>{css}</style>'
h+=duo('BS25182','Pilihan Aku: BS25182','Emas pada baju dah ditukar ikut emas logo, #E2AA45. Emas asal katalog lebih pucat, ada di muka surat 3.','_emas')
h+='<section><h1>Lima Design, Ikut Turutan</h1><p class="s">Dari kiri: paling sesuai ke paling kurang sesuai.</p>'
for k,(n,sf,t,p) in enumerate(R):
    x=12+k*55.4;h+=im(n,'f'+sf,x+25.5,52,62,900)+f'<div class="k" style="left:{x+1}mm;top:122mm;width:49.5mm"><h2>{k+1}. {t}</h2><p style="margin-top:.6mm;color:#16181c">{n}</p><p>{p}</p></div>'
h+='</section>'
h+=duo('BS25182','BS25182: Warna Asal Katalog','Kalau kedai tak boleh tukar warna, versi ni pun masih kena dengan logo.')
h+=duo('BS25069','Pilihan Kedua: BS25069','Paling kemas dan paling korporat. Minta kedai tukar paip putih di bahu ke emas #E2AA45.')
h+=duo('BS24600','Pilihan Ketiga: BS24600','Kalau ambil yang ni, minta kedai tukar panel putih di sisi ke kelabu gelap.')
h+=duo('BS25038','Keempat: BS25038','Kuning di bahu patut ditukar ke emas logo dulu. Corak tribal masih ramai di belakang logo.')
h+=duo('BS25127','Kelima: BS25127','Lengan krim dan corak bunga bersaing dengan logo, terutama tagline di belakang.')
dot=lambda c:f'<i style="background:{c}"></i>{c.upper()}'
rows=[('Kod Design','BS25182, polo berkolar, lengan pendek'),('Warna',f'Emas {dot("#e2aa45")}&emsp;Putih {dot("#ffffff")}<br>Tukar emas pucat pada corak ke emas yang sama dengan logo.'),
('Dada Kanan (Dilihat Dari Depan)','Logo Salam Automobile tanpa tagline, lebar lebih kurang 10 cm'),('Dada Kiri (Dilihat Dari Depan)','Nabil Ahnaf, huruf tebal, lebar lebih kurang 10 cm. Ganti logo contoh kedai.'),
('Belakang','Logo penuh dengan tagline, lebar lebih kurang 28 cm'),('Bawah Logo Belakang','Logo TikTok dan @salamauto.my, huruf tebal, dengan garis emas di kiri dan kanan. Lebar baris sama dengan logo, 28 cm.'),
('Minta Sebelum Cetak','Mockup penuh belakang daripada kedai. Katalog cuma tunjuk bahagian atas belakang, jadi corak bawah belakang dalam PDF ni agakan sahaja.')]
h+='<section><h1>Untuk Beritahu Kedai</h1><p class="s">Untuk pilihan pertama, BS25182. Seni vektor ada di muka surat akhir.</p><table>'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in rows)+'</table></section>'
from seni import lg,nm,tiktok
# seni cetak vektor: 1 unit = 0.35 mm sebenar, dicetak separuh saiz
dep=lg(300,200,286,('mark','salam','auto'),15,622);nama=nm(0,0,286);hb=800*671/1008
blk=lg(400,hb/2,800,('mark','salam','auto','tag'),15,686)+tiktok(400,hb+62,'B')
def simpan(f,b,sv): open(f,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" width="{float(b.split()[2])*.35:.1f}mm" height="{float(b.split()[3])*.35:.1f}mm">{sv}</svg>')
simpan('seni-logo-depan.svg','155 110 290 180',dep);simpan('seni-nama-depan.svg','-160 -30 320 60',nama);simpan('seni-logo-belakang.svg','-5 -5 810 680',blk)
h+=f'''<section style="background:#1c1d1f;color:#fff"><svg viewBox="0 0 297 210" style="inset:0;width:297mm;height:210mm"><g transform="translate(20 52) scale(.175)">{blk}</g><g transform="translate(180 28) scale(.175)">{dep}</g><g transform="translate(232.5 137) scale(.175)">{nama}</g></svg>
<h1>Seni Cetak: Vektor</h1><p class="s" style="color:#c9ccd2">Ditunjuk separuh saiz sebenar. Emas #E2AA45, putih #FFFFFF.</p>
<p class="c" style="left:60mm;top:178mm;color:#c9ccd2">Belakang, lebar sebenar 28 cm</p><p class="c" style="left:202.5mm;top:89mm;color:#c9ccd2">Logo depan, 10 cm</p><p class="c" style="left:202.5mm;top:146mm;color:#c9ccd2">Nama, 10 cm</p></section>'''
open('baju.html','w').write(h)
