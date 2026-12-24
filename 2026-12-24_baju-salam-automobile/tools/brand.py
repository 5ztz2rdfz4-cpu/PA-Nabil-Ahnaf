import json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
P=json.load(open('logo_clean.json'))
WORDS=json.load(open('tagwords.json'))
def text(s,font,x,y,size,track=0,width=None,anchor='l'):
    """teks -> path outline; width memaksa lebar (ubah tracking)"""
    f=TTFont(font);gs=f.getGlyphSet();cm=f.getBestCmap();u=f['head'].unitsPerEm;k=size/u;hm=f['hmtx']
    adv=[hm[cm[ord(c)]][0]*k for c in s]
    if width is not None: track=(width-sum(adv))/(len(s)-1)
    W=sum(adv)+track*(len(s)-1); x0=x-(W/2 if anchor=='c' else W if anchor=='r' else 0);d=''
    for c,a in zip(s,adv):
        p=SVGPathPen(gs);gs[cm[ord(c)]].draw(TransformPen(p,(k,0,0,-k,x0,y)));d+=p.getCommands();x0+=a+track
    return d,W
TAG=''.join(text(w,'Montserrat-500.ttf',x0,684.6,27.6,width=x1-x0)[0] for w,(x0,x1) in zip('YOUR TRUSTED AUTOMOTIVE PARTNER'.split(),WORDS))
RULE='M16 597.6H147V603H16ZM893 597.6H1024V603H893Z'
E='fill-rule="evenodd"'
def logo(gold='#e2aa45',ink='#fff',parts=('mark','salam','auto','tag')):
    s=''
    if 'mark' in parts: s+=f'<path d="{P["gold"]}" fill="{gold}" {E}/><path d="{P["letter"]}" fill="{ink}" {E}/>'
    if 'salam' in parts: s+=f'<path d="{P["salam"]}" fill="{ink}" {E}/>'
    if 'auto' in parts: s+=f'<path d="{P["auto"]}" fill="{ink}" {E}/><path d="{RULE}" fill="{gold}"/>'
    if 'tag' in parts: s+=f'<path d="{TAG}" fill="{ink}"/>'
    return s
if __name__=='__main__':
    open('logo_test.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1039 700" width="2078" height="1400"><rect width="1039" height="700" fill="#16181c"/>'+logo()+'</svg>')
