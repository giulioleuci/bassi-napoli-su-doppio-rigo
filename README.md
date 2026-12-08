# Bassi di Jacopo Napoli su doppio rigo

Trascrizione su doppio rigo degli 80 bassi di *Bassi per lo studio dell'armonia complementare* di Jacopo Napoli, pronti per gli esercizi di armonizzazione.

**[Bassi_completi.pdf](Bassi_completi.pdf)**: copertina, indice e 80 esercizi.

## ⚠️ Attenzione: trascrizione fatta da una AI

La trascrizione dal PDF originale a MusicXML è stata fatta da un'intelligenza artificiale e **può contenere errori** (note, alterazioni, durate, chiavi, tempi, pause, legature).
**Controlla ogni esercizio contro l'originale prima di usarlo.**

È presente anche una lettura OMR automatica ottenuta con [HOMR](https://github.com/liebharc/homr) in `BASSI_HOMR/` (un MusicXML per basso e `Bassi_completi_HOMR.pdf`), utile come confronto.

## Contenuto

- `musicxml/` – 80 file sorgente `basso_01.musicxml` … `basso_80.musicxml` (da correggere qui).
- `BASSI_HOMR/` – lettura OMR alternativa generata con HOMR.
- `correggi.py` / `correzioni.txt` – applica correzioni puntuali ai MusicXML.
- `build.py` – genera i PDF dei singoli bassi e assembla `Bassi_completi.pdf`.
- `copertina.tex` / `copertina.pdf` – copertina.

## Rigenerare il PDF

Servono `lilypond` (con `musicxml2ly`), `pdfunite` (poppler-utils) e il font EB Garamond.

```sh
python3 build.py   # scrive Bassi_completi.pdf
```

## Correggere errori

1. Aggiungi una riga in `correzioni.txt`: `ESERCIZIO BATTUTA NOTA: AZIONE`.
   - `NOTA`: n-esima nota/pausa del basso nella battuta (da 1).
   - `AZIONE`: `fa#3` (altezza), `durata 1/8` (`1`, `1/2`, `1/4`, `1/8`, `1/16`), `pausa`.
   - Esempio: `3 5 2: fa#3`
2. `python3 correggi.py` applica le correzioni (marca le righe applicate con `#fatto`).
3. `python3 correggi.py -b` applica le correzioni e rigenera il PDF.

## Segnalare errori

Apri una issue o una pull request indicando il numero dell'esercizio e la battuta.

## Diritti

L'opera originale appartiene ai rispettivi titolari; questo repository contiene solo trascrizioni e non include la scansione originale.
