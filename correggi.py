#!/usr/bin/env python3
"""Applica correzioni.txt ai MusicXML. Uso: python3 correggi.py [-b]  (-b = poi lancia build.py)

Una riga per errore:  ESERCIZIO BATTUTA RIGO NOTA: AZIONE      (# = commento)
  RIGO = alto|basso ; NOTA = n-esima nota/pausa di quel rigo nella battuta (da 1)
  AZIONE = sol#4 | sib3 | do4      cambia altezza (do re mi fa sol la si, # b x bb, ottava)
         | durata 1/4 | 1/8 | ...  cambia durata (1, 1/2, 1/4, 1/8, 1/16; niente punti)
         | pausa                   la nota diventa pausa
Le righe applicate vengono marcate '#fatto' (rilanciare è sicuro).
"""
import re, subprocess, sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).parent
FILE = ROOT / "correzioni.txt"
STEP = dict(do="C", re="D", mi="E", fa="F", sol="G", la="A", si="B")
ALT = {"#": 1, "##": 2, "x": 2, "b": -1, "bb": -2, "n": 0, "": 0}
TYPE = {"1": "whole", "1/2": "half", "1/4": "quarter", "1/8": "eighth", "1/16": "16th", "1/32": "32nd"}


def apply(es, bar, staff, idx, act, root):
    m = root.find(f".//measure[@number='{bar}']")
    notes = [n for n in m.findall("note") if n.findtext("staff") == str(staff)]
    n = notes[idx - 1]
    a = act.lower().strip()
    if a == "pausa":
        for t in ("pitch", "accidental", "stem", "tie", "notations"):
            for e in n.findall(t): n.remove(e)
        n.insert(0, ET.Element("rest"))
    elif a.startswith("durata"):
        d = a.split()[1]
        div = int(root.find(".//divisions").text)
        n.find("duration").text = str(int(div * 4 * eval(d)))  # d è nel set TYPE (verificato sotto)
        n.find("type").text = TYPE[d]
    else:
        g = re.fullmatch(r"(do|re|mi|fa|sol|la|si)(##|bb|#|b|x|n)?(\d)", a)
        if not g: raise ValueError(f"azione non valida: {act}")
        p = n.find("pitch")
        if p is None:  # era una pausa
            n.remove(n.find("rest")); p = ET.Element("pitch"); n.insert(0, p)
        p.clear()
        for tag, v in (("step", STEP[g[1]]), ("alter", ALT[g[2] or ""]), ("octave", g[3])):
            ET.SubElement(p, tag).text = str(v)
        for e in n.findall("accidental"): n.remove(e)


def main():
    lines, trees = FILE.read_text().splitlines(), {}
    for i, l in enumerate(lines):
        s = l.split("#", 1)[0] if not re.match(r"\s*\d", l) else re.sub(r"\s+#(?!\d).*$", "", l)
        if not re.match(r"\s*\d", s): continue
        g = re.fullmatch(r"\s*(\d+)\s+(\d+)\s+(alto|basso)\s+(\d+)\s*:\s*(.+?)\s*", s)
        if not g: sys.exit(f"riga {i+1} illeggibile: {l}")
        es, bar, rigo, idx, act = int(g[1]), g[2], g[3], int(g[4]), g[5]
        if act.lower().startswith("durata") and act.split()[1] not in TYPE: sys.exit(f"riga {i+1}: durata non ammessa")
        path = ROOT / "musicxml" / f"basso_{es:02d}.musicxml"
        trees.setdefault(es, ET.parse(path))
        try: apply(es, bar, 1 if rigo == "alto" else 2, idx, act, trees[es].getroot())
        except Exception as e: sys.exit(f"riga {i+1}: {e!r}  ({l})")
        lines[i] = "#fatto " + l
    for es, t in trees.items():
        ET.indent(t)  # formatta (2 spazi)
        t.write(ROOT / "musicxml" / f"basso_{es:02d}.musicxml", encoding="utf-8", xml_declaration=True)
    FILE.write_text("\n".join(lines) + "\n")
    print(f"{len(trees)} file modificati")
    if "-b" in sys.argv: subprocess.run([sys.executable, str(ROOT / "build.py")], check=True)


if __name__ == "__main__":
    main()
