#!/usr/bin/env python3
"""python3 tools/ann.py N OUTDIR : righi ingranditi con numeri di battuta (blu, sopra le stanghette) e guide rosse sui tagli addizionali (C4,E4 sopra; E2,C2 sotto)."""
import sys, numpy as np, cv2
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'
n, out = int(sys.argv[1]), sys.argv[2]
im = cv2.imread(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png', 0)
import sys; sys.path.insert(0, R + '/tools'); from staff import staves as _st
staves, b, hl = _st(im)
col = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
mnum = 1
for si, s in enumerate(staves):
    sp = (s[4] - s[0]) / 4
    xs = np.where(hl[int(s[0]) - 2:int(s[4]) + 3].sum(0) > 0)[0]; x0, x1 = xs.min(), xs.max()
    # stanghette: colonne scure per tutta l'altezza del rigo
    y0, y1 = int(s[0]), int(s[4])
    v = b[y0:y1 + 1, :].sum(0) > 0.85 * (y1 - y0)
    up = b[max(0,int(y0 - 0.6 * sp)):int(y0 - 0.45 * sp)].max(0) > 0; dn = b[int(y1 + 0.45 * sp):int(y1 + 0.6 * sp)].max(0) > 0
    v = v & ~up & ~dn
    bars = []
    for x in np.where(v)[0]:
        if x < x0 - 3 or x > x1 + 3: continue
        if bars and x - bars[-1][-1] <= 6: bars[-1].append(x)
        else: bars.append([x])
    bars = [int(np.mean(g)) for g in bars]
    # niente stanghetta iniziale (x0) né finale doppia già contata: numera le battute tra stanghette
    edges = [x0] + [x for x in bars if x > x0 + 25] 
    if edges[-1] < x1 - 25: edges.append(x1)
    # collassa stanghette doppie finali
    clean = [edges[0]]
    for x in edges[1:]:
        if x - clean[-1] > 40: clean.append(x)
    for a, c in zip(clean[:-1], clean[1:]):
        pass #cv2.putText(col, str(mnum), (int((a + c) / 2) - 8, int(s[0] - 4.2 * sp)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 0, 0), 2); mnum += 1
    for k in (2, 4):
        yy = int(s[0] - k * sp / 2 * 1.0 * 1); cv2.line(col, (x0, int(s[0] - sp * k / 2 * 2 / 2 * 1) - 0), (x0, int(s[0] - sp * k / 2 * 2 / 2 * 1)), (0, 0, 255), 1)
    for k, ylev in ((1, s[0] - sp), (2, s[0] - 2 * sp)):   # C4, E4
        cv2.line(col, (x0, int(ylev)), (x1, int(ylev)), (0, 0, 255), 1)
    for ylev in (s[4] + sp, s[4] + 2 * sp):                # E2, C2
        cv2.line(col, (x0, int(ylev)), (x1, int(ylev)), (0, 0, 255), 1)
    c = col[max(0, int(s[0] - 5.5 * sp)):int(s[4] + 3.2 * sp)]
    xa = max(0, x0 - 60); xb = min(c.shape[1], x1 + 20); mid = (xa + xb) // 2
    for h, (u, w) in enumerate(((xa, mid + 40), (mid - 40, xb))):
        cc = cv2.resize(c[:, u:w], None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
        cv2.imwrite(f'{out}/a{n}_{si+1}{"ab"[h]}.png', cc)
print(n, len(staves), 'righi, battute', mnum - 1)
