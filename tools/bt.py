#!/usr/bin/env python3
"""Basso <-> testo.  python3 tools/bt.py dump N > f.txt ; python3 tools/bt.py build N f.txt
Riga: 'BAR [key K] [time a/b sym] | tok tok ...'  tok = [{fig}]pitch:dur[~]  (R = pausa, dur in sedicesimi, ~ = legata alla successiva,
pitch = do|re|mi|fa|sol|la|si + (#|##|b|bb|n) + ottava; '!' finale = forza alterazione, '?' = forzata tra parentesi)  Ultima riga: barra finale automatica."""
import re, sys
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
IT = dict(C='do', D='re', E='mi', F='fa', G='sol', A='la', B='si'); ST = {v: k for k, v in IT.items()}
SYM = {1: '#', 2: '##', -1: 'b', -2: 'bb', 0: ''}
ACC = {1: 'sharp', 2: 'double-sharp', -1: 'flat', -2: 'flat-flat', 0: 'natural'}
TYPE = {32: ('breve', 0), 24: ('whole', 1), 16: ('whole', 0), 12: ('half', 1), 8: ('half', 0), 6: ('quarter', 1), 4: ('quarter', 0), 3: ('eighth', 1), 2: ('eighth', 0), 1: ('16th', 0)}
ORDER = 'FCGDAEB'
def keyalt(fifths):  # step -> alter in chiave
    d = {}
    for i in range(abs(fifths)):
        d[ORDER[i] if fifths > 0 else ORDER[::-1][i]] = 1 if fifths > 0 else -1
    return d

def dump(n):
    kal = {}
    r = ET.parse(ROOT / f'musicxml/basso_{n:02d}.musicxml').getroot()
    out = []
    for m in r.iter('measure'):
        h = ''
        a = m.find('attributes')
        if a is not None:
            k, t = a.find('key'), a.find('time')
            if k is not None: h += f" [key {k.findtext('fifths')}]"
            if t is not None: h += f" [time {t.findtext('beats')}/{t.findtext('beat-type')} {t.get('symbol', 'n')}]"
        toks, fig = [], ''
        if a is not None and a.find('key') is not None: kal = keyalt(int(a.find('key').findtext('fifths')))
        state = {}
        for x in m:
            if x.tag == 'direction':
                fig = '{' + x.find('.//words').text + '}'
            if x.tag != 'note' or x.findtext('staff') != '2': continue
            d = int(x.findtext('duration'))
            if x.find('rest') is not None: s = 'R'
            else:
                p = x.find('pitch'); al = int(float(p.findtext('alter') or 0))
                st, o = p.findtext('step'), p.findtext('octave')
                cur = state.get((st, o), kal.get(st, 0))
                s = IT[st] + (('n' if al == 0 else SYM[al]) if al != cur else '') + o
                state[(st, o)] = al
            s = fig + s + f':{d}'; fig = ''
            if any(t.get('type') == 'start' for t in x.findall('tie')): s += '~'
            toks.append(s)
        out.append(f"{m.get('number')}{h}| " + ' '.join(toks))
    return '\n'.join(out) + '\n'

def build(n, txt):
    p = ROOT / f'musicxml/basso_{n:02d}.musicxml'
    src = p.read_text()
    head = src[:src.index('    <measure number="1">')]
    key, ts, sym = 0, (4, 4), 'common'
    ms, prev_tie = [], None
    lines = [l for l in txt.splitlines() if l.strip() and not l.startswith('#')]
    for li, l in enumerate(lines):
        hd, body = l.split('|', 1)
        bar = int(hd.split()[0]); attrs = ''
        mk = re.search(r'\[key (-?\d+)\]', hd); mt = re.search(r'\[time (\d+)/(\d+) (\w+)\]', hd)
        if mk: key = int(mk[1])
        if mt: ts = (int(mt[1]), int(mt[2])); sym = mt[3]
        if mk or mt or li == 0:
            attrs = '<attributes><divisions>4</divisions>' + f'<key><fifths>{key}</fifths></key>'
            attrs += f'<time{"" if sym == "n" else f" symbol=\"{sym}\""}><beats>{ts[0]}</beats><beat-type>{ts[1]}</beat-type></time>'
            if li == 0: attrs += '<staves>2</staves><clef number="1"><sign>G</sign><line>2</line></clef><clef number="2"><sign>F</sign><line>4</line></clef>'
            attrs += '</attributes>'
        mlen = 16 * ts[0] // ts[1]
        x = f'<measure number="{bar}">' + ('<print />' if li == 0 else '') + attrs
        x += f'<note print-object="no" print-spacing="yes"><rest measure="yes" /><duration>{mlen}</duration><voice>1</voice><staff>1</staff></note><backup><duration>{mlen}</duration></backup>'
        kal = keyalt(key); state = {}; tot = 0
        for t in body.split():
            fig, acc = '', None
            f = re.match(r'\{(.*?)\}', t)
            if f: fig, t = f[1], t[f.end():]
            sl = ''.join(c for c in t if c in '()'); t = t.rstrip('()')
            tie = t.endswith('~'); t = t.rstrip('~')
            pc, d = t.rsplit(':', 1); d = int(d); tot += d
            typ, dot = TYPE[d]
            if fig: x += f'<direction placement="above"><direction-type><words>{fig}</words></direction-type><staff>2</staff></direction>'
            x += '<note>'
            if pc == 'R': x += '<rest />'
            else:
                force = pc.endswith(('!', '?')); par = pc.endswith('?'); pc = pc.rstrip('!?')
                g = re.fullmatch(r'(do|re|mi|fa|sol|la|si)(##|bb|#|b|n)?(\d)', pc)
                if not g: raise SystemExit(f'bar {bar}: token {t}')
                step, o = ST[g[1]], g[3]
                al = {'#': 1, '##': 2, 'b': -1, 'bb': -2, 'n': 0}.get(g[2])
                cur = state.get((step, o), kal.get(step, 0))
                if al is None: al = prev_tie[2] if prev_tie and prev_tie[:2] == (step, o) else cur
                acc = ACC[al] if (al != cur or force) else None
                state[(step, o)] = al
                x += f'<pitch><step>{step}</step>' + (f'<alter>{al}</alter>' if al else '') + f'<octave>{o}</octave></pitch>'
            x += f'<duration>{d}</duration>'
            ties = ''
            if pc != 'R':
                if prev_tie and prev_tie == (step, o, al): ties += '<tie type="stop"/>'
                if tie: ties += '<tie type="start"/>'
                if prev_tie and prev_tie == (step, o, al): acc = None
            x += ties + '<voice>2</voice>' + f'<type>{typ}</type>' + ('<dot />' if dot else '')
            if pc != 'R' and acc: x += f'<accidental{" parentheses=\"yes\"" if par else ""}>{acc}</accidental>'
            x += '<staff>2</staff>'
            tstop = pc != 'R' and prev_tie and prev_tie == (step, o, al)
            nt = ('<tied type="stop" orientation="under"/>' if tstop else '') + ('<tied type="start" orientation="under"/>' if tie and pc != 'R' else '')
            if ')' in sl: nt += '<slur type="stop" number="1"/>'
            if '(' in sl: nt += '<slur type="start" number="1"/>'
            if nt: x += '<notations>' + nt + '</notations>'
            x += '</note>'
            prev_tie = (step, o, al) if tie and pc != 'R' else None
        if tot != mlen: print(f'ATTENZIONE battuta {bar}: durata {tot} != {mlen}', file=sys.stderr)
        if li == len(lines) - 1:  # corona sull'ultima nota (presente in tutte le immagini)
            i = x.rfind('</note>'); seg = x[:i]
            seg = seg[:-len('</notations>')] + '<fermata type="upright"/></notations>' if seg.endswith('</notations>') else seg + '<notations><fermata type="upright"/></notations>'
            x = seg + x[i:]
        if li == len(lines) - 1: x += '<barline location="right"><bar-style>light-light</bar-style></barline>'
        ms.append(x + '</measure>')
    out = head + ''.join(ms) + '</part></score-partwise>'
    p.write_text(out)
    ET.parse(p)  # valida
    t = ET.parse(p); ET.indent(t); t.write(p, encoding='utf-8', xml_declaration=True)

if __name__ == '__main__':
    c, n = sys.argv[1], int(sys.argv[2])
    if c == 'dump': sys.stdout.write(dump(n))
    else: build(n, Path(sys.argv[3]).read_text())
