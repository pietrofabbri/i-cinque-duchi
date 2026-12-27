#!/bin/bash
# ripassato.sh NN id 'nota': segna la seconda passata di un film del primo anno, salva solo i suoi file e verifica il push
cd /home/user/i-cinque-duchi; python3 - "$1" "$3" <<'P'
import json,sys
p='sorgenti/film/avanzamento.json';d=json.load(open(p))
f=next(x for x in d['film'] if x['livello']==int(sys.argv[1]));f['seconda_passata']=__import__('datetime').date.today().isoformat();f['note']=(f.get('note') or '')+' Seconda passata: '+sys.argv[2]
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1);open(p,'a').write('\n')
P
git add gioco/$2.mp4 gioco/$2.vtt gioco/copertina-$2.jpg sorgenti dati docs gioco/tappe gioco/index.html gioco/film.html
git commit -qm "film $1: seconda passata. $3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_013y2pdqBcELW8RhSGVT5NFj"; git push -q; git rev-parse HEAD; sleep 2; gh api repos/pietrofabbri/i-cinque-duchi/commits/cantiere/film-anno1 --jq .sha
