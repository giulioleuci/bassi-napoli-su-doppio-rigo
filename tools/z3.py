#!/usr/bin/env python3
"""python3 tools/z3.py N riga parte out [parti=3] [sc=3]: parte del rigo a sc x, con guide a mezzi-passi (rosso=righe/tagli, verde=spazi, etichette note) allineate alle righe locali."""
import sys, json, numpy as np, cv2
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'; S = '/tmp/claude-1000/s/401335465236/scratchpad'
sys.path.insert(0, R + '/tools')
from staff import staves
from lp import localpitch
n, k, i, out = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
P = int(sys.argv[5]) if len(sys.argv) > 5 else 3; sc = int(sys.argv[6]) if len(sys.argv) > 6 else 3
m = json.load(open(f'{S}/r/{n}_{k}.json')); xa = m['xa']; xb = 2 * m['mid'] - xa; w = (xb - xa) / P
im = cv2.imread(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
ST, _, _ = staves(im)
yc = m['y0'] + 100
s = min(ST, key=lambda t: abs(np.mean(t) - yc)); sp = (s[4] - s[0]) / 4
x0, x1 = int(xa + (i - 1) * w - 25), int(xa + i * w + 25); y0, y1 = m['y0'] + 15, m['y0'] + 185
c = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_GRAY2BGR); c = cv2.resize(c, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
names = 'CDEFGAB'
# inclinazione: fase locale a sinistra e a destra del ritaglio
xl = x0 + 60; xr = x1 - 60
tl = localpitch(im, xl, s[2], sp, s[0]); tr = localpitch(im, xr, s[2], sp, s[0])
for kk in range(-8, 14):
    d = 5 - kk; nm = names[d % 7] + str(3 + d // 7); col = (0, 0, 255) if kk % 2 == 0 else (0, 140, 0)
    ya = (tl + kk * sp / 2 - y0) * sc; yb = (tr + kk * sp / 2 - y0) * sc
    cv2.line(c, (0, int(ya)), (c.shape[1], int(yb)), col, 1)
    cv2.putText(c, nm, (2, int(ya) - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.4, col, 1)
cv2.imwrite(out, c)
