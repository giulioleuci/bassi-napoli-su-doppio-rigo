#!/usr/bin/env python3
"""python3 tools/z8.py N x y [w h scale] out : ritaglio centrato (x,y) coordinate immagine, con righe del pentagramma tratteggiate in rosso a mezzi-passi (sx)."""
import sys
from PIL import Image
n = int(sys.argv[1]); x, y = int(sys.argv[2]), int(sys.argv[3])
w, h, sc = (int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 7 else (120, 90, 8)
out = sys.argv[-1]
im = Image.open(f'/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/IMMAGINI_BASSI/basso_{n:02d}.png').convert('L')
c = im.crop((x - w // 2, y - h // 2, x + w // 2, y + h // 2)); c.resize((c.width * sc, c.height * sc), Image.LANCZOS).save(out)
