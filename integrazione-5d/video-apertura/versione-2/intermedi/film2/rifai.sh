cd /home/user/film2; rm -f fattoA
node gira.js f 24 1157 1436 > ga1.log 2>&1 & node gira.js f 24 2069 2310 > ga2.log 2>&1 & node gira.js f 24 2310 2539 > ga3.log 2>&1 & wait; touch fattoA
