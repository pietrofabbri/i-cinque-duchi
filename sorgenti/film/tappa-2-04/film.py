"""Anno 2, film prima della tappa 2-4: Cassiodoro a Squillace. Gli stessi ordini del diagramma, ma scritti: una riga, un ordine. Quello che sta sotto il «se» sta piu' a destra.
Monastero di Vivario con le vasche dei pesci; il libro di ortografia scritto dopo i novant'anni: Cassiodoro, Institutiones I, 29 e De orthographia, prefazione."""
B={'ercoleprimo0':"Niente rombi, qui?",'cassiodoro0':"No. I miei monaci leggono. Un ordine per riga.",
'cassiodoro1':"Prendi il foglio. Copia la riga. Se hai sbagliato, correggi. Volta pagina.",
'isabella0':"Perché «correggi» sta più a destra?",'cassiodoro2':"Vale solo se hai sbagliato.",
'lettore0':"Copio la riga.",'isabella1':"C'è un errore!",'lettore1':"Correggo la lettera.",
'ercoleprimo1':"E la mia manica?",'lettore2':"Non era scritto.",
'cassiodoro3':"Una lettera sbagliata, poi, la ricopiano tutti.",
'cassiodoro4':"Tornate a Roma, da Appio Claudio. Sulla sua strada ogni cosa ha un posto e un nome."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('vivario',0,[(None,V,"Nel sesto secolo, vicino a Squillace, Cassiodoro fonda un monastero: ha le vasche per i pesci e una biblioteca.",.7),v('ercoleprimo0',.5),v('cassiodoro0',.4)]),
('righe',0,[v('cassiodoro1',.6)]),
('destra',0,[v('isabella0',.4),v('cassiodoro2',.4),(None,V,"I passi scritti così, a parole e in ordine, si chiamano pseudocodice.",.5)]),
('copia',0,[v('lettore0',.6)]),
('errore',0,[v('isabella1',1.5),v('lettore1',.5)]),
('manica',0,[v('ercoleprimo1',.9),v('lettore2',.4)]),
('libro',0,[(None,V,"Cassiodoro aveva più di novant'anni quando scrisse per i suoi monaci un libro di ortografia.",.5),v('cassiodoro3',.5)]),
('missione',0,[v('cassiodoro4',.6)]),
('titolo',4.4,[])]
