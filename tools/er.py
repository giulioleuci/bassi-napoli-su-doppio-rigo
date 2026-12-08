#!/usr/bin/env python3
"""python3 tools/er.py N : teste piene via erosione (toglie stanghette e travi), altezza da righe locali. Stampa per rigo x:Nota(hs)."""
import sys, numpy as np, cv2
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'; sys.path.insert(0, R + '/tools')
from staff import staves
from lp import localpitch
def fheads(im, S, ke=(9, 7)):
    b = (im < 140).astype(np.uint8)
    hl = cv2.morphologyEx((im < 190).astype(np.uint8), cv2.MORPH_OPEN, np.ones((1, 40), np.uint8))
    nl = b & (1 - cv2.dilate(hl, np.ones((3, 1), np.uint8)))
    nl = cv2.morphologyEx(nl, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    e = cv2.erode(nl, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, ke))
    k, lab, st, cen = cv2.connectedComponentsWithStats(e)
    return [(float(cen[i][0]), float(cen[i][1]), int(st[i][4])) for i in range(1, k) if st[i][4] >= 3]
if __name__ == '__main__':
    n = int(sys.argv[1]); im = cv2.imread(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
    S, _, _ = staves(im); H = fheads(im, S); names = 'CDEFGAB'
    for si, s in enumerate(S):
        sp = (s[4] - s[0]) / 4
        row = sorted(h for h in H if min(range(len(S)), key=lambda j: abs(h[1] - np.mean(S[j]))) == si and h[0] > 110)
        out = []
        for x, y, a in row:
            top = localpitch(im, x, y, sp, s[0]); hs = (y - top) / (sp / 2); d = 5 - round(hs)
            out.append(f'{x:.0f}:{names[d % 7]}{3 + d // 7}({hs:.1f})')
        print(f'rigo{si+1}:', ' '.join(out))
