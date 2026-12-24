"""Susun tulisan Arab dengan HarfBuzz (huruf bersambung betul), cantum garisan, keluarkan laluan SVG setiap kata.
python3 arab.py <fon.woff2> <keluar.json>"""
import sys, io, json, uharfbuzz as hb, pathops
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FON, OUT = sys.argv[1:3]; KATA = ['السَّلَامُ', 'عَلَيْكُمْ']
t = TTFont(FON); t.flavor = None; b = io.BytesIO(); t.save(b); face = hb.Face(b.getvalue()); font = hb.Font(face); order = t.getGlyphOrder(); gs = t.getGlyphSet(); gdef = t['GDEF'].table.GlyphClassDef.classDefs if 'GDEF' in t and t['GDEF'].table.GlyphClassDef else {}
def bahagi(p):                                        # pecah kepada bentuk terpisah (kontur luar + lubangnya)
    K = [c for c in p.contours]; kot = [c.bounds for c in K]; luas = [abs(c.area) for c in K]; induk = []
    for i in range(len(K)):
        q = [j for j in range(len(K)) if j != i and luas[j] > luas[i] and kot[j][0] <= kot[i][0] and kot[j][1] <= kot[i][1] and kot[j][2] >= kot[i][2] and kot[j][3] >= kot[i][3] and dalam(K[j], K[i])]; induk.append(q)
    for i in range(len(K)):
        if len(induk[i]) % 2 == 0: r = pathops.Path(); K[i].draw(r.getPen()); [K[j].draw(r.getPen()) for j in range(len(K)) if len(induk[j]) == len(induk[i]) + 1 and i in induk[j]]; yield r
def dalam(luar, dlm):                                 # titik pertama dlm berada di dalam luar?
    P = [p for _, pts in luar.segments for p in pts]; x, y = next(pts[0] for _, pts in dlm.segments if pts); c = False
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def svg(p): s = SVGPathPen(None); p.draw(TransformPen(s, (1, 0, 0, -1, 0, 0))); return s.getCommands()
hasil = []
for k in KATA:
    buf = hb.Buffer(); buf.add_str(k); buf.direction = 'rtl'; buf.script = 'Arab'; buf.language = 'ar'; hb.shape(font, buf, {}); x = 0; asas, tanda = pathops.Path(), pathops.Path(); nm = []
    for i, q in zip(buf.glyph_infos, buf.glyph_positions):
        g = order[i.codepoint]; assert g != '.notdef'; m = gdef.get(g) == 3; nm.append(g + ('*' if m else '')); gs[g].draw(TransformPen((tanda if m else asas).getPen(glyphSet=gs), (1, 0, 0, 1, x + q.x_offset, q.y_offset))); x += q.x_advance
    asas.simplify(fix_winding=True); tanda.simplify(fix_winding=True); A = list(bahagi(asas)); T = list(bahagi(tanda)); B = [p.bounds for p in A + T]; kot = [min(b[0] for b in B), min(b[1] for b in B), max(b[2] for b in B), max(b[3] for b in B)]
    J = lambda L: [dict(d=svg(p), k=[p.bounds[0], -p.bounds[3], p.bounds[2], -p.bounds[1]]) for p in sorted(L, key=lambda p: -p.bounds[2])]; hasil.append(dict(huruf=J(A), tanda=J(T), kot=[kot[0], -kot[3], kot[2], -kot[1]], asas=[min(p.bounds[0] for p in A), max(p.bounds[2] for p in A)])); print(k, 'glif', nm, '| bentuk huruf', len(A), 'tanda', len(T), 'kotak', kot)
json.dump(dict(upem=face.upem, kata=hasil), open(OUT, 'w'))
