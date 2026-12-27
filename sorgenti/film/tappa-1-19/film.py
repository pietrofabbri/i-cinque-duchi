"""Il film prima della tappa 1-19: la colonna di piazza Ariostea, quattro statue, le regole scritte insieme."""
B={'borso0':"Lettore, chi c'è lassù?",
'lettore0':"C'è un papa.",'lettore1':"C'è la Libertà.",'lettore2':"C'è Napoleone.",'lettore3':"C'è Ariosto.",
'paggio0':"Quattro risposte diverse, e sempre sicuro.",
'borso1':"Scriviamo le regole insieme?",'paggio1':"Va bene. Se l'anno è questo, la statua è quella.",
'borso2':"Alfonso, dopo di voi comanderà il papa.",
'napoleone0':"Sono rimasto quassù solo quattro anni. Voglio un ritratto che duri di più.",
'napoleone1':"Chiedetelo a Boldini, a Parigi."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('colonna',0,[(None,V,"Su questa colonna sono salite quattro statue, una dopo l'altra.",.9),v('borso0',.6)]),
('risposte',0,[v('lettore0',.7),v('lettore1',.8),v('lettore2',.8),v('lettore3',.8),v('paggio0',.8)]),
('prato',0,[v('borso1',.6),v('paggio1',.6)]),
('regole',7.6,[(None,V,"Dal 1799 al 1810 lassù non c'era nessuno.",4.2)]),
('porte',11.4,[(None,V,'E: devono essere vere tutte e due.',.6),(None,V,'O: ne basta una.',.9),(None,V,'NON: rovescia la risposta.',1.2)]),
('messaggio',0,[v('borso2',.7)]),
('missione',0,[v('napoleone0',.8),v('napoleone1',.5)]),
('titolo',4.2,[])]
