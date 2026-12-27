# Sediakan gambar daripada repo website: kereta, serahan, lambang
import sys,os
from PIL import Image,ImageFilter
R=sys.argv[1]+'/assets/';O=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'src/assets/')
os.makedirs(O+'car',exist_ok=True);os.makedirs(O+'del',exist_ok=True)
CARS=['saga-ruby-red','saga-marine-blue','saga-space-grey','saga-snow-white','s70-marine-blue','s70rs-snow-white','x50-armour-silver','x50-teal-bayou-green','x70-marine-blue','x90-jet-grey','emas5-jade-green','emas7-turquoise-green','emas7-phev-emerald-green','axia-coral-blue','axia-lava-red','bezza-garnet-red','myvi-cranberry-red','myvi-electric-blue','myvi-ivory-white','myvi-granite-grey','ativa-pearl-delima-red','alza-elegant-black','alza-garnet-red','aruz-granite-grey','traz-cranberry-red']
for c in CARS:
    im=Image.open(f'{R}car/{c}.webp').convert('RGBA');im=im.crop(im.getchannel('A').point(lambda a:255*(a>8)).getbbox());w=1500;im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);im.save(f'{O}car/{c}.webp',quality=90);print(c,im.size)
for n in ['02','03','04','05','06','07','08','09','11','12','13','16','17','18','20']:
    p=f'{R}img/delivery/delivery-{n}.webp';im=Image.open(p).convert('RGB');W,H=im.size
    h=min(H,round(W*4/3));y=H-h if n in('04',) else (H-h)//2;im=im.crop((0,y,W,y+h)).resize((900,1200),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,2));im.save(f'{O}del/{n}.jpg',quality=90)
for a,b in(('img/lambang-proton.webp','proton.webp'),('img/lambang-perodua.webp','perodua.webp'),('img/brand/logo-proton.webp','proton-putih.webp'),('img/mark-salam.webp','mark.webp'),('img/brand/logo-salam-dark-text.webp','salam-gelap.webp'),('img/logo-salam-light-text.webp','salam-terang.webp')):
    Image.open(R+a).save(O+b,quality=95)
