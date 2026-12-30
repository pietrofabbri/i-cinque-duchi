"""Anno 4, film prima della tappa 4-14: Moctezuma e l'albero dei tributi (alberi).
Vero: Tenochtitlan stava su un'isola nel lago; le province mandavano tributi annotati in registri dipinti; dal 1519 diverse citta' si allearono con gli spagnoli.
Nostro: la visita, le battute, i numeri dell'albero."""
B={'ercole0':"Quante città comandi?",
'moctezuma0':"Tante. E tutte mi mandano qualcosa.",
'moctezuma1':"Io, Moctezuma, vivo in mezzo a un lago. Qui arrivano mais, cotone e cacao.",
'moctezuma2':"I villaggi danno alle province. Le province danno a me. A ogni passo si somma.",
'renata0':"E ai villaggi, che cosa torna indietro?",
'moctezuma3':"Alcuni erano stanchi di pagare.",
'ercole1':"Posto numero quattordici. Ci metto il cacao.",
'lettore0':"C'è uno che canta. Dicono che è cieco."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('moctezuma0',.5)]),
('lago',0,[v('moctezuma1',.8),(None,V,"Tenochtitlán era costruita su un'isola. Oggi lì c'è Città del Messico.",.4)]),
('albero',0,[v('moctezuma2',.9),(None,V,"Questa forma si chiama albero. In alto c'è la radice, in fondo ci sono le foglie.",.7)]),
('stanchi',0,[v('renata0',.6),v('moctezuma3',.8),(None,V,"Quando arrivarono gli spagnoli, molte città si allearono con loro.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
