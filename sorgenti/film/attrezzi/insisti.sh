#!/bin/bash
# insisti.sh comando…  — rilancia un programma che riprende da solo (voci.py, gira.js) se muore, al massimo 5 volte.
# Le voci occupano fino a 10 GB: mai insieme ai fotogrammi, altrimenti il sistema chiude uno dei due.
for i in 1 2 3 4 5;do "$@" && exit 0;echo "interrotto (tentativo $i), riprendo";sleep 5;done;exit 1
