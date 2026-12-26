---
titolo: "I cinque duchi 5d: sorgenti della versione nuova, da integrare"
tipo: piano
versione: 0.2
data: 2026-12-26
autore: Pietro Fabbri (con Claude)
documenti collegati: AGENTS.md, FONTI-E-LICENZE.md
---

# Sorgenti della versione nuova (grafica, gioco, film)

> **Materiale di passaggio, da non unire a `main` così com'è.** Serve a chi integra la versione nuova nel progetto. Il gioco pubblicato non cambia: GitHub Pages parte solo da `main`.

## Che cosa c'è

| cartella | contenuto | stato |
|---|---|---|
| `cinque-duchi-livello-1/sorgenti/` | il gioco nuovo: tutorial, tappe 1-1 e 1-2, personaggi 3D | versione corrente |
| `video-ritocchi/` | `apertura.mp4` (105,8 s) e `loggia.mp4` (68,8 s, dalla tappa 1 alla 2), sottotitoli, sorgenti dei ritocchi | versione corrente |
| `video-apertura/versione-2/` | sorgenti dell'apertura e personaggi per il gioco | il filmato finito è `video-ritocchi/apertura.mp4` |
| `video-apertura/sorgenti/` | sorgenti della prima versione dell'apertura: la seconda ne usa cartelli, testi e audio | superata, serve per ricostruire |
| `video-tappa-1-2/sorgenti/` | sorgenti di «loggia», il passaggio dalla tappa 1 alla 2 | base dei ritocchi |
| `video-testi-nuovi/` | i due script che cambiano i testi, usati prima dei ritocchi | base dei ritocchi |
| `video-tappa-2-3/` | film del capitolo 3 (69 s), sottotitoli, sorgenti | **bozza, NON ANCORA APPROVATA** |

## Voci

Nei tre film **non c'è nessuna voce**, né registrata né sintetica. Le battute sono solo scritte, a schermo e nei `.vtt`. L'audio è musica ed effetti generati dagli script `suono.py`, `suono_r.py` e `suono4.py`. Controllo del 26/12/2026: la colonna sonora rigenerata dagli script coincide con quella dei tre film (correlazione 0,99; mai sotto 0,95 in nessun secondo).
Anche il gioco non ha voci: in `loggia.js` l'elenco `VOCI` è vuoto e aspetta una registrazione vera in ferrarese.

## Che cosa è rimasto fuori

- **Filmati LIS originali** (`sorgenti/segni/` e `sorgenti/src/segni/filmati/`). La licenza, CC BY-NC-SA 4.0, ne permetterebbe la copia con attribuzione, ma mostrano persone vere e il gioco non li usa. Qui ci sono solo i disegni ricavati, che il gioco usa. Dove `FONTI.md` parla di `filmati/`, si riferisce a questa cartella assente.
- **I due film uniti** («film fin qui», 42 e 58 MB): sono i film di questo ramo messi in fila.
- **Il filmato dell'apertura versione 2** (26 MB): superato da `video-ritocchi/apertura.mp4`.

## Per ricostruire

- **Gioco**: da `cinque-duchi-livello-1/sorgenti/`, `python3 costruisci.py <three.min.js> <cartella font>`. three.js e i caratteri (Jost, Grenze Gotisch, Atkinson Hyperlegible, Alegreya) non sono nel ramo.
- **Film**: gli script si possono leggere e riusare, ma da soli non bastano. Hanno percorsi fissi della macchina su cui sono nati (`/home/user/film…`) e usano file intermedi che non sono qui (fotogrammi, `figure.pkl`, `testi.json`). L'ordine dei passaggi è: `video-apertura/sorgenti`, `video-apertura/versione-2/sorgenti` e `video-tappa-1-2/sorgenti`, `video-testi-nuovi`, `video-ritocchi/sorgenti`.
- `figure_dati.js` e `figure_dati_gioco.js` sono lo stesso file, tenuto in tutte e due le cartelle per non cambiare i percorsi.

## Licenze e attribuzioni

- **Segni LIS disegnati** (`cinque-duchi-livello-1/sorgenti/src/segni/*.mp4`): opera derivata dai filmati della «Grammatica della lingua dei segni italiana (LIS)», a cura di C. Branchini e L. Mantovan, Edizioni Ca' Foscari 2022. **CC BY-NC-SA 4.0**: citare la fonte, niente uso commerciale, stessa licenza per le modifiche. Dettagli in `FONTI.md` accanto ai file. Manca la revisione di una persona sorda segnante.
- **Edifici** (`dati.js`): Comune di Ferrara, open data, CC BY 4.0.
- **Musica**: balli di Domenico da Piacenza (pubblico dominio), letti dalla trascrizione ABC di Monica Cellio (`rendance_abc`). La licenza della trascrizione non è annotata nei sorgenti: da verificare.
- **Loggia**: ricavata dal disegno di J. Ruskin, 1849 (pubblico dominio).
- Il resto segue `FONTI-E-LICENZE.md`. Queste voci vanno portate lì al momento dell'integrazione.

## Da decidere quando si integra

`AGENTS.md` §5 dice «Niente volti inventati per le persone reali: si usa un emblema». La versione nuova ha personaggi 3D con un volto (Borso, Maurelio, Salinguerra) ed Ercole Sarti disegnato, di cui non si conosce un ritratto. O cambia la regola, o cambiano le figure.

## Registro delle modifiche

- **0.2** (26/12/2026): aggiunti i sorgenti del passaggio 1-2, della prima apertura e gli script dei testi nuovi.
- **0.1** (26/12/2026): prima consegna.
