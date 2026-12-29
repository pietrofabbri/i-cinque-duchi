"""I personaggi di tutto un anno in un file solo: gioco/tappe/anno-N.js. Uso: python3 anno.py N figure_dati.js figura1 figura2…"""
import base64, json, os, re, sys
QUI = os.path.dirname(os.path.abspath(__file__)); n, dati, *nomi = sys.argv[1:]
s = open(dati).read(); D, _ = json.JSONDecoder().raw_decode(s[s.index('{'):])
b = base64.b64decode(D['b']); fuori = b''; g = {}; inizi = sorted(r[1] for v in D['g'].values() for r in v) + [len(b)]
for k in nomi:
    g[k] = []
    for r in D['g'][k]:
        f = b[r[1]:inizi[inizi.index(r[1]) + 1]]; g[k].append([r[0], len(fuori), *r[2:]]); fuori += f
o = f'{QUI}/../../gioco/tappe/anno-{n}.js'
open(o, 'w').write(f"window.DUCHI_ANNI[{int(n)}] = " + json.dumps(dict(g=g, b=base64.b64encode(fuori).decode(), volti=re.search(r'FIG_VOLTI="([^"]+)"', s)[1]), separators=(',', ':')) + ";\n"); print(o, os.path.getsize(o))
