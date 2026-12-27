#!/bin/bash
# coda: aspetta la catena, poi fa i film scritti in /root/coda.txt (NN nome copertina luoghi…), rileggendola ogni volta. Con "fine" si ferma.
S=/home/user/i-cinque-duchi/sorgenti/film/attrezzi; source /root/film-lavoro/v/bin/activate
while pgrep -f "/root/catena.sh" >/dev/null; do sleep 10; done
while :; do R=$(while read -r n r; do [ -n "$n" ] && [ ! -f /root/f${n#0}/fatto ] && [ ! -f /root/f${n#0}/saltato ] && { echo "$n $r"; break; }; done < /root/coda.txt); [ "$R" = "" ] && { sleep 20; continue; }; [ "${R%% *}" = fine ] && break
 set -- $R; n=$1; nome=$2; cop=$3; shift 3; W=/root/f${n#0}; T=$(( $(cat $W/tentativi 2>/dev/null || echo 0) + 1 )); echo $T > $W/tentativi
 [ -f $W/vera/audio.wav ] || bash $S/notte.sh $n $W; [ -f $W/vera/audio.wav ] && bash $S/disegna.sh $n $W $nome $cop "$@" && touch $W/fatto; [ -f $W/fatto ] || [ $T -lt 3 ] || touch $W/saltato
done; echo CODA FINITA
