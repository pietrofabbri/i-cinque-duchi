---
titolo: "I film di apertura e della loggia: come si rifanno"
tipo: piano
versione: 0.1
data: 2026-12-27
autore: Pietro Fabbri (con Claude)
documenti collegati: AGENTS.md, sorgenti/film/LEGGIMI.md, sorgenti/figure/LEGGIMI.md
---

# Apertura e loggia

Le scene in piazza le disegna il gioco. La sala del 1471, la notte e la bottega dei merciai sono in Blender (modulo Python `bpy`).

Gli script usano percorsi fissi: `film`, `film2` e `film3` vanno copiate in `/home/user/`. `materiali.py` serve anche in `film3`.

1. **Figure**: in `sorgenti/figure/`, `python3 figure.py` crea `figure.pkl` e `volti.png`: vanno in `film2/`. `materiali.py` ha il materiale `volto`, che prende il colore dal dipinto, e `occhiov` per gli occhi.
2. **Pagine**: `film2/monta2.py` e `film3/monta3m.py`, poi `applica()` di `sorgenti/figure/applica.py` sulle due pagine. Le basi `film/gioco.html` e `film3/gioco_r.html` non sono qui: sono sul ramo `integrazione/sorgenti-5d`.
3. **Fotogrammi**: `tutto.sh`. Salta quelli già fatti, quindi si può interrompere. Le scene in piazza vanno a 2-5 fotogrammi al secondo, quelle in Blender a uno ogni 19 secondi: in tutto circa quattro ore su quattro processori.
4. **Testi**: `film3/testiA_r.json` (apertura) e `testi_r.json` (loggia). `gira3t2.js` ne fa i cartelli in `cart_r`.
5. **Montaggio**: `film2/inter.sh` porta la sala a 24 fotogrammi, `film3/monta_video3.py` mette in ordine la loggia, `film3/rimonta_r.py A` e `B` fanno i due film. La musica è quella delle versioni precedenti, perché i tempi non sono cambiati; `narra.py` ci mette sopra la voce narrante.

## Registro delle modifiche

- **0.1** (27/12/2026): volti dai ritratti e testi più corti.
