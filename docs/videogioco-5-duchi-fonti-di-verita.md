---
titolo: Le fonti di verità delle lingue e dell'informatica
versione: 0.1
data: 2026-12-09
tipo: catalogo
---

# Le fonti di verità delle lingue e dell'informatica

*Decisione di Pietro del 08–09/12/2026: come il ferrarese ha il suo traduttore, ogni lingua ha una **fonte di verità**, un riferimento fisso su cui si controllano le voci e i testi del gioco; la verifica fatta sul ferrarese (scaricare la fonte primaria e cercarvi dentro) si fa per tutte le lingue; e l'**informatica** ha anche lei un oggetto legato al luogo per ogni tappa, come le lingue.*

## 1. Perché una fonte scaricata

La rete del progetto raggiunge pochi siti (al 09/12/2026: Wikimedia, archive.org, books.google.com, thelatinlibrary.com e i registri dei pacchetti). Una fonte scaricata nel repository, in pubblico dominio o con licenza libera, si consulta sempre, da chiunque, anche da un'AI senza rete; e una voce verificata cita la fonte con il passo o la voce del vocabolario. È il metodo usato l'08/12/2026 per il ferrarese: tre vocabolari scaricati in `fonti/dialetto/`, 101 campi su 150 con un detto vero.

## 2. Per lingua

| Lingua (oggetto) | Fonte di verità | Dove sta | Stato al 09/12/2026 |
|---|---|---|---|
| Ferrarese (detti) | il traduttore `pietrofabbri/traduttore-ferrarese` (glossario e proverbi con fonte) e i vocabolari di Ferri, Azzi, Nannini | repository del traduttore; `fonti/dialetto/` | in uso |
| Italiano (cibi) | i ricettari storici (Messisbugo 1549 e 1556, Artusi 1891, Michele Savonarola, Lando 1553), l'elenco PAT dell'Emilia-Romagna, i registri DOP/IGP | `fonti/italiano/` | scaricati il 09/12/2026 (vedi `fonti/italiano/README.md`); il *Libreto* di Savonarola non è in pubblico dominio su archive.org; PAT e DOP/IGP da scaricare |
| Latino (superstizioni) | i testi latini degli autori citati (The Latin Library, archive.org) e gli autori ferraresi in latino (Calcagnini, Giraldi, Prisciani, Savonarola) | `fonti/latino/` | scaricati il 09/12/2026 (vedi `fonti/latino/README.md`; mancano Savonarola, Prisciani, Gregorio Magno) |
| Greco (bevande) | i trattati ferraresi sulle bevande e i farmaci (Savonarola, Brasavola, la Farmacopea ferrarese) e i testi greci degli autori citati | `fonti/greco/` | trattati scaricati il 09/12/2026 (vedi `fonti/greco/README.md`); testi greci degli autori da scaricare |
| Inglese (musiche) | Lockwood, *Music in Renaissance Ferrara* (Fulcrum, ad accesso aperto ma non raggiungibile da qui), fonti primarie musicali in pubblico dominio | `fonti/inglese/` | da cercare |
| LIS (artigianato) | i dizionari LIS online (non raggiungibili da qui) e le fonti sui mestieri (musei, Treccani) | `fonti/lis/` | da cercare |
| Informatica (oggetto da definire) | da definire con l'oggetto | — | proposta in `dati/informatica/oggetti_bozza.json` |

## 3. Siti che servirebbero e non si raggiungono

`www.treccani.it`, `www.perseus.tufts.edu`, `www.fulcrum.org`, `it.wikisource.org`, `www.gutenberg.org`, `www.liberliber.it`, `imslp.org`, `www.spreadthesign.com`, `www.lacusurtius.org`. Si aprono aggiungendoli al filtro di rete dell'account (Impostazioni dell'organizzazione → Funzionalità → Consenti uscita di rete).
