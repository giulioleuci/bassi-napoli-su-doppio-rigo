#!/usr/bin/env python3
"""python3 tools/tm.py N : teste PIENE via template matching (ellisse inclinata) su immagine senza righe; altezza con righe locali. Stampa per rigo x:Nota(hs)."""
import sys, numpy as np, cv2
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'; sys.path.insert(0, R + '/tools')
from staff import staves
from lp import localpitch
def tmpl(sp):
    a, b = sp * 0.62, sp * 0.45   # semiassi testa piena
    t = np.zeros((int(sp * 1.6), int(sp * 1.6)), np.uint8)
    cv2.ellipse(t, (t.shape[1] // 2, t.shape[0] // 2), (int(a), int(b)), -25, 0, 360, 255, -1)
    return t
def filled(im, S):
    b = ((im < 140) * 255).astype(np.uint8)
    hl = cv2.morphologyEx((im < 190).astype(np.uint8), cv2.MORPH_OPEN, np.ones((1, 40), np.uint8))
    nl = b.copy(); nl[cv2.dilate(hl, np.ones((3, 1), np.uint8)) > 0] = 0
    nl = cv2.morphologyEx(nl, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    sp = (S[0][4] - S[0][0]) / 4
    t = tmpl(sp)
    r = cv2.matchTemplate(nl, t, cv2.TM_CCOEFF_NORMED)
    pts = []
    ys, xs = np.where(r > 0.62)
    cand = sorted(zip(r[ys, xs], xs, ys), reverse=True)
    for sc, x, y in cand:
        cx, cy = x + t.shape[1] / 2, y + t.shape[0] / 2
        if all((cx - p[0]) ** 2 + (cy - p[1]) ** 2 > (sp * 0.8) ** 2 for p in pts): pts.append((cx, cy, sc))
    return pts, sp
if __name__ == '__main__':
    n = int(sys.argv[1]); im = cv2.imread(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
    S, _, _ = staves(im); pts, sp = filled(im, S)
    names = 'CDEFGAB'
    for si, s in enumerate(S):
        row = sorted([p for p in pts if min(range(len(S)), key=lambda j: abs(p[1] - np.mean(S[j]))) == si and p[0] > 110])
        out = []
        for x, y, sc in row:
            top = localpitch(im, x, y, (s[4] - s[0]) / 4, s[0]); hs = (y - top) / (((s[4] - s[0]) / 4) / 2); d = 5 - round(hs)
            out.append(f'{x:.0f}:{names[d % 7]}{3 + d // 7}({hs:.1f})')
        print(f'rigo{si+1}:', ' '.join(out))
