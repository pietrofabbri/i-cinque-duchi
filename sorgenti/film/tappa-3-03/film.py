"""Anno 3, film prima della tappa 3-3: Augusto e la tabella con due numeri, riga e colonna.
Vero: Augusto lascia un riassunto dell'impero con il numero dei soldati e i luoghi (Svetonio, Augusto, 101); fiumi e citta' della tabella; il computer comincia a contare da zero.
Nostro: le battute, la stanza, la tavola di bronzo."""
B={'alfonso0':"Prendo solo il mantello.",
'lettore0':"Cassa numero tre.",
'lucrezia0':"È una tavola piena di caselle.",
'augusto0':"Io, Augusto, governo mezzo mondo da questa stanza. Mi basta una tavola.",
'lettore1':"Riga uno, colonna due. Alessandria.",
'alfonso1':"Io dico due, uno.",
'lettore2':"Allora è l'Eufrate.",
'lucrezia1':"Hai mandato i soldati nel fiume.",
'lucrezia2':"E chi non sta in nessuna casella?",
'augusto1':"Chi non è scritto, da qui non lo vedo.",
'augusto2':"La prossima cassa viene da Atene. Solone mette in fila la gente, dal più ricco."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('mantello',0,[v('alfonso0',.8),v('lettore0',1.4),v('lucrezia0',.8)]),
('stanza',0,[v('augusto0',.9),(None,V,"Augusto lasciò un riassunto dell'impero: quanti soldati c'erano, e dove.",.4)]),
('tavola',0,[v('lettore1',1.2),(None,V,"Due numeri: prima la riga, poi la colonna. Il computer comincia a contare da zero.",.5)]),
('scambio',0,[v('alfonso1',.6),v('lettore2',.7)]),
('fiume',0,[v('lucrezia1',.4),v('lucrezia2',.8)]),
('scritto',0,[v('augusto1',.6)]),
('missione',0,[v('augusto2',.5)]),
('titolo',4.4,[])]
