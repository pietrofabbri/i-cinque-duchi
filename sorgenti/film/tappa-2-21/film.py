"""Anno 2, film prima della tappa 2-21: Carlo Magno ad Aquisgrana. L'inventario: a ogni nome un numero; si cerca il nome e si legge il numero.
Capitulare de villis, capitolo 19: nelle fattorie principali almeno 100 polli e 30 oche (da ricontrollare sul testo latino: «pullos habeant non minus C et aucas non minus XXX»). I buoi e il numero otto sono inventati.
Eginardo racconta che Carlo provo' a imparare a scrivere da adulto e teneva tavolette e fogli sotto il cuscino, con poco successo."""
B={'carlo0':"Voglio un elenco. Per ogni cosa, un nome e un numero.",
'isabella0':"Galline, cento. Oche, trenta. Buoi, otto.",
'ercoleprimo0':"Quante sono le oche?",
'lettore0':"Cerco il nome. Leggo il numero. Trenta.",
'carlo1':"A Venezia Marco Polo cerca una bottega. Sta aprendo tutte le porte."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('palatina',0,[(None,V,"Aquisgrana, verso l'800. Carlo Magno ordina quante galline e quante oche deve avere ogni fattoria.",.7)]),
('ordine',0,[v('carlo0',.5)]),
('elenco',0,[v('isabella0',.7),v('ercoleprimo0',.7),v('lettore0',.6)]),
('notte',0,[(None,V,"Imparò a scrivere tardi, e male. Teneva le tavolette sotto il cuscino per esercitarsi di notte.",.6)]),
('missione',0,[v('carlo1',.6)]),
('titolo',4.4,[])]
