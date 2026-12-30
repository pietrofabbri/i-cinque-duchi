"""Anno 4, film prima della tappa 4-9: Mansa Musa e la fila dei pozzi (lista collegata).
Vero: nel 1324 Mansa Musa, re del Mali, passa dal Cairo durante il pellegrinaggio alla Mecca; le cifre sull'oro cambiano da una fonte all'altra.
Nostro: la visita, le battute, i cinque pozzi in fila."""
B={'ercole0':"Come si attraversa un deserto?",
'mansa0':"Un pozzo alla volta.",
'mansa1':"Io, Mansa Musa, sono andato dal Mali alla Mecca. Ogni pozzo mi mostrava il prossimo.",
'mansa2':"Un pozzo si riempie di sabbia. Quelli dopo ci sono ancora, ma nessuno li trova.",
'renata0':"E tutto l'oro che portavi?",
'mansa3':"Ogni volta che lo raccontano, aumenta.",
'ercole1':"Posto numero nove. Chi bussa adesso?",
'lettore0':"Nessuno. Stavolta tocca a te."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('mansa0',.5)]),
('pozzi',0,[v('mansa1',.8),(None,V,"Nel 1324 il re del Mali arriva al Cairo con la sua carovana. Va in pellegrinaggio.",.4)]),
('fila',0,[v('mansa2',.8),(None,V,"Anche i dati si possono mettere in fila così. Si chiama lista collegata.",.7)]),
('oro',0,[v('renata0',.6),v('mansa3',.7),(None,V,"Quanto oro avesse davvero, non lo sappiamo.",.4)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
