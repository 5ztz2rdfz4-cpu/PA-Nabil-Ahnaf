"""Jana aset 3D: logo (potrace) dan glif font Archivo Expanded -> JSON untuk three.js.
guna: python3 aset.py <folder logo> <Archivo.ttf> <keluar.json>"""
import sys, json, numpy as np, potrace
from PIL import Image
LOGO, TTF, OUT = sys.argv[1:4]
def jejak(f, skala=4):
    im = Image.open(f'{LOGO}/{f}').convert('RGBA').split()[3]; W, H = im.size
    a = np.asarray(im.resize((W * skala, H * skala), Image.LANCZOS)) > 127
    pl = potrace.Bitmap(~a).trace(turdsize=60, alphamax=1.0, opttolerance=.6); d = []
    q = lambda p: f'{p.x / skala:.2f} {p.y / skala:.2f}'
    for c in pl:
        s = f'M{q(c.start_point)}'
        for g in c.segments: s += (f'L{q(g.c)}L{q(g.end_point)}' if g.is_corner else f'C{q(g.c1)} {q(g.c2)} {q(g.end_point)}')
        d.append(s + 'Z')
    print(f, len(pl), 'lengkung'); return ''.join(d)
logo = {'emas': jejak('mark_gold_ondark.png'), 'putih': jejak('mark_letter_ondark.png'), 'salam': jejak('salam_ondark.png'), 'auto': jejak('automobile_word_ondark.png'), 'garis': jejak('automobile_rules_ondark.png'), 'tag': jejak('tagline_ondark.png', 8)}
from fontTools.ttLib import TTFont; from fontTools.varLib.instancer import instantiateVariableFont; from fontTools.pens.basePen import BasePen
def font(wdth, wght):
    ft = instantiateVariableFont(TTFont(TTF), {'wdth': wdth, 'wght': wght}); gs, cm, hm = ft.getGlyphSet(), ft.getBestCmap(), ft['hmtx']; G = {}
    class P(BasePen):
        def __init__(s, g): super().__init__(g); s.o = []
        def _moveTo(s, p): s.o += ['m', p[0], p[1]]
        def _lineTo(s, p): s.o += ['l', p[0], p[1]]
        def _curveToOne(s, a, b, c): s.o += ['b', c[0], c[1], a[0], a[1], b[0], b[1]]
        def _qCurveToOne(s, a, b): s.o += ['q', b[0], b[1], a[0], a[1]]
        def _closePath(s): pass
    for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,!?-+/&%@':
        n = cm.get(ord(ch));
        if not n: continue
        p = P(gs); gs[n].draw(p); G[ch] = {'ha': hm[n][0], 'x_min': 0, 'x_max': hm[n][0], 'o': ' '.join(str(round(v, 1)) if not isinstance(v, str) else v for v in p.o)}
    h = ft['hhea']; return {'glyphs': G, 'familyName': 'Archivo', 'ascender': h.ascent, 'descender': h.descent, 'underlinePosition': -100, 'underlineThickness': 50, 'boundingBox': {'xMin': 0, 'yMin': h.descent, 'xMax': 2000, 'yMax': h.ascent}, 'resolution': ft['head'].unitsPerEm, 'original_font_information': {}}
json.dump({'logo': logo, 'font': font(125, 850)}, open(OUT, 'w')); print('siap', OUT)
