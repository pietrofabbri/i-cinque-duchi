# riprende da dove era: ogni passo salta i fotogrammi già fatti
P=~/film/v/bin/python
cd ~/film/sorg; for r in 0 1 2 3; do node gira.js f 24 $r 4 & done; wait
cd /home/user/film2; for q in "0 1 2 3"; do i=0; for a in 571 1063 1555 2047; do node gira.js f 24 $a $((a+492)) & done; wait; done
cd /home/user/film3; for a in 0 280 560 840 ; do :; done
for t in 1 2; do for a in 0 413 826 1239; do node gira3m.js $t f 24 $a $((a+413)) & done; wait; done
touch /home/user/disegni_fatti
cd /home/user/film2; for q in 0 1 2 3; do $P -W ignore sala.py $q f12 1 0; done
cd /home/user/film3; $P -W ignore bottega.py 0 f12 1 0; $P -W ignore bottega.py 1 f12 1 0; $P -W ignore bottega24.py 1 f24 1 0; touch /home/user/blender_fatto
