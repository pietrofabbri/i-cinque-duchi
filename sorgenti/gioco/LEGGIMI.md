---
titolo: "Sorgenti del gioco nuovo (tutorial, tappe 1-1 e 1-2)"
tipo: piano
versione: 0.1
data: 2026-12-26
autore: Pietro Fabbri (con Claude)
documenti collegati: AGENTS.md, sorgenti/film/LEGGIMI.md
---

# Sorgenti del gioco nuovo

La pagina costruita è `gioco/index.html`, con i film accanto. Sostituisce il prototipo a pixel, che resta in `prototipo/`.

Per ricostruirla servono three.js 0.149 e quattro caratteri, che non sono nel repository:

    npm pack three@0.149.0 @fontsource/jost @fontsource/grenze-gotisch @fontsource/atkinson-hyperlegible @fontsource/alegreya

Si estrae ogni carattere in `<cartella font>/<nome>/package`, poi da `sorgenti/gioco/`:

    python3 costruisci.py <three.min.js> <cartella font>

## Registro delle modifiche

- **0.1** (26/12/2026): sorgenti portati da «5d grafica e giochi»; aggiunto il film della tappa 1-1.
