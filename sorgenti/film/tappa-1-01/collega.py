# collega il film della prima tappa al gioco: python3 collega.py <file...> (sorgente tutorial.js o pagina costruita)
import sys
C=[
("function saltaTutto() {","""// il film della tappa: parte da solo una volta, quando il tutorial è finito (o saltato) e prima della prima prova
const filmTappa = poi => { const fatto = () => { const m = memo.n; m.film = 1; memo.n = m; poi(); }; if (TAP !== 1) return poi(); au.c?.suspend(); storia(() => { au.c?.resume(); fatto(); }, 'maurelio.mp4', 'copertina-maurelio.jpg'); };
function saltaTutto() {"""),
("PL.x = 3; PL.z = 22; comincia(f); }","PL.x = 3; PL.z = 22; S.blocco = true; filmTappa(() => comincia(f)); }"),
("if (m.fatto && m.n === undefined) v.onclick = () => comincia();","if (m.fatto && m.n === undefined) v.onclick = () => m.film ? comincia() : filmTappa(() => comincia());"),
]
for p in sys.argv[1:]:
    s=open(p).read()
    for a,b in C:
        assert s.count(a)==1,(p,a,s.count(a));s=s.replace(a,b)
    open(p,'w').write(s)
