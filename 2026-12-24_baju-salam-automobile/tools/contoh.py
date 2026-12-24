# PDF 2: contoh bila Nabil pakai. A4 menegak, satu baju satu muka surat.
import base64, io
from PIL import Image
b64=lambda b:base64.b64encode(b).decode()
P=[('Polo Kain Jersey','polo'),('Polo Cotton','cotton'),('Kemeja Lengan Pendek','kemeja')]
def im(n):
    a=Image.open(f'out/pakai_{n}.png').convert('RGB');w=round(2048*210/297);x=(845-w//2);a=a.crop((x,0,x+w,2048)).resize((2100,2970),Image.LANCZOS)
    o=io.BytesIO();a.save(o,'JPEG',quality=93,subsampling=0);return 'data:image/jpeg;base64,'+b64(o.getvalue())
css=f"""@font-face{{font-family:Ar;src:url(data:font/ttf;base64,{b64(open('Archivo-Exp600.ttf','rb').read())})}}
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:Ar;-webkit-print-color-adjust:exact}}
section{{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page}}section:last-child{{break-after:auto}}
img{{position:absolute;inset:0;width:210mm;height:297mm}}h1{{position:absolute;left:10mm;top:9mm;font-size:14pt;font-weight:600;letter-spacing:-.01em;color:#16181c}}"""
h=f'<!doctype html><meta charset=utf-8><title>Baju Salam Automobile - Contoh Bila Pakai</title><style>{css}</style>'
for t,n in P: h+=f'<section><img src="{im(n)}"><h1>{t}</h1></section>'
open('pdf/contoh.html','w').write(h)
