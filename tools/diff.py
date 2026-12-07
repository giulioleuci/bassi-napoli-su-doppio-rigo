#!/usr/bin/env python3
"""Confronta due trascrizioni battuta per battuta sul SUONO (alterazioni risolte). python3 tools/diff.py A.txt B.txt"""
import re, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from bt import keyalt
def load(p):
    d, key, out = {}, 0, {}
    for l in open(p):
        if not l.strip() or l[0] == '#' or '|' not in l: continue
        h, b = l.split('|', 1); bar = int(h.split()[0])
        m = re.search(r'\[key (-?\d+)\]', h)
        if m: key = int(m[1])
        t = re.search(r'\[time [^\]]*\]', h)
        kal, state, toks, prev = keyalt(key), {}, [], None
        for tk in b.split():
            fig = re.match(r'\{.*?\}', tk); tk = tk[fig.end():] if fig else tk
            sl = ''.join(c for c in tk if c in '()'); tk = tk.rstrip('()')
            tie = '~' if tk.endswith('~') else ''; tk = tk.rstrip('~')
            pc, du = tk.rsplit(':', 1)
            if pc != 'R':
                g = re.fullmatch(r'(do|re|mi|fa|sol|la|si)(##|bb|#|b|n)?(\d)(!?)', pc)
                st = {'do':'C','re':'D','mi':'E','fa':'F','sol':'G','la':'A','si':'B'}[g[1]]
                cur = state.get((st, g[3]), kal.get(st, 0))
                al = {'#':1,'##':2,'b':-1,'bb':-2,'n':0}.get(g[2], cur)
                if g[2] is None and prev and prev[0] == (st, g[3]): al = prev[1]
                state[(st, g[3])] = al
                name = st + {0:'',1:'#',2:'x',-1:'b',-2:'bb'}[al] + g[3]
                prev = ((st, g[3]), al) if tie else None
            else: name = 'R'; prev = None
            toks.append(f'{name}:{du}{tie}{sl}')
        out[bar] = toks; d[bar] = (f'key{key}' + (' ' + t[0] if t else ''), toks)
    return d
a, b = load(sys.argv[1]), load(sys.argv[2])
n = 0
hdr = lambda d: [(k, d[k][0]) for k in sorted(d) if k == min(d) or d[k][0] != d[k-1][0]] if d else []
if hdr(a) != hdr(b): print('HEADER A', hdr(a), 'B', hdr(b))
for k in sorted(set(a) | set(b)):
    if k not in a or k not in b: print(f'b{k}: solo in {"A" if k in a else "B"}'); n += 1; continue
    if a[k][1] != b[k][1]: print(f'b{k}:\n   A {" ".join(a[k][1])}\n   B {" ".join(b[k][1])}'); n += 1
print(f'-- {n} battute diverse su {len(a)}/{len(b)}')
