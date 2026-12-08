#!/usr/bin/env python3
"""python3 tools/zc.py N riga lato x0 x1 out [sc]: ritaglio della metà (come nell'immagine N_riga{lato}.png, coordinate viste, x0..x1) a sc (def 5) ingrandimenti."""
import sys, json
from PIL import Image
S = '/tmp/claude-1000/s/401335465236/scratchpad'
n, k, lato, x0, x1, out = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
sc = int(sys.argv[7]) if len(sys.argv) > 7 else 5
m = json.load(open(f'{S}/r/{n}_{k}.json')); u = m['xa'] if lato == 'a' else m['mid'] - 40
im = Image.open(f'/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/IMMAGINI_BASSI/basso_{n:02d}.png').convert('L')
c = im.crop((u + x0 // 2, m['y0'] + 40, u + x1 // 2, m['y0'] + 170)); c.resize((c.width * sc, c.height * sc), Image.LANCZOS).save(out)
