# Istruzioni per verificare e correggere i bassi

Appunti dalla revisione dei bassi 43–80, da riusare per i bassi 1–42.
Obiettivo: XML identici all'immagine in `IMMAGINI_BASSI/` nota per nota, durata per durata, alterazione per alterazione, legatura per legatura.

## Flusso di lavoro

1. **Dump** del basso corrente in testo: `python3 tools/bt.py dump N > trascrizioni/N.txt`.
2. **Confronto con l'immagine**: `python3 tools/cmp.py N OUTDIR` affianca l'originale (sopra) e il render LilyPond (sotto). Guardare l'immagine battuta per battuta.
3. **Correzione in `trascrizioni/N.txt`**: è la sorgente di verità. Rigenerare con `python3 tools/bt.py build N trascrizioni/N.txt`.
4. **Controlli automatici**: `python3 tools/check.py trascrizioni/N.txt` segnala durate che non tornano, salti di 7ª/9ª e legature tra note diverse. Ogni salto segnalato va riverificato sull'immagine (alcuni sono veri, es. 73 b12).
5. **PDF**: `python3 build.py`.
6. Un'altra lettura indipendente (HOMR, un agente, un secondo passaggio) e arbitrare le differenze con ingrandimenti, non a memoria.

### Formato del testo

`BATTUTA [key K] [time a/b sym]| tok …`, durate in sedicesimi (`:4` = semiminima, `:2` = croma, `:1` = semicroma, `:8` = minima, `:16` = semibreve).

| Segno | Significato |
|---|---|
| `~` finale | legatura di valore |
| `( )` | portamento tra note diverse (raro: solo 45 b3–b4 nei bassi 43–80) |
| `#`, `b`, `n` dopo la nota | alterazione |
| `!` finale | alterazione stampata anche se ridondante |
| `?` finale | come `!` ma tra parentesi |
| `{♭5}` davanti alla nota | cifra del basso cifrato (usare i simboli ♭ ♮ ♯, non le lettere) |

Le note senza segno ereditano armatura e alterazioni della battuta, anche oltre la stanghetta se legate.

## Cose imparate

### Altezze
- Un salto di nona o settima è quasi sempre un errore di lettura di ottava. Riverificare sempre.
- **Chiave di basso:** sol2 sulla 1ª riga, la3 sulla 5ª riga. Le note sui tagli addizionali sopra il rigo (do4, re4, mi4) sono le più confuse: do4 è centrata sul taglio, re4 è appoggiata sopra, mi4 sta sul 2º taglio. Sotto il rigo: mi2 sul 1º taglio, do2 sul 2º.
- Misurare in pixel la distanza testa–riga o testa–taglio; mezzo passo ≈ metà spaziatura delle righe. Il detector automatico di teste non separava do4 da re4 e l'ho scartato.

### Alterazioni
- L'**armatura** va letta una volta per basso e confrontata con l'immagine. Nel 44 avevo letto un falso cambio da due a quattro diesis: l'armatura era a due diesis ovunque.
- Molti segni stampati sono **di cortesia** (ridondanti con l'armatura o con la battuta). Vanno trascritti con `!` e non omessi. Il render di `cmp.py` non li mostra: vederli nell'XML o nel PDF di `build.py`.
- Bequadro e diesis si confondono: il bequadro ha le due aste sfalsate (una in alto a sinistra, una in basso a destra); il diesis ha due aste a tutta altezza e due vuoti sovrapposti. Il bemolle ha una sola asta con una pancia.
- Alterazioni **tra parentesi**: vanno marcate con `?`, non con `!` (43 b10, 52 b22, 73 b18, 78 b18).
- Un segno nella stessa battuta ma su un'ottava diversa non vale per l'altra ottava: serve il bequadro di cortesia (es. 61 b9, 66 b8).

### Durate e ritmi
- Il **doppio fascio** (semicrome) non è letto da HOMR e sfugge. Controllare le note con due travi (es. 79 b3, 79 b8).
- Le **minime e semibrevi** vanno distinte dalle semiminime guardando il gambo e la testa vuota.
- La somma delle durate di ogni battuta deve tornare al tempo: lo controlla `check.py`.

### Legature
- Distinguere la **legatura di valore** (stessa nota) dal **portamento** (note diverse). Una curva tra due note di altezza diversa non è una legatura di valore.
- La legatura può attraversare la stanghetta e il cambio di rigo. La nota di arrivo non ripete l'alterazione.
- HOMR a volte inventa portamenti sulle legature di valore: sono falsi positivi (48 b7, 49 b2).

### Basso cifrato
- Le cifre sopra o sotto il rigo (6, ♯3, ♭5, ♮3…) vanno trascritte. I censimenti automatici e gli agenti le hanno spesso saltate (52 b10 era mancante).

### Corone e barre
- Quasi tutti i bassi finiscono con una corona sull'ultima nota. `bt.py build` la aggiunge in automatico, insieme alla barra finale doppia.

## Strumenti esterni

- **HOMR** (`BASSI_HOMR/`): OMR esterno fornito dall'utente per gli 80 bassi. Confrontare altezze e durate battuta per battuta. Limiti: sovrastima le note sui tagli (legge mib4 al posto di re4), **non legge bequadri né doppio fascio**, a volte sbaglia somme di durata.
- **Sottoagenti**: utili per un secondo parere indipendente (censimento cieco dei segni stampati: non devono vedere la nostra trascrizione). Hanno un limite di API: riprendere con `SendMessage` dopo il reset. I verdetti vanno sempre arbitrati sull'immagine.
- **Plausibilità armonica**: le cadenze e i movimenti del basso aiutano a decidere i casi dubbi (es. 44 finale in re maggiore).

## Cosa non si può provare in automatico

- Bequadri e doppio fascio non hanno un riscontro indipendente: HOMR non li legge. L'unica verifica è la lettura a vista battuta per battuta e, nei casi che l'immagine non decide, la lettura dell'utente.
- Nei bassi 43–80 i due casi decisi dall'utente sono 79 b8 (mi♮, do♯, la♮, si♮) e 60 b16 (do♯).

## Convenzioni del repository

- Non committare `BASSI.pdf`, `IMMAGINI_BASSI/` e `BASSI_HOMR/` (scansioni e OMR di terzi).
- Rigenerare sempre XML → PDF dopo ogni modifica e controllare `check.py`.
- I bassi 1–42 usano ancora la pipeline di correzione OCR (`correggi.py`, `correzioni.txt`); per ritrascriverli nota per nota si può passare a `trascrizioni/N.txt` come per 43–80.
