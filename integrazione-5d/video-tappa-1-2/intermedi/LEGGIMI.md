# File intermedi del video fra la tappa 1 e la 2 (loggia)
La cartella `film3` va in `/home/user/`. Servono anche `film` e `film2`, da `video-apertura/versione-2/intermedi`.

- `film3/base_sala.py` e `bottega24.py` (più `bottega.py`): la bottega dei merciai, resa in Blender (`bpy`). Non esiste un .blend. Usano `film2/figure.pkl`.
- `film3/scene_m.js`, montato da `monta3m.py`: le scene disegnate, con il cantiere. `gira3m.js` le rende.
- `film3/loggia0.jpg`: immagine della loggia nella pagina del Libro.
- `film3/testiA_r.json` e `testi_r.json`: sottotitoli in uso, di apertura e loggia. `cart_r/`: gli stessi come immagini (0-19 apertura, 20-35 loggia).
- `film3/rimonta_r.py A` monta l'apertura, `B` la loggia.
- `film3/suono_r.py`: rigenera la musica.
