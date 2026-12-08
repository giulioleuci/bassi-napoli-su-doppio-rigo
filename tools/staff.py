import numpy as np, cv2
def staves(im):
    """righi: bande dense di inchiostro orizzontale + adattamento di 5 righe equidistanti. Ritorna (lista di 5 y, maschera<150, linee)."""
    b = (im < 190).astype(np.uint8)
    hl = cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((1, 40), np.uint8))
    p = hl.sum(1).astype(float)
    th = 0.2 * im.shape[1]
    ys = [y for y in range(len(p)) if p[y] > th]
    g = []
    for y in ys:
        if g and y - g[-1][-1] <= 40: g[-1].append(y)
        else: g.append([y])
    S = []
    for r in g:
        lo, hi = r[0], r[-1]
        best = None
        for sp10 in range(100, 260, 2):
            sp = sp10 / 10
            for y0 in np.arange(lo - 2, hi - 4 * sp + 3, 0.5):
                ysx = [int(round(y0 + i * sp)) for i in range(5)]
                if ysx[-1] >= len(p): continue
                vals = [p[max(0, v - 1):v + 2].max() for v in ysx]; sc = min(vals) * 5 + sum(vals) * 0.2
                if best is None or sc > best[0]: best = (sc, y0, sp)
        if best: S.append([best[1] + i * best[2] for i in range(5)])
    return S, (im < 150).astype(np.uint8), hl
