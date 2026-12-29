#!/bin/bash
# disegna.sh NN lavoro nome secondo_copertina luogo…   — fotogrammi, scritte, montaggio e copia in gioco/. Riprende: i fotogrammi gia' fatti restano.
# Se cambiano scena, luoghi o tempi: cancellare prima lavoro/vera/f.
case $1 in [2-5]??) TAPPA=tappa-${1:0:1}-${1:1};; *) TAPPA=tappa-1-$1;; esac  # 201 = primo film del secondo anno
A="$(cd "$(dirname "$0")" && pwd)"; R="$A/../../.."; T="$A/../$TAPPA"; NN=$1; W=$2; N=$3; C=$4; shift 4
cd "$W/vera" || exit 1
python3 "$A/unisci.py" "$R/gioco/index.html" "$W/figure_dati.js" "$T" film.html "$@" || exit 1
node "$A/gira.js" cart cart || exit 1
S=$(python3 -c "import json;print(len(json.load(open('tempi.json'))['testi']))"); [ "$(ls cart | wc -l)" = "$S" ] || { echo "SCRITTE MANCANTI"; exit 1; }
for i in 0 1 2 3; do "$A/insisti.sh" node "$A/gira.js" f 24 $i 4 & done; wait
Q=$(python3 -c "import json;print(round(sum(json.load(open('tempi.json'))['dur'].values())*24))"); [ "$(ls f | grep -c 'jpg$')" -ge "$Q" ] || { echo "FOTOGRAMMI MANCANTI"; exit 1; }
python3 "$A/monta.py" "$N" || { echo "MONTAGGIO FALLITO"; exit 1; }
cp "$N.mp4" "$N.vtt" "$R/gioco/"; cp "f/$(printf %05d $((C*24))).jpg" "$R/gioco/copertina-$N.jpg"; cp "$N.mp4" "/mnt/project-files/cinque-duchi-film/film-$NN-$N.mp4" 2>/dev/null; echo "FILM PRONTO $NN"
