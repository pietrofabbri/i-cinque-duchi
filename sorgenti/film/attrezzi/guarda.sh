#!/bin/bash
F=$(ls /mnt/project-files/cinque-duchi-film/film-$1-*.mp4) && /root/fogli.sh $1 $F 2>&1 | tail -4 | cut -c1-300; grep "^$1 " /root/coda.txt; grep capito /root/f${1#0}/voci.log | cut -c17-150; grep -o "titolo(t.*" /home/user/i-cinque-duchi/sorgenti/film/$(case $1 in 2??) echo tappa-2-${1:1};; *) echo tappa-1-$1;; esac)/scena.js | cut -c1-200
