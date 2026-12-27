#!/usr/bin/env python3
"""Mette la pagina appena costruita al posto di gioco/index.html.
Uso: python3 pubblica.py pagina-costruita.html "I cinque duchi: tappe …"
I filmati dei segni si riprendono dalla pagina già pubblicata: sono gli stessi, ma senza i dati di chi li ha convertiti."""
import re, sys
from pathlib import Path

VECCHIA = Path(__file__).resolve().parents[2] / 'gioco/index.html'
nuova, titolo = Path(sys.argv[1]).read_text(), sys.argv[2]
segni = re.compile(r'^const SEGNI_LIS = .*$', re.M)
puliti = segni.search(VECCHIA.read_text()).group(0)
assert set(re.findall(r'(\w+):\'data:', puliti)) == set(re.findall(r'(\w+):\'data:', segni.search(nuova).group(0))), 'I segni non sono gli stessi: vanno ripuliti a mano'
nuova = segni.sub(lambda _: puliti, nuova, count=1)
nuova = re.sub(r'<title>[^<]*</title>', lambda _: f'<title>{titolo}</title>', nuova, count=1)
VECCHIA.write_text(nuova)
print(len(nuova), 'byte')
