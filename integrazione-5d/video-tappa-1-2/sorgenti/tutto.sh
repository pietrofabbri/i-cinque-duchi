cd /home/user/film3; rm -f fatto1 fatto2
v(){ for q in 0 1; do python3 -W ignore bottega.py $q f12 2 $1 >/dev/null 2>>r$1.log; done; }
( v 0 & v 1 & wait; touch fatto1 ) &
( node gira3.js 1 f 24 0 9999 >g1.log 2>&1; node gira3.js 2 f 24 0 9999 >g2.log 2>&1; touch fatto2 ) & wait
