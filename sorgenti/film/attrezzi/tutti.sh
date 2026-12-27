#!/bin/bash
# aspetta il lavoro in corso, poi fa un film dopo l'altro finche' la coda non e' vuota
for k in $(seq 40); do while ps -eo args | grep -q "^/bin/bash /root/prossimo.sh"; do sleep 5; done; /root/prossimo.sh > /root/prossimo.log 2>&1; grep -q "CODA VUOTA" /root/prossimo.log && break; sleep 2; done
