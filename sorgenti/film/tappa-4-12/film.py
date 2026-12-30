"""Anno 4, film prima della tappa 4-12: Confucio e gli spazi fra le parole (dividere un testo in pezzi).
Vero: Confucio muore nel 479 a.C. secondo la tradizione; i Dialoghi sono raccolti dopo, dagli allievi e da chi venne dopo di loro; il cinese antico si scriveva senza segni fra le frasi.
Nostro: la visita, le battute, l'esempio italiano «eraperdono»."""
B={'ercole0':"Questa riga non ha spazi.",
'confucio0':"Gli spazi li mette chi legge.",
'confucio1':"Io, Confucio, parlavo con gli allievi. Il libro l'hanno scritto loro.",
'confucio2':"Taglia qui, ed è un perdono. Taglia là, ed è un regalo.",
'renata0':"E tu, che cosa volevi dire?",
'confucio3':"Lo sapevano quelli che erano lì.",
'ercole1':"Dodici posti su trenta. Chi arriva?",
'lettore0':"Una maestra di matematica. Viene da Alessandria."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('confucio0',.5)]),
('qufu',0,[v('confucio1',.8),(None,V,"I Dialoghi di Confucio furono raccolti dopo la sua morte.",.4)]),
('taglio',0,[v('confucio2',1.2),(None,V,"Anche il computer divide un testo in pezzi, prima di capirlo. I pezzi si chiamano token.",.7)]),
('senso',0,[v('renata0',.6),v('confucio3',.9)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
