#!/bin/bash
# prossimo.sh: voci e montaggio del primo film non finito di /root/coda.txt, uno solo, poi si ferma. Riprende da dov'era.
S=/home/user/i-cinque-duchi/sorgenti/film/attrezzi; source /root/film-lavoro/v/bin/activate
exec 9>/root/prossimo.chiave; flock -n 9 || { echo "gia' in corso"; exit 1; }
R=$(while read -r n r; do [ -n "$n" ] && [ ! -f /root/f${n#0}/fatto ] && [ ! -f /root/f${n#0}/saltato ] && { echo "$n $r"; break; }; done < /root/coda.txt); [ "$R" = "" ] && { echo "CODA VUOTA"; exit 0; }
set -- $R; n=$1; nome=$2; cop=$3; shift 3; W=/root/f${n#0}; echo "film $n"
[ -f $W/vera/audio.wav ] || { T=$(( $(cat $W/tentativi 2>/dev/null || echo 0) + 1 )); echo $T > $W/tentativi; bash $S/notte.sh $n $W; }
[ -f $W/vera/audio.wav ] && bash $S/disegna.sh $n $W $nome $cop "$@" && touch $W/fatto && echo "FILM $n FATTO"; [ -f $W/fatto ] || { G=$(( $(cat $W/guasti 2>/dev/null || echo 0) + 1 )); echo $G > $W/guasti; [ $G -ge 4 ] && touch $W/saltato; }; [ -f $W/fatto ] || [ "$(cat $W/tentativi 2>/dev/null || echo 1)" -lt 5 ] || touch $W/saltato
