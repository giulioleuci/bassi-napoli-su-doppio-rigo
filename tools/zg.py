#!/usr/bin/env python3
"""python3 tools/zg.py N x y out [w h sc]: ritaglio centrato (x,y) orig. con guide a mezzi-passi del rigo più vicino: linee ROSSE=righe del pentagramma/tagli (A3,F3,D3,B2,G2,C4,E4..) e VERDI=spazi; etichette nota."""
import sys, numpy as np, cv2
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'; sys.path.insert(0, R + '/tools')
from staff import staves
n, x, y = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); out = sys.argv[4]
w, h, sc = (int(a) for a in sys.argv[5:8]) if len(sys.argv) > 7 else (110, 110, 8)
im = cv2.imread(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
S, _, _ = staves(im)
sub = im[y - h // 2:y + h // 2, x - w // 2:x + w // 2]
# righe locali: apertura orizzontale, cluster, 5 più regolari
bb = (sub < 185).astype(np.uint8)
hh = cv2.morphologyEx(bb, cv2.MORPH_OPEN, np.ones((1, max(12, w // 4)), np.uint8)); pr = hh.sum(1)
ls = []
for yy in np.where(pr > 0.35 * w)[0]:
    if ls and yy - ls[-1][-1] <= 3: ls[-1].append(yy)
    else: ls.append([yy])
ls = [float(np.mean(q)) for q in ls]
gaps = np.diff(ls); sp = float(np.median(gaps[(gaps > 8) & (gaps < 30)])) if len(ls) > 1 and ((gaps > 8) & (gaps < 30)).any() else 15.0
# ancora: riga locale più vicina al centro, indice sconosciuto -> usa stima globale per assegnare
S, _, _ = staves(im)
s0 = min(S, key=lambda t: abs(np.mean(t) - y)); gsp = (s0[4] - s0[0]) / 4
gl = [t - (y - h // 2) for t in s0]
shift = float(np.median([min(ls, key=lambda a: abs(a - e)) - e for e in gl if ls and min(abs(a - e) for a in ls) < gsp * .75] or [0]))
s = [t + shift + (y - h // 2) for t in s0]; sp = gsp
c = cv2.cvtColor(sub, cv2.COLOR_GRAY2BGR)
c = cv2.resize(c, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
names = 'CDEFGAB'
for k in range(-8, 14):  # k mezzi passi sotto A3
    yy = (s[0] + k * sp / 2 - (y - h // 2)) * sc
    if not 0 <= yy < c.shape[0]: continue
    d = 5 - k; nm = names[d % 7] + str(3 + d // 7)
    col = (0, 0, 255) if k % 2 == 0 else (0, 160, 0)
    cv2.line(c, (0, int(yy)), (c.shape[1], int(yy)), col, 1)
    cv2.putText(c, nm, (2, int(yy) - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.45, col, 1)
cv2.imwrite(out, c)
