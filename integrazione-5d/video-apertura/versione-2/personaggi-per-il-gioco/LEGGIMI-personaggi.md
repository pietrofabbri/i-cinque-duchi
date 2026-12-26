# Personaggi nuovi per il gioco (borso, paggio, maurelio)

File: `figure_dati_gioco.js` (mesh, 4 MB), `figure_nuove.js` (funzioni), `ritocchi_shader.py` (sostituzioni in VERT, FRAG e POST_F).

Ordine nello script: stile.js con i ritocchi, poi `figure_dati_gioco.js`, poi `figure_nuove.js`, poi il resto di mondo.js senza le tre funzioni vecchie.

- `borso()`, `paggio()`, `maurelio()` prendono il posto di quelle vecchie. `borso().userData` ha ancora corpo, bs, bd, p1, p2, con le stesse rotazioni.
- `vivi(gruppo, tempo, passo, q)` va chiamata a ogni fotogramma per ciglia, sguardo, veste e gambe del paggio. `q` è 0 da fermo e 1 in cammino.
- Aspettare `FIG_MOT.pronto` prima del primo disegno, altrimenti il broccato manca.
- Triangoli: Borso 51 mila, paggio 39 mila, Maurelio 43 mila. La velocità su un computer normale non è stata misurata: provare prima di pubblicare.
- Gli ultimi ritocchi («segni più puliti») cambiano anche la piazza: tratteggio più leggero e colori più pieni. Si possono omettere. Sullo stile.js attuale uno di questi non trova più la riga (c’è uSogno) e viene saltato con un avviso: i personaggi funzionano comunque.
- La luce delle figure è calcolata in FRAG con `#ifdef FIG`. In POST_F le figure si riconoscono da `B.z > .97`.
