"""Anno 4, film prima della tappa 4-4: Hatshepsut, la stessa persona con altre righe nella scheda.
Vero: Hatshepsut e' regina, poi faraone, per circa vent'anni, intorno a 3500 anni fa; molte statue la mostrano con la barba posticcia dei faraoni; dopo la sua morte il nome e' scalpellato da molti muri; il suo tempio e' a Deir el-Bahari.
Nostro: la visita, le battute, la scheda."""
B={'lettore0':"Sulla scheda devo scrivere regina o faraone?",
'hatshepsut0':"Prima regina. Poi faraone.",
'hatshepsut1':"Io, Hatshepsut, con la corona ho avuto anche la barba. È finta, si lega dietro le orecchie.",
'hatshepsut2':"Il nome è lo stesso. Sono cambiate tre righe.",
'renata0':"E chi ha cancellato il tuo nome dai muri?",
'hatshepsut3':"Quelli venuti dopo. Però il martello lascia il segno.",
'ercole0':"Qui il nome resta. Posto numero quattro.",
'lettore1':"Il prossimo ha un palazzo pieno di stanze, e una porta sola."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('lettore0',.8),v('hatshepsut0',.5)]),
('tebe',0,[v('hatshepsut1',.8),(None,V,"Hatshepsut governa l'Egitto circa 3500 anni fa, per una ventina d'anni.",.4)]),
('scheda',0,[v('hatshepsut2',.8),(None,V,"Le righe di una scheda si chiamano attributi. Il loro valore può cambiare.",.6)]),
('muro',0,[v('renata0',.6),v('hatshepsut3',.6),(None,V,"Dopo la sua morte il suo nome fu tolto da molti muri. Gli archeologi l'hanno riletto.",.4)]),
('posto',0,[v('ercole0',.7),v('lettore1',1.0)]),
('titolo',4.4,[])]
