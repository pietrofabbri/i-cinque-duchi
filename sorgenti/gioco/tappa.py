"""Costruisce il file di una tappa nuova: gioco/tappe/1-NN.js. Uso: python3 tappa.py NN figure_dati.js figura1 figura2…
Mette insieme le figure (solo quelle nominate, prese dal figure_dati.js del film), le prove di dati/tappe-nuove/ e il luogo di src/tappe/."""
import base64, json, os, re, sys
QUI = os.path.dirname(os.path.abspath(__file__)); nn, dati, *nomi = sys.argv[1:]  # NN del primo anno, 2NN del secondo
T = f'{nn[0]}-{nn[1:]}' if len(nn) == 3 else f'1-{nn}'
s = open(dati).read(); i = s.index('{'); D, fine = json.JSONDecoder().raw_decode(s[i:]) if s[i + 1] == '"' else (None, 0)
b = base64.b64decode(D['b']); fuori = b''; g = {}
inizi = sorted(r[1] for v in D['g'].values() for r in v) + [len(b)]
for n in [x for x in nomi if x in D['g']]:  # se ospite e' un oggetto, il nome del film non e' una figura
    g[n] = []
    for r in D['g'][n]:
        fetta = b[r[1]:inizi[inizi.index(r[1]) + 1]]; g[n].append([r[0], len(fuori), *r[2:]]); fuori += fetta
volti = re.search(r'FIG_VOLTI="([^"]+)"', s)[1]
fig = json.dumps(dict(g=g, b=base64.b64encode(fuori).decode(), volti=volti), separators=(',', ':'))
prove = open(f'{QUI}/../../dati/tappe-nuove/tappa-{T}.js').read(); luogo = open(f'{QUI}/src/tappe/luogo-{T}.js').read()
js = f"window.DUCHI_TAPPE[{int(nn)}] = {{ figure: {fig},\ncrea({{ THREE, V3, Impasto, M4, box, cil, sfe, cono, tornio, asta, estr, rnd, P, OST, svg, TESTA, volto, figurina, figura, lampione, casa }}) {{\n{prove}\n{luogo}\n}} }};\n"
o = f'{QUI}/../../gioco/tappe/{T}.js'; open(o, 'w').write(js); print(o, len(js))
