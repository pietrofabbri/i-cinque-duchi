# File intermedi del video di apertura
Le cartelle `film` e `film2` vanno messe in `/home/user/`: gli script usano quei percorsi.

- `film2/figure.pkl.gz`: personaggi modellati, da scompattare con `gunzip`. Lo produce `figure.py`: i volti si cambiano lì.
- `film2/sala.py`: costruisce la sala e la anima (Blender come modulo Python `bpy`). Non esiste un file .blend: la scena nasce ogni volta dallo script.
- `film2/sala_tutto.sh`, poi `film2/inter.sh`: rendono la sala a 12 pose al secondo e la portano a 24.
- `film/testi.json`: sottotitoli della prima stesura. Quelli in uso sono in `video-tappa-1-2/intermedi/film3/testiA_r.json`.
- `film/gioco.html`: copia del gioco da cui `monta2.py` prende la piazza disegnata.
- `film/suono.py`: rigenera la musica. Legge `musica.js` dai sorgenti del gioco.

Se cambiano i volti va rifatto anche `figure_dati.js`, con `esporta.py`.
