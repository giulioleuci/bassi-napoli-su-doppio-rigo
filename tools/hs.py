#!/usr/bin/env python3
"""python3 tools/hs.py N [rigo] : teste rilevate con mezzi-passi da A3 (0=A3,1=G3,2=F3,3=E3,4=D3,5=C3,6=B2,7=A2,8=G2; negativi sopra). Frazione >0.35 = ambigua."""
import sys
sys.argv = [sys.argv[0], sys.argv[1]] + sys.argv[2:]
src = open('/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/tools/vcmp.py').read().split("n = int(sys.argv[1])")[0]
exec(src)
n = int(sys.argv[1]); r = int(sys.argv[2]) if len(sys.argv) > 2 else None
cur = None
for s, x, nm, hs in detect(n):
    if r and s != r: continue
    if s != cur: print(f'-- rigo {s}'); cur = s
    print(f'{x:.0f}:{nm}({hs:.1f})', end=' ')
print()
