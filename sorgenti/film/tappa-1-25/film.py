"""Il film prima della tappa 1-25: Ariosto e i canti falsi, la Macchia torna, le tre edizioni del poema."""
B={'ariosto0':"Questi canti non li ho scritti io. Qualche verso, però, è riuscito.",
'paggio0':"Mezzo libro è bianco!",'borso0':"La Macchia è tornata. Riprendiamo la caccia.",
'ariosto1':"Aspettate. Mancano solo i canti falsi.",'paggio1':"Allora segno ogni modifica, con la data.",
'ariosto2':"Il Lettore ha provato a imbrogliarmi. Fatelo controllare da chi inventa per mestiere.",'ariosto3':"Alla Porta degli Angeli c'è un chimico, Giulio Natta."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('casa',5.4,[(None,V,"Ludovico Ariosto passa qui i suoi ultimi anni. Corregge ancora l'«Orlando furioso».",.7)]),
('canti',0,[v('ariosto0',.9)]),
('notte',5.2,[]),
('mattina',0,[v('paggio0',.6),v('borso0',.7)]),
('falsi',0,[v('ariosto1',1.4)]),
('registro',0,[v('paggio1',.5)]),
('versioni',12.5,[(None,V,"Il poema esce nel 1516, nel 1521 e nel 1532. Nell'ultima versione i canti passano da quaranta a quarantasei.",.8)]),
('missione',0,[v('ariosto2',.6),v('ariosto3',.5)]),
('titolo',4.2,[])]
