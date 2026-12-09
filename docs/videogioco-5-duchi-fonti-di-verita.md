---
titolo: Le fonti di verità delle lingue e dell'informatica
versione: 0.3
data: 2026-12-09
tipo: catalogo
---

# Le fonti di verità delle lingue e dell'informatica

*Decisione di Pietro del 08–09/12/2026: come il ferrarese ha il suo traduttore, ogni lingua ha una **fonte di verità**, un riferimento fisso su cui si controllano le voci e i testi del gioco; e la verifica fatta sul ferrarese (scaricare la fonte primaria e cercarvi dentro) si fa per tutte le lingue.*

**L'informatica non ha un oggetto** (decisione di Pietro del 09/12/2026, che corregge una proposta dello stesso giorno). L'interazione dell'informatica è **il personaggio del livello, e i personaggi facoltativi**: sono loro che danno accesso all'informatica, e senza il personaggio non si va avanti. **Tutto è facoltativo tranne l'informatica.** La bozza di un oggetto per l'informatica (`dati/informatica/oggetti_bozza.json`, «gli strumenti per contare, misurare, registrare e comunicare», 30 voci dell'anno 1, 24 verificate) non è adottata; resta come materiale per i personaggi facoltativi.

## 1. Perché una fonte scaricata

La rete del progetto raggiunge pochi siti (al 09/12/2026: Wikimedia, archive.org, books.google.com, thelatinlibrary.com e i registri dei pacchetti). Una fonte scaricata nel repository, in pubblico dominio o con licenza libera, si consulta sempre, da chiunque, anche da un'AI senza rete; e una voce verificata cita la fonte con il passo o la voce del vocabolario. È il metodo usato l'08/12/2026 per il ferrarese: tre vocabolari scaricati in `fonti/dialetto/`, 101 campi su 150 con un detto vero.

## 2. Per lingua

| Lingua (oggetto) | Fonte di verità | Dove sta | Stato al 09/12/2026 |
|---|---|---|---|
| Ferrarese (detti) | il traduttore `pietrofabbri/traduttore-ferrarese` (glossario e proverbi con fonte) e i vocabolari di Ferri, Azzi, Nannini | repository del traduttore; `fonti/dialetto/` | in uso |
| Italiano (cibi) | i ricettari storici (Messisbugo 1549 e 1556, Artusi 1891, Michele Savonarola, Lando 1553), l'elenco PAT dell'Emilia-Romagna, i registri DOP/IGP | `fonti/italiano/` | scaricati il 09/12/2026 (vedi `fonti/italiano/README.md`); il *Libreto* di Savonarola non è in pubblico dominio su archive.org; PAT e DOP/IGP da scaricare |
| Latino (superstizioni) | i testi latini degli autori citati (The Latin Library, archive.org) e gli autori ferraresi in latino (Calcagnini, Giraldi, Prisciani, Savonarola) | `fonti/latino/` | scaricati il 09/12/2026 (vedi `fonti/latino/README.md`; mancano Savonarola, Prisciani, Gregorio Magno) |
| Greco (bevande) | i trattati ferraresi sulle bevande e i farmaci (Savonarola, Brasavola, la Farmacopea ferrarese) e i testi greci degli autori citati | `fonti/greco/` | trattati scaricati il 09/12/2026 (vedi `fonti/greco/README.md`); testi greci degli autori da scaricare |
| Inglese (musiche) | Lockwood, *Music in Renaissance Ferrara* (Fulcrum: **ad accesso ristretto**, controllato il 09/12/2026, non usabile); in suo luogo Cittadella 1868, Frizzi, il catalogo musicale dell'Ariostea 1917, il trattato di Guglielmo Ebreo 1873, Vicentino 1555 e le schede IMSLP | `fonti/inglese/` | scaricati il 09/12/2026 (vedi `fonti/inglese/README.md` e `fonti/inglese/imslp_schede.md`); mancano Lockwood, Artusi 1600, Bottrigari, le cronache di Zambotti e Caleffini |
| LIS (artigianato) | i dizionari LIS online (non raggiungibili da qui) e le fonti sui mestieri (musei, Treccani) | `fonti/lis/` | da cercare |

## 3. Siti che servirebbero e non si raggiungono

`www.treccani.it`, `www.perseus.tufts.edu`, `it.wikisource.org`, `www.gutenberg.org`, `www.liberliber.it`, `www.spreadthesign.com`, `www.lacusurtius.org`. Dal 09/12/2026 si raggiungono `imslp.org` (partiture e schede delle opere, anche con l'API `https://imslp.org/api.php`) e `www.fulcrum.org`, ma il libro di Lockwood vi è ad accesso ristretto (non si aggira); `it.wikipedia.org` e `www.wikipedia.com` risultano rifiutati dal filtro, mentre archive.org, le schede della Regione Emilia-Romagna (`bbcc.regione.emilia-romagna.it`) e Google Arts & Culture si aprono. Si aprono aggiungendoli al filtro di rete dell'account (Impostazioni dell'organizzazione → Funzionalità → Consenti uscita di rete).

## 4. Registro delle modifiche

| Data | Versione | Che cosa è cambiato |
|---|---|---|
| 09/12/2026 | 0.3 | Inglese: scaricate le fonti sulla musica a Ferrara in fonti/inglese/ (Cittadella, Frizzi, catalogo musicale dell'Ariostea, Guglielmo Ebreo, Vicentino, Guarini) con le schede IMSLP; Lockwood su Fulcrum controllato: ad accesso ristretto, non usabile; IMSLP e Fulcrum ora raggiungibili. |
| 09/12/2026 | 0.2 | L'informatica non ha un oggetto: la sua interazione è il personaggio del livello e i facoltativi (decisione di Pietro del 09/12/2026); tabelle delle fonti scaricate. |
