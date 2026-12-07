#!/usr/bin/env python3
"""Controlli di plausibilità su un file testo-basso. python3 tools/check.py file.txt"""
import re, sys
N = {'do': 0, 're': 1, 'mi': 2, 'fa': 3, 'sol': 4, 'la': 5, 'si': 6}
PC = {'do': 0, 're': 2, 'mi': 4, 'fa': 5, 'sol': 7, 'la': 9, 'si': 11}
def main(path):
    ts = (4, 4); key = 0; prev = None; prevtie = False
    for l in open(path):
        if not l.strip() or l[0] == '#': continue
        hd, body = l.split('|', 1); bar = hd.split()[0]
        m = re.search(r'\[time (\d+)/(\d+)', hd)
        if m: ts = (int(m[1]), int(m[2]))
        tot = 0
        for t in body.split():
            t = re.sub(r'^\{.*?\}', '', t); t = t.rstrip('()'); tie = t.endswith('~'); t = t.rstrip('~')
            pc, d = t.rsplit(':', 1); tot += int(d)
            if pc == 'R': prev = None; continue
            g = re.fullmatch(r'(do|re|mi|fa|sol|la|si)(##|bb|#|b|n)?(\d)', pc.rstrip('!?'))
            dn = 7 * int(g[3]) + N[g[1]]
            if prev is not None and not prevtie:
                iv = abs(dn - prev)
                if iv > 7: print(f'  b{bar}: salto >8a ({iv+1}a) -> {pc}')
                elif iv in (6, 8) : print(f'  b{bar}: salto {iv+1}a (7a/9a?) -> {pc}')
            elif prev is not None and dn != prev: print(f'  b{bar}: legatura tra note diverse -> {pc}')
            prev, prevtie = dn, tie
        if tot != 16 * ts[0] // ts[1]: print(f'  b{bar}: durata {tot} != {16*ts[0]//ts[1]}')
if __name__ == '__main__': main(sys.argv[1])
