---
titolo: "I film fra una tappa e l'altra: sequenza e modo di montare una scena"
tipo: piano
versione: 0.1
data: 2026-12-26
autore: Pietro Fabbri (con Claude)
documenti collegati: AGENTS.md, FONTI-E-LICENZE.md, docs/videogioco-5-duchi-tappa-1-01.md
---

# I film fra una tappa e l'altra

## La sequenza

| Quando | File in `gioco/` | Durata | Che cosa racconta | Stato |
|---|---|---|---|---|
| prima del tutorial | `apertura.mp4` | 1:46 | la morte di Borso, il Libro, la Macchia | visto da Vittoria |
| fra tutorial e livello 1 | `maurelio.mp4` | 1:00 | san Maurelio sbiadito; la Macchia si mangia «maggio» e resta il 7 | da approvare |
| fra livello 1 e livello 2 | `loggia.mp4` | 1:09 | Maurelio torna, la fuga nella nebbia, i merciai | visto da Vittoria |
| fra livello 2 e livello 3 | non ancora nel gioco | 1:09 | Salinguerra | da approvare, sul branch `integrazione/sorgenti-5d` |

Ogni film finisce con la domanda da cui comincia la prova seguente. Quello di Maurelio lascia un 7 senza parole: la prima domanda della tappa 1-1 è «Che cosa indica questo numero?».

Un film parte da solo una volta e si può sempre saltare. `maurelio.mp4` è chiamato da `filmTappa` in `sorgenti/gioco/src/tutorial.js`; `loggia.mp4` da `racconta` in `citta.js`.

## Come si monta una scena

Le scene sono disegnate dal gioco stesso: stessa piazza, stesse figure, stessa Macchia. Ogni fotogramma dipende solo dal tempo, quindi si disegnano in qualsiasi ordine. Esempio completo: `tappa-1-01/`. Servono Playwright, ffmpeg e, per le voci, `qwen-tts`. Le cartelle di lavoro sono in cima agli script.

1. **Battute** in `voci.py`: un testo e una descrizione della voce per ogni personaggio. Si riascoltano con `ascolta.py`, un riconoscitore vocale che trova le parole poco chiare. `f0.py` misura l'altezza della voce.
2. **Tempi** in `tempi.py`: per ogni battuta il pezzo di audio, l'inquadratura, il momento, il segno (`vero`, `racconta`, `fantasia`), il testo a schermo.
3. **Inquadrature** in `scena1.js`: `[durata, tappa, disegno(t)]`. `base.js` dà i mattoni: `cammina` (Borso), `salta` (paggio), `mostro` e `scia` (Macchia), `ripresa` (cinepresa), `colore` (dove torna il colore), `cartiglio` (le scritte), `carta` (il teatrino).
4. `unisci.py` mette la scena dentro la pagina del gioco e crea `film1.html`.
5. `node gira.js prova 2,10,30` disegna qualche istante da guardare. `node gira.js cart cart` fa i sottotitoli. `node gira.js f 24 0 4` fa un quarto dei fotogrammi; gli altri con 1, 2 e 3.
6. `suono1.py` fa musica, effetti e voci. `monta1.py` fa mp4 e sottotitoli.

## Da decidere

- **Voci**: sono sintetiche (Qwen3-TTS, licenza Apache 2.0). `AGENTS.md` dice che il gioco non usa l'IA per prodursi: o la regola fa un'eccezione per le voci, o si registrano persone. Apertura e loggia non hanno voci.
- **Volti**: `AGENTS.md` §5 vieta volti inventati per persone reali. Borso, Maurelio ed Ercole Sarti nel gioco nuovo ne hanno uno.
- **Licenza della trascrizione musicale** di Monica Cellio (`rendance_abc`): da verificare.

## Registro delle modifiche

- **0.1** (26/12/2026): prima stesura, con il film della tappa 1-1.
