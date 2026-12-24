# PDF 1 untuk designer: gambar baju sahaja, depan dan belakang.
import base64, io
from PIL import Image, ImageFilter
from multiprocessing import Pool
BG=(216,219,222);MM=400/25.4;PW,PH=round(297*MM),round(210*MM)
P=[('Polo Kain Jersey','polo_f','polo_b'),('Polo Cotton','cotton_f_gelap','cotton_b_gelap'),('Kemeja Lengan Pendek','kemeja_f_gelap','kemeja_b_gelap')]
def b64(b): return base64.b64encode(b).decode()
def page(t):
    _,f,b=t;pg=Image.new('RGB',(PW,PH),BG);w,h=round(138*MM),round(172.5*MM)
    for n,x in ((f,7.5),(b,297-7.5-138)):
        a=Image.open(f'out/{n}.png').resize((w,h),Image.LANCZOS);X,Y=round(x*MM),round(20*MM)
        m=Image.new('L',(PW//4,PH//4),0);m.paste(a.getchannel('A').resize((w//4,h//4)),(X//4+2,Y//4+5));m=m.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.24)).resize((PW,PH))
        pg.paste((40,44,52),(0,0),m);pg.paste(a,(X,Y),a)
    o=io.BytesIO();pg.save(o,'JPEG',quality=92,subsampling=0);return 'data:image/jpeg;base64,'+b64(o.getvalue())
css=f"""@font-face{{font-family:Ar;src:url(data:font/ttf;base64,{b64(open('Archivo-Exp600.ttf','rb').read())})}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:Ar;color:#16181c;-webkit-print-color-adjust:exact}}
section{{width:297mm;height:210mm;position:relative;overflow:hidden;break-after:page}}section:last-child{{break-after:auto}}
img{{position:absolute;inset:0;width:297mm;height:210mm}}
h1{{position:absolute;left:12mm;top:9.5mm;font-size:15pt;font-weight:600;letter-spacing:-.01em}}
p{{position:absolute;top:195.5mm;width:138mm;text-align:center;font-size:10pt;color:#3f444d}}"""
if __name__=='__main__':
    with Pool(3) as q: I=q.map(page,P)
    h=f'<!doctype html><meta charset=utf-8><title>Baju Salam Automobile - Depan Dan Belakang</title><style>{css}</style>'
    for (t,_,_),i in zip(P,I): h+=f'<section><img src="{i}"><h1>{t}</h1><p style="left:7.5mm">Depan</p><p style="right:7.5mm">Belakang</p></section>'
    open('pdf/designer.html','w').write(h)
