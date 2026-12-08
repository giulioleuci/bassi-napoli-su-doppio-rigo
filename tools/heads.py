#!/usr/bin/env python3
"""python3 tools/heads.py N : rileva teste di nota per rigo e stampa altezze approx (a=A3 riga alta). Solo aiuto: ledger/ottave da verificare."""
import sys, numpy as np, cv2
from scipy.ndimage import binary_fill_holes
n = int(sys.argv[1])
im = cv2.imread(f'/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
b = (im < 150).astype(np.uint8)
hl = cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((1, 60), np.uint8))   # righe del pentagramma
p = hl.sum(1); ys = np.where(p > 0.3 * im.shape[1])[0]
# raggruppa in linee, poi in righi da 5
lines = []
for y in ys:
    if lines and y - lines[-1][-1] <= 3: lines[-1].append(y)
    else: lines.append([y])
lines = [np.mean(l) for l in lines]
staves = [lines[i:i+5] for i in range(0, len(lines) - 4, 5)]
nl = b & (1 - cv2.dilate(hl, np.ones((3, 1), np.uint8)))
nl = cv2.morphologyEx(nl, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
nl = binary_fill_holes(nl).astype(np.uint8)
nl = cv2.morphologyEx(nl, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 9)))
k, lab, st, cen = cv2.connectedComponentsWithStats(nl)
names = 'DEFGABC'
def nm(h):  # h = mezzi passi sotto A3 (A3=0)
    idx = 5 - h   # A=5 in 'CDEFGAB' posizione diatonica da C
    d = (5 + (-h)) ; o = 3 + d // 7
    return 'CDEFGAB'[d % 7] + str(o)
for si, s in enumerate(staves):
    sp = (s[4] - s[0]) / 4
    top = s[0]; out = []
    for i in range(1, k):
        x, y, w, h, a = st[i]; cx, cy = cen[i]
        if a < 80 or w > 45: continue
        if not (top - 6 * sp < cy < s[4] + 6 * sp): continue
        # appartiene a questo rigo se più vicino
        if min(abs(cy - np.mean(t)) for t in staves) != abs(cy - np.mean(s)): continue
        hs = round((cy - top) / (sp / 2))
        out.append((cx, nm(hs)))
    out.sort()
    print(f'rigo{si+1}:', ' '.join(f'{x:.0f}:{p}' for x, p in out))
