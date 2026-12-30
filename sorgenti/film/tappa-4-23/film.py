"""Anno 4, film prima della tappa 4-23: Vasco da Gama a Calicut (scegliere e unire).
Vero: 1498; i doni per il sovrano di Calicut (stoffe, cappelli, catini, zucchero, olio, miele) furono derisi; da Malindi lo guida un pilota il cui nome e' incerto.
Nostro: la visita, le battute, i prezzi."""
B={'ercole0':"Che regali hai portato?",
'vasco0':"Cappelli, catini, olio e miele. Hanno riso.",
'vasco1':"Io, Vasco da Gama, credevo di arrivare per primo. Il porto era già pieno di navi.",
'vasco2':"Delle merci tengo solo le righe che mi servono. Poi accanto metto i prezzi, che stanno in un'altra tabella.",
'renata0':"Chi ti ha mostrato la strada?",
'vasco3':"Un pilota. Il nome l'ho scritto male.",
'ercole1':"Posto numero ventitré. Il nome del pilota manca.",
'lettore0':"C'è un ammiraglio. Con lui c'è una giraffa."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('vasco0',.5)]),
('calicut',0,[v('vasco1',.8),(None,V,"Calicut, India, 1498. Mercanti arabi, persiani e indiani ci vengono da secoli.",.5)]),
('unire',0,[v('vasco2',.9),(None,V,"Scegliere righe e unire tabelle sono operazioni, come fare più e per.",.6)]),
('pilota',0,[v('renata0',.6),v('vasco3',.7),(None,V,"Da Malindi all'India lo guida un pilota esperto. Non sappiamo con certezza chi fosse.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
