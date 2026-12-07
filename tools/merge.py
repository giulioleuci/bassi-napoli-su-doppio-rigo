#!/usr/bin/env python3
"""python3 tools/merge.py DIR_A DIR_B DECISIONS OUTDIR  — base B, override per battuta. DECISIONS: 'N bar A' | 'N bar B' | 'N bar <riga testo>'"""
import sys, re, collections
A, B, dec, out = sys.argv[1:5]
def load(p):
    L = collections.OrderedDict()
    for l in open(p):
        if l.strip() and l[0] != '#' and '|' in l: L[int(re.match(r'\d+', l)[0])] = l.rstrip('\n')
    return L
D = collections.defaultdict(dict)
for l in open(dec):
    l = l.strip()
    if not l or l[0] == '#': continue
    n, bar, rest = l.split(None, 2); D[int(n)][int(bar)] = rest
import os
for n in range(43, 81):
    a, b = load(f'{A}/{n}.txt'), load(f'{B}/{n}.txt')
    lines = []
    for k, line in b.items():
        r = D[n].get(k)
        if r == 'A': line = a[k]
        elif r and r != 'B':
            hd = line.split('|', 1)[0]; line = f'{hd}| {r}'
        lines.append(line)
    open(f'{out}/{n}.txt', 'w').write('\n'.join(lines) + '\n')
