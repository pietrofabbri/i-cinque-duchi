---
titolo: "Sorgenti del gioco nuovo (tutorial, tappe 1-1, 1-2 e dalla 1-4 in avanti)"
tipo: piano
versione: 0.2
data: 2026-12-27
autore: Pietro Fabbri (con Claude)
documenti collegati: AGENTS.md, sorgenti/film/LEGGIMI.md
---

# Sorgenti del gioco nuovo

La pagina costruita è `gioco/index.html`, con i film accanto. Sostituisce il prototipo a pixel, che resta in `prototipo/`.

Per ricostruirla servono three.js 0.149 e quattro caratteri, che non sono nel repository:

    npm pack three@0.149.0 @fontsource/jost @fontsource/grenze-gotisch @fontsource/atkinson-hyperlegible @fontsource/alegreya

Si estrae ogni carattere in `<cartella font>/<nome>/package`, poi da `sorgenti/gioco/`:

    python3 costruisci.py <three.min.js> <cartella font>

La pagina costruita si mette in `gioco/` con `python3 pubblica.py <pagina> "I cinque duchi: tappe …"`.

## Aggiungere una tappa

Dalla 1-4 in poi ogni tappa è un file a parte, `gioco/tappe/1-NN.js`, che il gioco carica solo quando serve. Così la pagina principale non cresce.

1. **I testi:** `dati/tappe-nuove/tappa-1-NN.js`. Prove, parole spiegate, carte e dialoghi. Fonti e dubbi in `docs/tappe-nuove/tappa-1-NN.md`.
2. **Il luogo:** `src/tappe/luogo-1-NN.js`. Edifici, oggetti, personaggi e la visita da vicino. Il modello è `luogo-1-04.js`.
3. **Il nome del luogo:** una voce in `LUOGHI`, in `src/citta.js`, e una in `vie`, in `src/gioco.js`.
4. **Il file:** `python3 tappa.py NN <figure_dati.js> <personaggio>`.

5. **I controlli**, in `prove/`, con la pagina costruita in `/tmp/gioco/sito/` e accanto la cartella `tappe`: `foto.js <luogo>` fa sei fotografie, `prove.js <luogo> INF,IT,…` gioca le prove scegliendo le risposte giuste, `fine.js <luogo>` legge i dialoghi di entrata e di uscita. Per i telefoni: `tel.js <luogo> INF,IT,… 390 844` gioca le prove con quello schermo e scrive che cosa esce dai bordi; `telfoto.js <luogo> INF 390 844 foto.png` fa la fotografia. Provare sempre 390×844, 844×390 e 360×640.

Nelle prove di scrittura (`t: 'scrivi'`) la tappa dice che cosa controllare, con `chiede: [[espressione, che cosa dire se manca], …]`. Il gioco guarda se la frase è completa, non lo stile.

## Registro delle modifiche

- **0.2** (27/12/2026): le tappe nuove stanno in file separati; aggiunte la tappa 1-4, il chiostro di San Romano, la 1-5, il vicolo del Chiozzino, la 1-6, il MEIS, e la 1-7, il Palazzo Municipale.
- **0.3** (dal 29/12/2026): la 1-8, il Castello Estense, e le successive. L’elenco aggiornato è in `gioco/tappe/`; per ognuna c’è una scheda in `docs/tappe-nuove/`.

- **0.1** (26/12/2026): sorgenti portati da «5d grafica e giochi»; aggiunto il film della tappa 1-1.

## Dal secondo anno

- **File:** `dati/tappe-nuove/tappa-2-NN.js`, `src/tappe/luogo-2-NN.js`, uscita `gioco/tappe/2-NN.js`. Comando: `python3 tappa.py 2NN figure_dati.js ospite`.
- **Ercole e Isabella** stanno in un file solo per tutto l'anno, `gioco/tappe/anno-2.js`, fatto con `python3 anno.py 2 figure_dati.js ercole1 isabella`.
- **`fuori: 1`** nel luogo toglie le case di Ferrara. **`mare: 1`** toglie anche il pavimento rotondo. **`gracchi: 1`** cambia i piccioni in gracchi.
- Nelle prove, `righe: 'prima\n      seconda'` mostra ordini su più righe con i rientri.
- `proprio: 1`: il nome breve del luogo tiene la maiuscola («Gira per il Campidoglio»).
- **Superfici grandi:** il mondo si piega un po' con la distanza. Mare e terreni vanno fatti con `PlaneGeometry` a molti quadretti, non con una `box` sola, altrimenti sembrano sollevati.
- **Il pavimento della piazza** (le piastrelle) si toglie con `mare: 1` nella descrizione del luogo. Senza, si vede sotto i prati e le strade. Le pietre e i segni sul terreno non devono passare 0,07 di altezza, o coprono i cerchi delle prove.
