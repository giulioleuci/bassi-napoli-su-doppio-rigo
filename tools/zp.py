#!/usr/bin/env python3
"""python3 tools/zp.py N riga parte x y out [w h sc] : zg.py su coordinate viste in z3.py (3x, 3 parti)."""
import sys, json, subprocess
S = '/tmp/claude-1000/s/401335465236/scratchpad'
n, k, i, x, y, out = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
m = json.load(open(f'{S}/r/{n}_{k}.json')); xa = m['xa']; xb = 2 * m['mid'] - xa; w = (xb - xa) / 3
X = int(xa + (i - 1) * w - 25 + x / 3); Y = int(m['y0'] + 25 + y / 3)
subprocess.run(['python3', '/home/giulio/Desktop/bassi-napoli-su-doppio-rigo/tools/zg.py', str(n), str(X), str(Y), out] + sys.argv[7:])
