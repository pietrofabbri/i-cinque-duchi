"""Anno 4, film prima della tappa 4-1: la nave finita non passa dalla porta, perche' nel disegno la porta non c'era. Arriva Gilgamesh con una tavoletta.
Vero: Ercole II e' duca dal 1534; Gilgamesh e' l'eroe di un poema scritto sull'argilla, forse un re esistito davvero; all'inizio del poema Uruk e' fatta di quattro parti, case, palmeti, cave d'argilla e il tempio di Ishtar, che vale mezza parte.
Nostro: la nave nella sala, i trenta posti, le battute, Renata che chiede dei mattoni. Il dono della tavoletta e' inventato."""
B={'ercole0':"Io sono Ercole, il nuovo duca. La nave è finita. Portiamola fuori.",
'lettore0':"È più larga della porta.",
'ercole1':"Nel mio disegno ci stava.",
'renata0':"Nel tuo disegno la porta non c'era.",
'gilgamesh0':"Io, Gilgamesh, ho fatto le mura di Uruk. Di me resta un po' d'argilla.",
'lettore1':"Case, palme, argilla, un tempio. Tutta la città in quattro pezzi.",
'renata1':"E chi ha portato i mattoni?",
'gilgamesh1':"Quello non l'ho scritto.",
'ercole2':"La nave non esce. Allora ci mettiamo dentro il mondo.",
'lettore2':"Posto numero uno. Fuori aspetta già una carovana."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('nave',0,[(None,V,"Nel 1534 Ercole II d'Este diventa duca di Ferrara.",.7),v('ercole0',.4)]),
('porta',0,[v('lettore0',.6),v('ercole1',.5)]),
('disegno',0,[v('renata0',1.4)]),
('uruk',0,[v('gilgamesh0',.8),(None,V,"Gilgamesh è l'eroe di un poema scritto sull'argilla. Forse è stato un re vero.",.4)]),
('pezzi',0,[v('lettore1',.7),(None,V,"Il poema comincia così. Un modello tiene solo le parti che servono.",.5)]),
('mattoni',0,[v('renata1',.6),v('gilgamesh1',.8)]),
('posto',0,[v('ercole2',.8),v('lettore2',.9)]),
('titolo',4.4,[])]
