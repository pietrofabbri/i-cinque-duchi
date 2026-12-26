---
titolo: "I cinque duchi 5d: sorgenti della versione nuova, da integrare"
tipo: piano
versione: 0.3
data: 2026-12-26
autore: Pietro Fabbri (con Claude)
documenti collegati: AGENTS.md, FONTI-E-LICENZE.md
---

# Sorgenti della versione nuova (grafica, gioco, film)

> **Materiale di passaggio, da non unire a `main` così com'è.** Serve a chi integra la versione nuova nel progetto. Il gioco pubblicato non cambia: GitHub Pages parte solo da `main`.

## Che cosa c'è

| cartella | contenuto | stato |
|---|---|---|
| `cinque-duchi-livello-1/sorgenti/` | il gioco nuovo: tutorial, tappe 1-1 e 1-2, personaggi 3D | corrente, con le correzioni del 26/12 |
| `video-correzioni/` | **i film da usare**: `apertura.mp4` (105,8 s) e `loggia.mp4` (68,8 s, dalla tappa 1 alla 2), con sottotitoli e script cambiati | correnti |
| `video-correzioni/`, «dalla tappa 2 alla 3» | film del capitolo 3 (76,2 s) e `tappa-3.vtt` | **bozza, NON ANCORA APPROVATA** |
| `video-apertura/versione-2/intermedi/` | cartelle di lavoro `film` e `film2`: sala, personaggi, piazza | per ricostruire |
| `video-tappa-1-2/intermedi/` | cartella di lavoro `film3`: bottega, cantiere, testi e cartelli in uso per tutti e due i film | per ricostruire |
| `video-tappa-2-3/sorgenti/` | sorgenti del capitolo 3; le versioni nuove di `scena4.js`, `suono4.py`, `monta4.py` sono in `video-correzioni/sorgenti/` | per ricostruire |
| `video-apertura/versione-2/personaggi-per-il-gioco/` | personaggi alleggeriti per il gioco | corrente |
| film e `.vtt` in `video-ritocchi/` e `video-tappa-2-3/` | versioni di prima delle correzioni: Maurelio senza Voghenza, la Macchia che vola | **superati, non usare** |
| `video-apertura/sorgenti/`, `video-tappa-1-2/sorgenti/`, `video-testi-nuovi/`, `video-ritocchi/sorgenti/` | script delle stesure precedenti | storico |

## Voci

Nei tre film **non c'è nessuna voce**, né registrata né sintetica. Le battute sono solo scritte, a schermo e nei `.vtt`. L'audio è musica ed effetti generati dagli script. Controllo del 26/12/2026: la colonna sonora rigenerata dagli script coincide con quella dei tre film corretti (correlazione 0,99; mai sotto 0,95 in nessun secondo).
Nei sorgenti del gioco l'elenco `VOCI` di `loggia.js` è vuoto e aspetta una registrazione vera in ferrarese. `tutorial.js` richiama però `maurelio.mp4`, un film doppiato che non è stato fatto qui e che non è nel ramo.

## Che cosa manca

- **Filmati LIS originali**. La licenza, CC BY-NC-SA 4.0, ne permetterebbe la copia con attribuzione, ma mostrano persone vere e il gioco non li usa. Qui ci sono solo i disegni ricavati. Dove `FONTI.md` parla di `filmati/`, si riferisce a una cartella assente. Anche in `film3/gioco_r.html` i filmati sono stati sostituiti con i disegni: nei film non si vedono.
- **`maurelio.mp4`** e la sua copertina, richiamati dal gioco.
- **`film2/figure.pkl`** (34 MB compresso): si rifà in pochi secondi con `figure.py` (numpy, scipy, scikit-image). Il risultato è identico all'originale.
- **File .blend e sfondi della sala**: non sono mai esistiti. La scena nasce ogni volta da `sala.py` e `bottega24.py`, con Blender come modulo Python (`bpy`).
- **Fotogrammi e audio .wav**: si rigenerano.
- **I film uniti** («film fin qui») e il primo filmato dell'apertura versione 2: doppioni o superati.
- **three.js e i caratteri** per ricostruire il gioco (Jost, Grenze Gotisch, Atkinson Hyperlegible, Alegreya).

## Per ricostruire

**Gioco**: da `cinque-duchi-livello-1/sorgenti/`, `python3 costruisci.py <three.min.js> <cartella font>`.

**Apertura e loggia**:
1. Copiare `film` e `film2` (da `video-apertura/versione-2/intermedi/`) e `film3` (da `video-tappa-1-2/intermedi/`) in `/home/user/`: gli script usano quei percorsi.
2. In `film2`: `python3 figure.py` crea `figure.pkl`. **I volti si cambiano in `figure.py`**; poi si rifà `figure_dati.js` con `esporta.py`.
3. Scene in Blender: `film2/sala_tutto.sh` e `film2/inter.sh` per la sala, `film3/bottega24.py` per la bottega.
4. Scene disegnate: `film2/monta2.py` e `film3/monta3m.py` creano le pagine, `gira.js` e `gira3m.js` i fotogrammi. Gli script cercano Playwright e Chrome in percorsi fissi, da adattare.
5. Audio: `film/suono.py` (il percorso di `musica.js` va adattato) e `film3/suono_r.py`.
6. Montaggio: `film3/rimonta_r.py A` per l'apertura, `B` per la loggia.

La Macchia che striscia è già in questi file. `video-correzioni/sorgenti/nuovo_mostro.py` è lo script che l'ha messa: per il capitolo 3 va applicato anche a `video-tappa-2-3/sorgenti/base.js`, che è ancora quello vecchio.

**Provato il 26/12/2026** con i soli file del ramo: `figure.py`, il montaggio delle due pagine e tre fotogrammi di scene disegnate. **Non provati**: le scene in Blender e il rifacimento completo di un film.

## Licenze e attribuzioni

- **Segni LIS disegnati** (`cinque-duchi-livello-1/sorgenti/src/segni/*.mp4`): opera derivata dai filmati della «Grammatica della lingua dei segni italiana (LIS)», a cura di C. Branchini e L. Mantovan, Edizioni Ca' Foscari 2022. **CC BY-NC-SA 4.0**: citare la fonte, niente uso commerciale, stessa licenza per le modifiche. Dettagli in `FONTI.md` accanto ai file. Manca la revisione di una persona sorda segnante.
- **Edifici** (`dati.js`): Comune di Ferrara, open data, CC BY 4.0.
- **Musica**: balli di Domenico da Piacenza (pubblico dominio), letti dalla trascrizione ABC di Monica Cellio (`rendance_abc`). La licenza della trascrizione non è annotata nei sorgenti: da verificare.
- **Loggia**: ricavata dal disegno di J. Ruskin, 1849 (pubblico dominio).
- Il resto segue `FONTI-E-LICENZE.md`. Queste voci vanno portate lì al momento dell'integrazione.

## Da decidere quando si integra

`AGENTS.md` §5 dice «Niente volti inventati per le persone reali: si usa un emblema». La versione nuova ha personaggi 3D con un volto (Borso, Maurelio, Salinguerra) ed Ercole Sarti disegnato, di cui non si conosce un ritratto. O cambia la regola, o cambiano le figure.

## Registro delle modifiche

- **0.3** (26/12/2026): aggiunti i film corretti, le correzioni ai testi del gioco e i file intermedi; segnate le versioni superate.
- **0.2** (26/12/2026): aggiunti i sorgenti del passaggio 1-2, della prima apertura e gli script dei testi nuovi.
- **0.1** (26/12/2026): prima consegna.
