#!/usr/bin/env python3
"""python3 tools/rows.py N OUTDIR: righi di basso_N ingranditi 2x in due metà (N_k{a,b}.png) + meta json per zr.py."""
import sys, json, numpy as np
from PIL import Image
n, out = int(sys.argv[1]), sys.argv[2]
im = Image.open(f'/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/IMMAGINI_BASSI/basso_{n:02d}.png').convert('L')
a = np.array(im) < 170
p = a.sum(1); ys = [y for y in range(len(p)) if p[y] > 0.2 * a.shape[1]]
g = []
for y in ys:
    if g and y - g[-1][-1] <= 60: g[-1].append(y)
    else: g.append([y])
for k, r in enumerate(g):
    y0 = max(0, r[0] - 80)
    c = im.crop((0, y0, im.width, min(im.height, r[-1] + 70)))
    xs = np.where((np.array(c) < 170).sum(0) > 8)[0]; xa, xb = max(0, xs.min() - 10), min(c.width, xs.max() + 10); mid = (xa + xb) // 2
    json.dump({'y0': int(y0), 'xa': int(xa), 'mid': int(mid)}, open(f'{out}/{n}_{k+1}.json', 'w'))
    for h, (u, w) in enumerate(((xa, mid + 40), (mid - 40, xb))):
        d = c.crop((u, 0, w, c.height)); d.resize((d.width * 2, d.height * 2), Image.LANCZOS).save(f'{out}/{n}_{k+1}{"ab"[h]}.png')
print(n, len(g), 'righi')
