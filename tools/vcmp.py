#!/usr/bin/env python3
"""python3 tools/vcmp.py N : confronta teste piene rilevate (heads.py) con trascrizioni/N.txt (solo durate <=4). Stampa differenze con battuta e x."""
import sys, re, difflib, subprocess, numpy as np, cv2
from scipy.ndimage import binary_fill_holes
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'
def detect(n):
    im = cv2.imread(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
    import sys; sys.path.insert(0, R + '/tools'); from staff import staves as _st
    staves, b, hl = _st(im)
    nl = b & (1 - cv2.dilate(hl, np.ones((3, 1), np.uint8)))
    nl = cv2.morphologyEx(nl, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    nl = binary_fill_holes(nl).astype(np.uint8)
    nl = cv2.morphologyEx(nl, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 9)))
    k, lab, st, cen = cv2.connectedComponentsWithStats(nl)
    res = []
    for si, s in enumerate(staves):
        sp = (s[4] - s[0]) / 4; top = s[0]
        xs = np.where(hl[int(s[0]) - 2:int(s[4]) + 3].sum(0) > 0)[0]; left = xs.min()
        out = []
        for i in range(1, k):
            x, y, w, h, a = st[i]; cx, cy = cen[i]
            if a < 80 or w > 45 or cx < left + 130: continue
            if min(range(len(staves)), key=lambda j: abs(cy - np.mean(staves[j]))) != si: continue
            if not (top - 6 * sp < cy < s[4] + 6 * sp): continue
            hs = (cy - top) / (sp / 2)
            d = 5 - round(hs); out.append((cx, 'CDEFGAB'[d % 7] + str(3 + d // 7), hs))
        out.sort(); res += [(si + 1,) + o for o in out]
    return res
n = int(sys.argv[1])
dets = detect(n)
M = {'do': 'C', 're': 'D', 'mi': 'E', 'fa': 'F', 'sol': 'G', 'la': 'A', 'si': 'B'}
notes = []
for line in open(f'{R}/trascrizioni/{n}.txt'):
    m = re.match(r'(\d+)(?: \[[^\]]*\])*\|(.*)', line.strip())
    if not m: continue
    for t in m.group(2).split():
        g = re.match(r'(?:\{[^}]*\})?(do|re|mi|fa|sol|la|si)(##|bb|#|b|n)?(\d)[!?~]*:(\d+)', t)
        if g: notes.append((int(m.group(1)), M[g.group(1)] + g.group(3)))
a = [x[1] for x in notes]; b = [d[2] for d in dets]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal': continue
    print(f'{op}: dump b{notes[i1][0] if i1 < len(notes) else "?"} {a[i1:i2]}  vs  img {[(dets[j][0], round(dets[j][1]), dets[j][2], round(dets[j][3], 1)) for j in range(j1, j2)]}')
print(n, 'dump', len(a), 'img', len(b))
