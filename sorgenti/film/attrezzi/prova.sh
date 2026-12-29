#!/bin/bash
# prova.sh NN lavoro t1,t2,… luogo…   — qualche fotogramma da guardare, in un foglio solo: lavoro/prova.jpg
# Se le voci non ci sono ancora, usa tempi finti (una battuta dura quanto le sue lettere): lavoro/finta. Con le voci: lavoro/vera.
case $1 in [2-5]??) TAPPA=tappa-${1:0:1}-${1:1};; *) TAPPA=tappa-1-$1;; esac  # 201 = primo film del secondo anno
A="$(cd "$(dirname "$0")" && pwd)"; R="$A/../../.."; F="$A/../$TAPPA"; W=$2; Q=$3; shift 3; N=$(basename "$F" | cut -d- -f3)
if [ -f "$W/vera/tempi.json" ]; then cd "$W/vera"; else mkdir -p "$W/finta/scelte"; cd "$W/finta"; cp "$F/film.py" .; python3 - <<'P'
import numpy as np,soundfile as sf
from film import B
for k,t in B.items():sf.write(f'scelte/{k}.wav',np.r_[np.zeros(1000),.3*np.random.default_rng(1).normal(size=int(len(t)/14*24000)).clip(-1,1),np.zeros(1000)],24000)
P
python3 "$A/tempi.py"; fi
python3 "$A/unisci.py" "$R/gioco/index.html" "$W/figure_dati.js" "$F" film.html "$@" && rm -rf prova && node "$A/gira.js" prova "$Q" 2>&1 | head -12
python3 - "$W/prova.jpg" <<'P'
from PIL import Image;import glob,sys
L=sorted(glob.glob('prova/*.jpg'));n=len(L);c=3 if n>4 else 2;W=Image.new('RGB',(c*640,-(-n//c)*360))
for i,f in enumerate(L):W.paste(Image.open(f).resize((640,360)),(i%c*640,i//c*360))
W.save(sys.argv[1],quality=88);print(n,'fotogrammi')
P
