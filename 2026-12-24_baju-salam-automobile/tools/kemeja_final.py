# PDF akhir untuk kedai: design kemeja sahaja (depan+belakang, kemudian setiap satu besar).
import io
from PIL import Image,ImageFilter
from designer import page,b64,BG,MM
def besar(n):
    W,H=round(210*MM),round(297*MM);pg=Image.new('RGB',(W,H),BG);w,h=round(200*MM),round(250*MM);X,Y=round(5*MM),round(24*MM)
    a=Image.open(f'out/{n}.png').resize((w,h),Image.LANCZOS)
    m=Image.new('L',(W//4,H//4),0);m.paste(a.getchannel('A').resize((w//4,h//4)),(X//4+3,Y//4+7));m=m.filter(ImageFilter.GaussianBlur(12)).point(lambda v:int(v*.24)).resize((W,H))
    pg.paste((40,44,52),(0,0),m);pg.paste(a,(X,Y),a);o=io.BytesIO();pg.save(o,'JPEG',quality=93,subsampling=0);return 'data:image/jpeg;base64,'+b64(o.getvalue())
css=f"""@font-face{{font-family:Ar;src:url(data:font/ttf;base64,{b64(open('Archivo-Exp600.ttf','rb').read())})}}
@page{{size:297mm 210mm;margin:0}}@page tegak{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:Ar;color:#16181c;-webkit-print-color-adjust:exact}}
section{{width:297mm;height:210mm;position:relative;overflow:hidden}}section.t{{page:tegak;width:210mm;height:297mm}}
img{{position:absolute;inset:0;width:100%;height:100%}}h1{{position:absolute;left:12mm;top:9.5mm;font-size:15pt;font-weight:600;letter-spacing:-.01em}}
p{{position:absolute;top:195.5mm;width:138mm;text-align:center;font-size:10pt;color:#3f444d}}"""
h=f'<!doctype html><meta charset=utf-8><title>Design Kemeja Salam Automobile</title><style>{css}</style>'
h+=f'<section><img src="{page(("","kemeja_f_gelap","kemeja_b_gelap"))}"><h1>Kemeja Salam Automobile</h1><p style="left:7.5mm">Depan</p><p style="right:7.5mm">Belakang</p></section>'
for t,n in(('Kemeja: Depan','kemeja_f_gelap'),('Kemeja: Belakang','kemeja_b_gelap')): h+=f'<section class="t"><img src="{besar(n)}"><h1>{t}</h1></section>'
open('pdf/final_kemeja.html','w').write(h)
