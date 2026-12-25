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
R=[('BS24600','_emas','Pilihan Aku','Lengkung di bahu sebahasa dengan huruf S logo. Emas di sisi dan hujung lengan membingkai badan, tak kacau logo.'),
('BS25182','_emas','Paling Menonjol','Dada kosong, logo paling jelas. Sapuan berus nampak laju dan berani, tapi lebih gaya sukan daripada gaya jumpa pelanggan.'),
('BS25069','_emas','Paling Kemas','Garis halus dan paip bahu nampak korporat. Selamat, tapi dari jauh nampak macam baju hitam biasa.'),
('BS25038','_emas','Kuat, Tapi Ramai','Jalur bahu cantik. Corak tribal penuh satu badan, dan tak ada kaitan dengan kereta atau bentuk logo.'),
('BS25127','_emas','Paling Tak Sesuai','Bunga, ombak dan garis kontur dalam satu baju. Tagline belakang tenggelam walaupun warna dah betul.')]
h=f'<!doctype html><meta charset=utf-8><title>Baju Sublimation Salam Automobile</title><style>{css}</style>'
h+=duo('BS24600','Pilihan Aku: BS24600','Dinilai ikut design sahaja. Semua baju dalam PDF ni dah ditukar ke warna Salam: hitam, kelabu arang dan emas #E2AA45.','_emas')
h+='<section><h1>Lima Design, Warna Disamakan</h1><p class="s">Dari kiri: paling sesuai ke paling kurang sesuai, ikut design sahaja.</p>'
for k,(n,sf,t,p) in enumerate(R):
    x=12+k*55.4;h+=im(n,'f'+sf,x+25.5,31,62,900)+im(n,'b'+sf,x+25.5,96.5,62,900)+f'<div class="k" style="left:{x+1}mm;top:164mm;width:50mm"><h2>{k+1}. {t}</h2><p style="margin-top:.6mm;color:#16181c">{n}</p><p style="font-size:8.6pt">{p}</p></div>'
h+='</section>'
h+=duo('BS25182','Kedua: BS25182','Paling menonjol dari jauh, sesuai kalau baju ni untuk event dan video.','_emas')
h+=duo('BS25069','Ketiga: BS25069','Paling kemas dan paling selamat. Paip putih di bahu dah ditukar ke emas.','_emas')
h+=duo('BS25038','Keempat: BS25038','Jalur bahu cantik, tapi corak tribal ramai di belakang logo.','_emas')
h+=duo('BS25127','Kelima: BS25127','Lengan krim dah ditukar ke kelabu arang. Tiga corak masih bersaing dengan logo.','_emas')
dot=lambda c:f'<i style="background:{c}"></i>{c.upper()}'
rows=[('Kod Design','BS24600, polo berkolar, lengan pendek'),('Warna',f'Emas {dot("#e2aa45")}&emsp;Kelabu arang {dot("#3c3e42")}&emsp;Putih {dot("#ffffff")}<br>Panel sisi atas dan hujung lengan: tukar emas katalog ke emas ni. Panel sisi bawah: tukar putih ke kelabu arang. Jalur putih di lengan kekal.'),
('Dada Kanan (Dilihat Dari Depan)','Logo Salam Automobile tanpa tagline, lebar lebih kurang 10 cm'),('Dada Kiri (Dilihat Dari Depan)','Nabil Ahnaf, huruf tebal, lebar lebih kurang 10 cm. Ganti logo contoh kedai.'),
('Belakang','Logo penuh dengan tagline, lebar lebih kurang 28 cm'),('Bawah Logo Belakang','Logo TikTok dan @salamauto.my, huruf tebal, dengan garis emas di kiri dan kanan. Lebar baris sama dengan logo, 28 cm.'),
('Minta Sebelum Cetak','Mockup penuh belakang daripada kedai. Katalog cuma tunjuk bahagian atas belakang, jadi corak bawah belakang dalam PDF ni agakan sahaja.')]
h+='<section><h1>Untuk Beritahu Kedai</h1><p class="s">Untuk pilihan pertama, BS24600. Seni vektor ada di muka surat akhir.</p><table>'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in rows)+'</table></section>'
from seni import lg,nm,tiktok
# seni cetak vektor: 1 unit = 0.35 mm sebenar, dicetak separuh saiz
dep=lg(300,200,286,('mark','salam','auto'),15,622);nama=nm(0,0,286);hb=800*671/1008
blk=lg(400,hb/2,800,('mark','salam','auto','tag'),15,686)+tiktok(400,hb+62,'B')
def simpan(f,b,sv): open(f,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}" width="{float(b.split()[2])*.35:.1f}mm" height="{float(b.split()[3])*.35:.1f}mm">{sv}</svg>')
simpan('seni-logo-depan.svg','155 110 290 180',dep);simpan('seni-nama-depan.svg','-160 -30 320 60',nama);simpan('seni-logo-belakang.svg','-5 -5 810 680',blk)
h+=f'''<section style="background:#1c1d1f;color:#fff"><svg viewBox="0 0 297 210" style="inset:0;width:297mm;height:210mm"><g transform="translate(20 52) scale(.175)">{blk}</g><g transform="translate(180 28) scale(.175)">{dep}</g><g transform="translate(232.5 137) scale(.175)">{nama}</g></svg>
<h1>Seni Cetak: Vektor</h1><p class="s" style="color:#c9ccd2">Ditunjuk separuh saiz sebenar. Emas #E2AA45, putih #FFFFFF.</p>
<p class="c" style="left:60mm;top:178mm;color:#c9ccd2">Belakang, lebar sebenar 28 cm</p><p class="c" style="left:202.5mm;top:89mm;color:#c9ccd2">Logo depan, 10 cm</p><p class="c" style="left:202.5mm;top:146mm;color:#c9ccd2">Nama, 10 cm</p></section>'''
open('baju2.html','w').write(h)
