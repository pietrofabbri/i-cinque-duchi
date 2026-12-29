#!/bin/bash
# notte.sh NN cartella   — voci, scelta e tempi di un film, di fila. Riprende da dov'era.
case $1 in [2-5]??) TAPPA=tappa-${1:0:1}-${1:1};; *) TAPPA=tappa-1-$1;; esac  # 201 = primo film del secondo anno
cd "$(dirname "$0")/../$TAPPA" || exit 1; export LAVORO=$2 HF_HUB_DISABLE_XET=1; mkdir -p "$2"
../attrezzi/insisti.sh python ../attrezzi/voci.py > "$2/voci.log" 2>&1; python ../attrezzi/scegli.py 2>&1 | grep -a "capito\|->\|rror" > "$2/scegli.log"
export PYTHONPATH=$PWD; mkdir -p "$2/vera"; cd "$2" && python "$OLDPWD/../attrezzi/tempi.py" && python "$OLDPWD/suono.py" && cp tempi.json battute.json audio.wav vera/; echo "VOCI PRONTE $1"
