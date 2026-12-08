#!/usr/bin/env python3
"""python3 tools/lp.py N : altezze con righe locali. Rileva teste (piene e molte vuote) e calcola il mezzo-passo rispetto alla riga A3 locale (fase delle 5 righe stimata nella finestra). Stampa per rigo: x:Nota(hs)."""
import sys, numpy as np, cv2
from scipy.ndimage import binary_fill_holes
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'; sys.path.insert(0, R + '/tools')
from staff import staves
def heads(im, S):
    b = (im < 150).astype(np.uint8)
    hl = cv2.morphologyEx((im < 190).astype(np.uint8), cv2.MORPH_OPEN, np.ones((1, 40), np.uint8))
    nl = b & (1 - cv2.dilate(hl, np.ones((3, 1), np.uint8)))
    nl = cv2.morphologyEx(nl, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    nl = binary_fill_holes(nl).astype(np.uint8)
    nl = cv2.morphologyEx(nl, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 9)))
    k, lab, st, cen = cv2.connectedComponentsWithStats(nl)
    out = []
    for i in range(1, k):
        x, y, w, h, a = st[i]
        if a < 100 or w > 40 or h < 11: continue
        out.append((float(cen[i][0]), float(cen[i][1]), int(w), int(h)))
    return out
def localpitch(im, x, y, sp, gtop):
    """fase locale delle righe (reticolo di passo sp) dal profilo orizzontale nella finestra; ritorna la y della riga A3 più vicina a gtop."""
    x0, x1 = int(max(0, x - 70)), int(min(im.shape[1], x + 70)); y0, y1 = int(max(0, gtop - 3 * sp)), int(min(im.shape[0], gtop + 8 * sp))
    w = (im[y0:y1, x0:x1] < 175).astype(np.uint8)
    hl = cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((1, 45), np.uint8))
    prof = hl.sum(1).astype(float)
    best = None
    for ph in np.arange(-sp / 2, sp / 2, 0.25):
        sc = 0
        for j in range(5):
            p = int(round(gtop - y0 + ph + j * sp))
            if 0 <= p < len(prof): sc += prof[max(0, p - 1):p + 2].max()
        if best is None or sc > best[0]: best = (sc, ph)
    return gtop + best[1]
if __name__ == '__main__':
    n = int(sys.argv[1])
    im = cv2.imread(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
    S, _, _ = staves(im)
    H = heads(im, S)
    names = 'CDEFGAB'
    for si, s in enumerate(S):
        sp = (s[4] - s[0]) / 4
        row = [h for h in H if min(range(len(S)), key=lambda j: abs(h[1] - np.mean(S[j]))) == si and h[0] > 110]
        row.sort()
        out = []
        for x, y, w, h in row:
            top = localpitch(im, x, y, sp, s[0])
            if top is None: out.append(f'{x:.0f}:?'); continue
            hs = (y - top) / (sp / 2); d = 5 - round(hs)
            out.append(f'{x:.0f}:{names[d % 7]}{3 + d // 7}({hs:.1f})')
        print(f'rigo{si+1}:', ' '.join(out))
