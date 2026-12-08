#!/usr/bin/env python3
"""Affianca immagine originale (sopra) e render LilyPond della trascrizione (sotto). python3 tools/cmp.py N OUTDIR"""
import sys, subprocess, os
from PIL import Image
n, out = int(sys.argv[1]), sys.argv[2]
R = '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'
w = os.path.join(out, f'w{n}'); os.makedirs(w, exist_ok=True)
subprocess.run(['musicxml2ly', '-o', f'{w}/b.ly', f'{R}/musicxml/basso_{n:02d}.musicxml'], capture_output=True)
src = open(f'{w}/b.ly').read().replace('\\header', '\\header { tagline = ##f } \\header', 1) if False else open(f'{w}/b.ly').read()
subprocess.run(['lilypond', '--png', '-dresolution=130', '-dno-point-and-click', '-o', f'{w}/b', f'{w}/b.ly'], capture_output=True)
a = Image.open(f'{R}/IMMAGINI_BASSI/basso_{n:02d}.png').convert('RGB')
b = Image.open(f'{w}/b.png').convert('L')
bb = b.point(lambda v: 0 if v > 250 else 255).getbbox()
# togli titolo/sottotitolo e footer: tieni dal 1° rigo
b = b.crop((0, 95, b.width, bb[3] - 40)).convert('RGB')
W = 1500; a = a.resize((W, int(a.height * W / a.width)), Image.LANCZOS); b = b.resize((W, int(b.height * W / b.width)), Image.LANCZOS)
c = Image.new('RGB', (W, a.height + b.height + 20), 'white'); c.paste(a, (0, 0)); c.paste(b, (0, a.height + 20)); c.save(f'{out}/{n}.png')
