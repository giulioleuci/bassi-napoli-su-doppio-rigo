#!/usr/bin/env python3
"""python3 tools/zoom.py N x0 y0 x1 y1 SCALE out.png   (coordinate dell'immagine originale 855 px di larghezza; x1/y1 = 0 -> fino al bordo)"""
import sys
from PIL import Image, ImageOps
n, x0, y0, x1, y1, sc = map(int, sys.argv[1:7])
im = Image.open(f'/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/IMMAGINI_BASSI/basso_{n:02d}.png').convert('L')
x1 = x1 or im.width; y1 = y1 or im.height
c = ImageOps.autocontrast(im.crop((x0, y0, x1, y1)), cutoff=1)
c.resize((c.width * sc, c.height * sc), Image.LANCZOS).save(sys.argv[7])
