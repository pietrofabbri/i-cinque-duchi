"""Anno 4, film prima della tappa 4-27: Florence Nightingale (raggruppare e contare).
Vero: arriva a Scutari nel novembre 1854; mancano sapone e asciugamani; i morti di gennaio 1855 sono 2761 per malattie, 83 per ferite, 324 per altre cause (dalla sua tabella); la commissione sanitaria del marzo 1855 pulisce le fogne e migliora l'aria; il diagramma a spicchi e' del 1858.
Nostro: la visita, le battute, il disegno rifatto con i suoi numeri."""
B={'ercole0':"Quanti soldati sono morti?",
'nightingale0':"Il totale non basta. Chiedetemi di che cosa.",
'nightingale1':"Sono Florence Nightingale, infermiera. Qui i letti sono pieni.",
'nightingale2':"Metto insieme i morti dello stesso mese. Poi li divido per causa.",
'nightingale3':"In blu le malattie, in rosso le ferite.",
'renata0':"E i loro nomi?",
'nightingale4':"Nel conto non ci sono.",
'ercole1':"Posto numero ventisette. Un foglio con dodici spicchi.",
'lettore0':"C'è un giornalista. Vuole provare la macchina."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('nightingale0',.4)]),
('corsia',0,[v('nightingale1',.8),(None,V,"Scutari, 1854. L'ospedale inglese è senza sapone e senza asciugamani.",.5)]),
('spicchi',0,[v('nightingale2',.8),v('nightingale3',.5),(None,V,"A gennaio 1855: 83 morti per le ferite, 2761 per le malattie.",.7)]),
('nomi',0,[v('renata0',.6),v('nightingale4',.6),(None,V,"Nel 1855 si puliscono le fogne e si cambia l'aria. I morti calano.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
