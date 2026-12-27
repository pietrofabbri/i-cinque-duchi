#!/bin/bash
# catena: finisce il 5, poi voce, foglio di prova e montaggio dei film pronti, uno alla volta. Un film fallito non ferma gli altri.
S=/home/user/i-cinque-duchi/sorgenti/film/attrezzi
source /root/film-lavoro/v/bin/activate
while pgrep -f "disegna.sh 04" >/dev/null; do sleep 5; done
uno(){ n=$1; nome=$2; cop=$3; shift 3; W=/root/f${n#0}; [ -f $W/fatto ] && return
 [ -f $W/vera/audio.wav ] || bash $S/notte.sh $n $W
 [ -f $W/vera/audio.wav ] && bash $S/disegna.sh $n $W $nome $cop "$@" && touch $W/fatto; }
uno 05 chiozzi 20 comune chiostro vicolo studio
uno 06 meis 6 comune vicolo meis
uno 07 obizzo 6 comune volto registri
uno 08 alfonso 6 comune castello
uno 09 foschini 6 comune teatro
uno 10 guarino 9 comune vicolo biblioteca
echo CATENA FINITA
