"""Anno 3, film prima della tappa 3-11: Ariosto e la ricerca di uno schema in un testo.
Vero: l'Orlando furioso del 1532 ha 46 canti e intreccia le storie interrompendole; il verso e' I, 33 («Fugge tra selve spaventose e scure»), detto di Angelica; come si cerca una parola lettera per lettera.
Nostro: le battute."""
B={'alfonso0':"Con la nebbia parto senza farmi vedere.",
'lucrezia0':"Ti vedo benissimo.",
'lettore0':"Cassa numero venti.",
'ariosto0':"Io, Ludovico Ariosto, interrompo le storie sul più bello. Così volete il resto.",
'alfonso1':"Allora, dov'è scappata Angelica?",
'lettore1':"Cerco la parola selve. Confronto le lettere. Se una è diversa, mi sposto di un posto.",
'ariosto1':"Non cantate vittoria. Nel canto dopo scappa di nuovo.",
'ariosto2':"La prossima cassa viene da Aquisgrana. Dentro c'è una virgola di troppo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('nebbia',0,[v('alfonso0',.8),v('lucrezia0',.7),v('lettore0',1.4)]),
('casa',0,[v('ariosto0',.8),(None,V,"L'Orlando furioso ha quarantasei canti, con tante storie intrecciate.",.4)]),
('dove',0,[v('alfonso1',.6)]),
('cerca',0,[v('lettore1',.7),(None,V,"Si chiama ricerca di uno schema. La usa ogni programma quando cerchi una parola in un testo.",.5)]),
('scappa',0,[v('ariosto1',.7)]),
('missione',0,[v('ariosto2',.5)]),
('titolo',4.4,[])]
