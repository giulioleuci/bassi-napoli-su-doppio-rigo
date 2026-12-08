#!/usr/bin/env python3
"""python3 tools/fix.py N 'B| nuovi token' ...  sostituisce il contenuto della battuta B di trascrizioni/N.txt (mantiene l'intestazione [key..][time..])."""
import sys, re
n = sys.argv[1]; p = f'/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/trascrizioni/{n}.txt'
L = open(p).read().split('\n')
for a in sys.argv[2:]:
    b, t = a.split('|', 1)
    for i, l in enumerate(L):
        m = re.match(r'(\d+)((?: \[[^\]]*\])*)\|', l)
        if m and m.group(1) == b:
            L[i] = f'{b}{m.group(2)}| {t.strip()}'; break
    else: sys.exit(f'battuta {b} non trovata')
open(p, 'w').write('\n'.join(L))
