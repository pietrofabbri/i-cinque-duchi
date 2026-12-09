"""Scarica da The Latin Library (https://thelatinlibrary.com/) i testi latini di fonti/latino/.

Uso: python3 scarica_the_latin_library.py [parte-del-nome-file ...]
Senza argomenti scarica tutto; con argomenti solo i file il cui nome li contiene.
Scritto il 09/12/2026. Serve la rete verso thelatinlibrary.com (senza www) e `curl`.
Note: alcune pagine del sito sono in UTF-16 (il codice le riconosce dal BOM); i numeri di
paragrafo (tag <a name=n><b>n</b></a> del sito) diventano « [n] » nel testo, i numeri di verso (span al 70%) diventano « {n} ».
I testi di archive.org (Mayhoff, Calcagnini, Giraldi, Statuti, Adamo di Brema, Olao Magno,
Ficino, Leone Africano, Albumasar) si scaricano come nel README: pagina /stream/<id>/<id>_djvu.txt,
testo dentro <pre>.
"""
import re,sys,html,subprocess,concurrent.futures as cf,os,time
BASE='https://thelatinlibrary.com/'
import os
OUT=os.path.dirname(os.path.abspath(__file__))+'/'
def get(u):
    for i in range(3):
        r=subprocess.run(['curl','-s','--max-time','40',u],capture_output=True)
        if r.returncode==0 and len(r.stdout)>200:
            b=r.stdout
            if b[:2] in (b'\xff\xfe',b'\xfe\xff'): return b.decode('utf-16','replace')
            return b.decode('utf-8','replace')
        time.sleep(1)
    return ''
def links(idx,pat):
    t=get(BASE+idx)
    base=idx.rsplit('/',1)[0]+'/' if '/' in idx else ''
    out=[]
    for h in re.findall(r'href="([^"#]+)"',t,flags=re.I):
        if re.search(pat,h) and not h.startswith('http') and not h.startswith('/'):
            u=base+h
            if u not in out: out.append(u)
    return out
def text(t):
    t=re.sub(r'(?is)<(script|style|head).*?</\1>','',t)
    t=re.sub(r'(?is)<p class="?internal_navigation.*?</p>','',t)
    t=re.sub(r'(?is)<p class="?margin.*?</p>','',t)
    t=re.sub(r'(?is)<a name="?([\w\-]+)"?>\s*<b>[^<]*</b>\s*</a>',r' [\1] ',t)
    t=re.sub(r'(?i)<br\s*/?>','\n',t)
    t=re.sub(r'(?i)</(p|div|h\d|tr)>','\n\n',t)
    t=re.sub(r'(?is)<span[^>]*font-size: 70%[^>]*>(\d+)</span>',r' {\1}',t)
    t=re.sub(r'(?is)<a name="?(\w+)"?[^>]*>\s*</a>',r'',t)
    t=re.sub(r'<[^>]+>','',t)
    t=html.unescape(t).replace('\xa0',' ')
    t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n[ \t]+','\n',t); t=re.sub(r'\n{3,}','\n\n',t)
    # drop footer
    t=re.sub(r'(?s)\n(The Miscellany|The Latin Library|The Classics Page).*$','',t)
    return t.strip()
def build(name,title,urls):
    with cf.ThreadPoolExecutor(8) as ex: pages=list(ex.map(lambda u:get(BASE+u),urls))
    miss=[u for u,p in zip(urls,pages) if not p]
    body='\n\n'.join(f'##### {u}\n{text(p)}' for u,p in zip(urls,pages) if p)
    head=f'# {title}\n# Fonte: The Latin Library (https://thelatinlibrary.com/), scaricato il 09/12/2026. Le pagine sono separate da righe «##### url»; i numeri fra graffe {{n}} sono i numeri di verso del sito.\n\n'
    open(OUT+name,'w').write(head+body+'\n')
    print(name,len(urls),'pagine',len(body),'byte', 'MANCANTI:'+str(miss) if miss else '')
W=[
 ('plinio-il-vecchio-naturalis-historia-praef-1-5.txt','Plinio il Vecchio, Naturalis historia, praefatio e libri 1-5 (la sola parte presente sul sito)',lambda:links('pliny1.html',r'pliny\.nh')),
 ('plinio-il-giovane-epistulae.txt','Plinio il Giovane, Epistularum libri decem',lambda:links('pliny.html',r'pliny\.ep')),
 ('cicerone-de-divinatione.txt','Cicerone, De divinatione',lambda:['cicero/divinatione1.shtml','cicero/divinatione2.shtml']),
 ('cicerone-de-natura-deorum.txt','Cicerone, De natura deorum',lambda:['cicero/nd1.shtml','cicero/nd2.shtml','cicero/nd3.shtml']),
 ('cicerone-pro-flacco.txt','Cicerone, Pro Flacco',lambda:['cicero/flacco.shtml']),
 ('cicerone-de-officiis.txt','Cicerone, De officiis',lambda:['cicero/off1.shtml','cicero/off2.shtml','cicero/off3.shtml']),
 ('cicerone-de-fato.txt','Cicerone, De fato',lambda:['cicero/fato.shtml']),
 ('cicerone-de-haruspicum-responso.txt','Cicerone, De haruspicum responso',lambda:['cicero/haruspicum.shtml']),
 ('cicerone-de-re-publica.txt','Cicerone, De re publica',lambda:[f'cicero/repub{i}.shtml' for i in range(1,7)]),
 ('cicerone-de-legibus.txt','Cicerone, De legibus',lambda:[f'cicero/leg{i}.shtml' for i in range(1,4)]),
 ('cicerone-tusculanae-disputationes.txt','Cicerone, Tusculanae disputationes',lambda:[f'cicero/tusc{i}.shtml' for i in range(1,6)]),
 ('livio-ab-urbe-condita.txt','Livio, Ab urbe condita (libri 1-10, 21-45, i soli presenti sul sito)',lambda:links('liv.html',r'livy/liv\.\d+\.shtml')),
 ('svetonio-de-vita-caesarum.txt','Svetonio, De vita Caesarum',lambda:[u for u in links('suet.html',r'suetonius/') if re.search(r'caesar|aug|tib|cal|claudius|nero|galba|otho|vit|vesp|titus|dom',u) and not re.search(r'terence|virgil|horace|tibullus|persius|lucan|pliny|crispus|gram|rhet',u)]),
 ('svetonio-de-viris-illustribus.txt','Svetonio, De viris illustribus (Vita Vergilii, Horati ecc.)',lambda:[u for u in links('suet.html',r'suetonius/') if re.search(r'terence|virgil|horace|tibullus|persius|lucan|pliny|crispus|gram|rhet',u)]),
 ('virgilio-aeneis.txt','Virgilio, Aeneis',lambda:[f'vergil/aen{i}.shtml' for i in range(1,13)]),
 ('virgilio-eclogae.txt','Virgilio, Eclogae',lambda:[f'vergil/ec{i}.shtml' for i in range(1,11)]),
 ('virgilio-georgica.txt','Virgilio, Georgica',lambda:[f'vergil/geo{i}.shtml' for i in range(1,5)]),
 # aggiunti il 09/12/2026 (latino cristiano e medievale, decisione di Pietro del 09/12/2026)
 ('vulgata-exodus.txt','Biblia Sacra Vulgata, Exodus',lambda:['bible/exodus.shtml']),
 ('vulgata-ad-philippenses.txt','Biblia Sacra Vulgata, Epistula ad Philippenses',lambda:['bible/philip.shtml']),
 ('vulgata-apocalypsis.txt','Biblia Sacra Vulgata, Apocalypsis Ioannis',lambda:['bible/revelation.shtml']),
 ('iacopo-da-varazze-legenda-aurea-christophorus.txt','Iacopo da Varazze, Legenda aurea, De Sancto Christophoro',lambda:['voragine/chris.shtml']),
 ('ovidio-fasti.txt','Ovidio, Fasti',lambda:[f'ovid/ovid.fasti{i}.shtml' for i in range(1,7)]),
 ('ovidio-metamorphoses.txt','Ovidio, Metamorphoses',lambda:[f'ovid/ovid.met{i}.shtml' for i in range(1,16)]),
 ('ovidio-ars-amatoria.txt','Ovidio, Ars amatoria',lambda:[f'ovid/ovid.artis{i}.shtml' for i in range(1,4)]),
 ('tacito-annales.txt','Tacito, Annales (libri 1-6, 11-16)',lambda:links('tac.html',r'tac\.ann')),
 ('tacito-historiae.txt','Tacito, Historiae',lambda:links('tac.html',r'tac\.hist')),
 ('tacito-germania.txt','Tacito, Germania',lambda:['tacitus/tac.ger.shtml']),
 ('tacito-agricola.txt','Tacito, Agricola',lambda:['tacitus/tac.agri.shtml']),
 ('varrone-res-rusticae.txt','Varrone, Rerum rusticarum libri tres',lambda:['varro.rr1.html','varro.rr2.html','varro.rr3.html']),
 ('varrone-de-lingua-latina.txt','Varrone, De lingua latina (libri 5-10)',lambda:['varro.ll5.html','varro.ll6.html','varro.ll7.html','varro.ll8.html','varro.ll9.html','varro.ll10.html']),
 ('orazio-carmina.txt','Orazio, Carmina',lambda:[f'horace/carm{i}.shtml' for i in range(1,5)]),
 ('orazio-sermones.txt','Orazio, Sermones',lambda:['horace/serm1.shtml','horace/serm2.shtml']),
 ('orazio-epistulae.txt','Orazio, Epistulae',lambda:['horace/epist1.shtml','horace/epist2.shtml']),
 ('orazio-epodi.txt','Orazio, Epodi',lambda:['horace/ep.shtml']),
 ('marziale-epigrammata.txt','Marziale, Epigrammata',lambda:links('martial.html',r'martial/mart\d+\.shtml')),
 ('giovenale-saturae.txt','Giovenale, Saturae',lambda:[f'juvenal/{i}.shtml' for i in range(1,17)]),
 ('petronio-satyricon.txt','Petronio, Satyricon',lambda:['petronius1.html']),
 ('lucano-bellum-civile.txt','Lucano, Bellum civile (Pharsalia)',lambda:[f'lucan/lucan{i}.shtml' for i in range(1,11)]),
 ('lucrezio-de-rerum-natura.txt','Lucrezio, De rerum natura',lambda:[f'lucretius/lucretius{i}.shtml' for i in range(1,7)]),
 ('valerio-massimo-facta-et-dicta.txt','Valerio Massimo, Facta et dicta memorabilia',lambda:[f'valmax{i}.html' for i in range(1,10)]),
 ('gellio-noctes-atticae.txt','Gellio, Noctes Atticae',lambda:links('gellius.html',r'gellius/gellius\d+\.shtml')),
 ('curzio-rufo-historiae-alexandri.txt','Curzio Rufo, Historiae Alexandri Magni (libri 3-10)',lambda:links('curtius.html',r'curtius/')),
 ('giustino-epitome.txt','Giustino, Epitoma Historiarum Philippicarum',lambda:links('justin.html',r'justin/\d+\.html')),
 ('isidoro-etymologiae.txt','Isidoro di Siviglia, Etymologiae',lambda:links('isidore.html',r'isidore/\d+\.shtml')),
 ('cassiodoro-variae.txt','Cassiodoro, Variae',lambda:links('cassiodorus.html',r'cassiodorus/varia')),
 ('orosio-historiae-adversus-paganos.txt','Orosio, Historiae adversus paganos',lambda:links('orosius.html',r'orosius/')),
 ('igino-fabulae.txt','Igino, Fabulae',lambda:links('hyginus.html',r'hyginus/')),
 ('solino-collectanea.txt','Solino, Collectanea rerum mirabilium',lambda:links('solinus.html',r'solinus')),
 ('seneca-epistulae-morales.txt','Seneca, Epistulae morales ad Lucilium',lambda:links('sen.html',r'sen/seneca\.ep')),
 ('einardo-vita-karoli.txt','Einardo, Vita Karoli Magni',lambda:['ein.html']),
 ('obsequente-prodigiorum-liber.txt','Giulio Obsequente, Prodigiorum liber',lambda:['obsequens.html']),
 ('nepote-vitae.txt','Cornelio Nepote, De viris illustribus (Vitae)',lambda:links('nepos.html',r'nepos/')),
 ('cicerone-pro-sexto-roscio-amerino.txt','Cicerone, Pro Sexto Roscio Amerino',lambda:['cicero/sex.rosc.shtml']),
 ('orazio-ars-poetica.txt','Orazio, Ars poetica',lambda:['horace/arspoet.shtml']),
 ('seneca-hercules-furens.txt','Seneca, Hercules furens',lambda:['sen/sen.hercules.shtml']),
 ('seneca-naturales-quaestiones.txt','Seneca, Naturales quaestiones',lambda:[f'sen/sen.qn{i}.shtml' for i in range(1,8)]),
 ('terenzio-phormio.txt','Terenzio, Phormio',lambda:['ter.phormio.html']),
 ('plauto-persa.txt','Plauto, Persa',lambda:['plautus/persa.shtml']),
]
if __name__=='__main__':
    sel=sys.argv[1:]
    for n,t,f in W:
        if sel and not any(s in n for s in sel): continue
        try: build(n,t,f())
        except Exception as e: print(n,'ERR',e)
