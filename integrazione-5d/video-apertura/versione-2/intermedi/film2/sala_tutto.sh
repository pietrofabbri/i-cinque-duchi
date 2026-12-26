cd /home/user/film2; rm -f fatto
g(){ for q in $1; do python3 -W ignore sala.py $q f12 $2 $3 >/dev/null 2>>r$3.log; done; }
g "2 0 1 3" 3 0 & g "2 0 1 3" 3 1 & g "2 0 1 3" 3 2 & wait; touch fatto
