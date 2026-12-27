"""Prende le sagome vere degli edifici dal repository i-cinque-duchi e scrive src/dati.js.
Uso: python3 prepara_dati.py <cartella del repository>
Coordinate: u = metri a destra, v = metri verso chi gioca, origine al centro della facciata."""
import json, math, sys
R = sys.argv[1] + '/sorgenti/gis/'
Z = json.load(open(R + 'zona1_mappa.json'))
E = json.load(open(R + 'edifici_centro_local.json'))['edifici']
S = Z['sistema']; F, G, D = S['origine_locale_m'], S['giu'], S['destra']

def uv(p):
    x, y = p[0] - F[0], p[1] - F[1]
    return (x * D[0] + y * D[1], x * G[0] + y * G[1])

def semplifica(p, tol):
    if p[0] == p[-1]: p = p[:-1]
    fatto = True
    while fatto and len(p) > 4:
        fatto = False
        for i in range(len(p)):
            a, b, c = p[i - 1], p[i], p[(i + 1) % len(p)]
            L = math.hypot(c[0] - a[0], c[1] - a[1]) or 1e-9
            if abs((c[0] - a[0]) * (b[1] - a[1]) - (c[1] - a[1]) * (b[0] - a[0])) / L < tol:
                p = p[:i] + p[i + 1:]; fatto = True; break
    return p

def area(p): return sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))) / 2
def pacco(p):
    if area(p) < 0: p = p[::-1]
    return [round(c * 10) for q in p for c in q]

vicini, ids = [], set()
for e in Z['edifici']:
    ids.add(e['id'])
    p = semplifica([tuple(q) for q in e['p']], .25)
    if len(p) > 2 and abs(area(p)) > 6:
        vicini.append([1 if e['k'] == 'cattedrale' else 0, round(e['h'] * 10)] + pacco(p))
lontani = []
for e in E:
    if e[0] in ids: continue
    for pol in e[3]:
        p = semplifica([uv(q) for q in pol[0]], .9)
        if len(p) < 3 or abs(area(p)) < 25: continue
        if math.hypot(sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)) > 400: continue
        lontani.append([round(c / 5) for c in pacco(p)])
open('src/dati.js', 'w').write(
    '// Generato da prepara_dati.py. Edifici: Comune di Ferrara, open data (CC BY 4.0).\n'
    '// VICINI: [cattedrale?, altezza dm, u, v, ...] in decimetri. LONTANI: [u, v, ...] in mezzi metri.\n'
    'const VICINI=' + json.dumps(vicini, separators=(',', ':')) + ';\nconst LONTANI=' + json.dumps(lontani, separators=(',', ':')) + ';\n')
print(len(vicini), len(lontani))
