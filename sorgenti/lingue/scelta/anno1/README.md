# Scelta delle immagini dell'anno 1

Questa cartella contiene la pagina con cui Pietro sceglie un'immagine per ognuna delle 180 voci dell'anno 1 (30 tappe, sei lingue: IT, FE, LA, EN, SI, EL), e le miniature dei candidati. **Pubblicata il 15/12/2026**: https://claude.ai/artifact/4cnPtQf6qFe3uYSqy8NaBh (collezione db `scelte_anno1`). Le miniature (`miniature-N.json`) non sono nel repository (`.gitignore`): si rigenerano con gli script qui sotto. La ricerca su Commons e le miniature sono state fatte dal Mac di Pietro, perché dal cloud Commons risponde 429.

Chi riprende il lavoro senza altro contesto: i candidati vengono da `dati/lingue/immagini_anno1.json`, prodotto da `sorgenti/lingue/cerca_immagini_anno.py`; le regole sulle immagini sono in `docs/videogioco-5-duchi-lingue-immagini.md` (§6.3 descrive questo flusso).

## File

| File | Che cos'è |
|---|---|
| `index.html` | la pagina (generata, non si modifica a mano) |
| `miniature-1.json`, `miniature-2.json`, … | miniature a 250 px, `{"File:Nome.jpg": "data:image/jpeg;base64,..."}`, **ciascun file sotto i 15 MB** |
| `miniature-indice.json` | quale file contiene le miniature di quale tappa (la pagina lo ha già incorporato; serve a chi rigenera) |

La pagina non può caricare immagini da Commons (la politica di sicurezza delle pagine pubblicate lo vieta), perciò le miniature viaggiano come file accanto ad essa e la pagina le legge con un percorso relativo, `miniature-N.json`, caricando solo il file della tappa che si sta guardando.

## Come si rigenera

```
python3 sorgenti/lingue/cerca_immagini_anno.py --anno 1        # candidati -> dati/lingue/immagini_anno1.json (riprende da dove era)
python3 sorgenti/lingue/scelta/miniature_anno.py --anno 1      # miniature -> questa cartella (cache fuori dal repo)
python3 sorgenti/lingue/scelta/genera_pagina_anno.py --anno 1  # pagina -> index.html
```

Commons risponde 429 se si va in fretta: gli script fanno pause e backoff, salvano a ogni voce (la ricerca) o a ogni blocco (le miniature) e si rilanciano finché finiscono. L'ordine conta: se i candidati cambiano, vanno rifatte anche le miniature e la pagina.

## Come si pubblica

Con lo strumento Artifact (non è stato ancora fatto):

- pagina: `sorgenti/lingue/scelta/anno1/index.html`
- file di supporto, pubblicati con lo stesso nome relativo che la pagina usa (nessuna sottocartella):
  - `miniature-1.json` ← `sorgenti/lingue/scelta/anno1/miniature-1.json`
  - `miniature-2.json` ← `sorgenti/lingue/scelta/anno1/miniature-2.json`
  - e così per tutti i `miniature-N.json` presenti nella cartella (l'elenco esatto è in `miniature-indice.json`)
- capacità da dichiarare alla pubblicazione: **`db`** (database condiviso della pagina). La pagina lo apre con `window.claude.use("db")`, come faceva la pagina precedente (`sorgenti/lingue/scelta/pagina.tpl.html`); senza `db` dichiarata l'archivio non è raggiungibile e le scelte restano solo nella vista.
- `index.html` non è un documento completo (come il template precedente: titolo, stile e script); lo strumento di pubblicazione lo incornicia.

Prima di pubblicare, `miniature-indice.json` e la cartella devono combaciare: se si rigenera la pagina dopo aver cambiato le miniature, si ripubblica tutto.

## Dove finiscono le scelte

Nella collezione `scelte_anno1` dell'archivio della pagina (la precedente usava `scelte`: **le due collezioni sono separate**, le scelte provvisorie vecchie non si mescolano). Un documento per voce, chiave `<LINGUA>-1-<NN>` (per esempio `IT-1-01`, `EL-1-17`; `NN` è il numero della tappa), con i campi:

- `file`: il titolo Commons scelto (`File:...`), o `null`
- `nessuna`: `true` se nessun candidato va bene (la voce verrà disegnata)
- `lingua`, `tappa` (`1-NN`), `voce`
- `autore`, `licenza`, `url` del file scelto (copiati dal candidato, per non dover rileggere il JSON dei candidati)
- `conferma_precedente`: `true` se la scelta coincide con quella provvisoria di Pietro (`dati/lingue/scelte_immagini_pietro.json`)
- `aggiornato`: data e ora ISO

Una voce senza documento è «da scegliere» (o «da confermare» se ha una scelta precedente valida). Le scelte si leggono con lo strumento di lettura dell'archivio della pagina e poi si registrano in `dati/lingue/attestazione_oggetti.json` con etichetta, categoria e motivo, come per le scelte precedenti (`giudizi_oggetti.py`).

## Che cosa mostra la pagina

- una tappa per volta (30 pulsanti in alto, con il conto delle voci scelte), sei voci per tappa;
- per ogni voce fino a 8 candidati con licenza libera **e autore noto** (i file senza autore sono scartati dalla ricerca: regola del progetto);
- «scelta precedente» solo per le voci rimaste identiche a quando Pietro scelse; per le altre le scelte vecchie non valgono e non compaiono;
- un tocco sceglie, un secondo tocco toglie; la lente ingrandisce e mostra autore, licenza e dimensioni; «Nessuna va bene» segna la voce da disegnare.
