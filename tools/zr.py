#!/usr/bin/env python3
"""python3 tools/zr.py N riga lato(a|b) x y out [w h sc]: come zg.py ma (x,y) sono pixel visti nell'immagine N_riga{a|b}.png (ingrandita 2x) di rows.py; cartella meta = SCRATCH/r"""
import sys, json
n, k, lato, x, y, out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
m = json.load(open(f'/tmp/claude-1000/s/401335465236/scratchpad/r/{n}_{k}.json'))
u = m['xa'] if lato == 'a' else m['mid'] - 40
X = u + x // 2; Y = m['y0'] + y // 2
w, h, sc = (int(a) for a in sys.argv[7:10]) if len(sys.argv) > 9 else (110, 90, 8)
from PIL import Image
im = Image.open(f'/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/IMMAGINI_BASSI/basso_{int(n):02d}.png').convert('L')
c = im.crop((X - w // 2, Y - h // 2, X + w // 2, Y + h // 2)); c.resize((c.width * sc, c.height * sc), Image.LANCZOS).save(out)
