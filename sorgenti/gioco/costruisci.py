"""Unisce tutto in una pagina sola che funziona anche senza rete. Uso: python3 costruisci.py <three.min.js> <cartella font>"""
import base64, sys
t, f = sys.argv[1:3]
b = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
ff = ''.join(f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{b(f'{f}/{d}/package/files/{d}-latin-{w}-normal.woff2')}) format('woff2')}}\n" for n, d, w in [('Grenze', 'grenze-gotisch', 700), ('Jost', 'jost', 700), ('Atkinson', 'atkinson-hyperlegible', 400), ('Atkinson', 'atkinson-hyperlegible', 700), ('Alegreya', 'alegreya', 700)])
ff += f"@font-face{{font-family:Alegreya;font-weight:700;src:url(data:font/woff2;base64,{b(f'{f}/alegreya/package/files/alegreya-greek-700-normal.woff2')}) format('woff2');unicode-range:U+0370-03FF}}\n"
segni = 'const SEGNI_LIS = {' + ','.join(f"{k}:'data:video/mp4;base64,{b(f'src/segni/{k}.mp4')}'" for k in ['casa', 'libro', 'soldi', 'grazie']) + '};\n'
l = lambda *n: '\n'.join(open(f'src/{x}.js').read() for x in n)
# una volta sola: dati pesanti e città. Dentro creaTappa: tutto ciò che ogni tappa ha per conto suo
js = segni + l('figure_dati', 'citta') + '\nfunction creaTappa(TAP, RAD) {\n' + l('dati', 'tappa', 'stile', 'figure', 'icone', 'mondo', 'musica', 'cornice', 'prove', 'loggia', 'gioco', 'sogno', 'tutorial', 'cammino') + '\n}\nCITTA.avvia();'
h = open('src/pagina.html').read()
h = h.replace('/*FONT*/', ff).replace('/*THREE*/', open(t).read().replace('</script', '<\\/script')).replace('/*GIOCO*/', '{\n' + js + '\n}')
open('index.html', 'w').write(h); print(len(h))
