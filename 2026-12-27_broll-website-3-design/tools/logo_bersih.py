"""Buang serpihan kecil pada bucu garis luar logo (punca lekuk hitam pada L, M dan A dalam 3D). logo.json -> logo2.json"""
import json, math, os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'assets') + '/'
def isect(a, b, c, d):
    x1, y1, x2, y2, x3, y3, x4, y4 = *a, *b, *c, *d; q = (x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    if abs(q) < 1e-6: return None
    s, t = x1*y2-y1*x2, x3*y4-y3*x4; return [(s*(x3-x4)-(x1-x2)*t)/q, (s*(y3-y4)-(y1-y2)*t)/q]
def dp(p, e):
    if len(p) < 3: return p
    a, b = p[0], p[-1]; L = math.dist(a, b) or 1e-9; d = [abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L for q in p]; i = max(range(len(p)), key=lambda k: d[k])
    return [a, b] if d[i] < e else dp(p[:i+1], e)[:-1] + dp(p[i:], e)
def clean(p, long, near, e=.45):
    k = max(range(len(p)), key=lambda i: math.dist(p[i], p[0])); p = dp(p[:k+1], e)[:-1] + dp(p[k:] + p[:1], e)[:-1]
    n = len(p); ln = [math.dist(p[i], p[(i+1) % n]) for i in range(n)]; I = [i for i in range(n) if ln[i] >= long]
    if len(I) < 2: return p
    out = []
    for a, i in enumerate(I):
        j = I[(a+1) % len(I)]; mid = []; k = (i+1) % n
        while True:
            mid.append(p[k])
            if k == j: break
            k = (k+1) % n
        span = sum(math.dist(mid[q], mid[q+1]) for q in range(len(mid)-1)); X = isect(p[i], p[(i+1) % n], p[j], p[(j+1) % n]) if len(mid) > 1 else None
        if len(mid) > 1 and span < near and X and min(math.dist(X, m) for m in mid) < near: out.append([round(X[0], 2), round(X[1], 2)])
        else: out += mid
    return out
L = json.load(open(A + 'logo.json'))
for o in L:
    if o['g'] in ('salam', 'mark'): m = len(o['p']); o['p'] = clean(o['p'], 14, 11 if o['g'] == 'salam' else 9); print(o['g'], o['c'], round(o['x']), m, '->', len(o['p']), 'edge min', round(min(math.dist(o['p'][i], o['p'][i-1]) for i in range(len(o['p']))), 1))
json.dump(L, open(A + 'logo2.json', 'w'), separators=(',', ':'))
