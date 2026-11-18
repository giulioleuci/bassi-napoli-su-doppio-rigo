# Bassi di Jacopo Napoli su doppio rigo

Trascrizione su doppio rigo degli 80 bassi di *Bassi per lo studio dell'armonia complementare* di Jacopo Napoli, pronti per gli esercizi di armonizzazione.

**[Bassi_completi.pdf](Bassi_completi.pdf)**: copertina, indice e 80 esercizi.

## ⚠️ Attenzione: trascrizione fatta da una AI

La trascrizione dal PDF originale a MusicXML è stata fatta da un'intelligenza artificiale e **può contenere errori** (note, alterazioni, durate, chiavi, tempi, pause, legature).
**Controlla ogni esercizio contro l'originale prima di usarlo.**

## Contenuto

- `musicxml/` – i 80 file sorgente `basso_01.musicxml` … `basso_80.musicxml`. Correggi qui gli errori.
- `correggi.py` / `correzioni.txt` – pipeline di correzione degli errori OCR (vedi sotto).
- `build.py` – converte MusicXML → LilyPond → PDF e lo unisce alla copertina.
- `copertina.tex` / `copertina.pdf` – copertina (XeLaTeX).

## Rigenerare il PDF

Servono `lilypond` (con `musicxml2ly`), `pdfunite` (poppler-utils) e il font EB Garamond.

```sh
python3 build.py   # scrive Bassi_completi.pdf
```

## Correggere errori OCR

1. Elenca gli errori in `correzioni.txt`, una riga ciascuno: `ESERCIZIO BATTUTA RIGO NOTA: AZIONE`.
   - `RIGO`: `alto` o `basso`; `NOTA`: n-esima nota/pausa di quel rigo nella battuta (da 1).
   - `AZIONE`: `fa#3` (altezza), `durata 1/8` (1, 1/2, 1/4, 1/8, 1/16), `pausa`.
   - Esempio: `3 5 basso 2: fa#3`
2. `python3 correggi.py` applica le correzioni ai MusicXML (e li formatta); le righe applicate sono marcate `#fatto`, quindi rilanciarlo è sicuro.
3. `python3 correggi.py -b` fa lo stesso e poi rigenera il PDF (`build.py`).

## Segnalare errori

Apri una issue o una pull request indicando il numero dell'esercizio e la battuta.

## Diritti

L'opera originale appartiene ai rispettivi titolari; questo repository contiene solo la trascrizione e non include la scansione originale.
