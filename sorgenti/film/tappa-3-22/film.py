"""Anno 3, film prima della tappa 3-22: Boccaccio e le cose aperte da chiudere.
Vero: il Decameron ha cento novelle in dieci giornate, dette da dieci giovani; Boccaccio lo scrive dopo la peste del 1348; Chichibio e' nella sesta giornata; in XML ogni elemento aperto va chiuso, altrimenti il documento non e' valido e il programma si ferma.
Nostro: le battute."""
B={'alfonso0':"Ho chiuso la valigia. Questa volta parto.",
'lucrezia0':"Hai chiuso dentro anche il mantello.",
'lettore0':"Cassa numero dieci.",
'boccaccio0':"Io, Boccaccio, ho messo cento novelle in dieci giornate. Le raccontano in dieci.",
'boccaccio1':"Apro la giornata. Apro la novella. Poi chiudo la novella, e chiudo la giornata.",
'lettore1':"Qui una novella è rimasta aperta. Mi fermo.",
'boccaccio2':"La prossima cassa viene da Parigi. Tommaso d'Aquino comincia sempre da una domanda."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('mantello',0,[v('alfonso0',.8),v('lucrezia0',.7),v('lettore0',1.5)]),
('certaldo',0,[v('boccaccio0',.8),(None,V,"È il Decameron. Lo scrive dopo la peste del 1348.",.4)]),
('scatole',0,[v('boccaccio1',.7),(None,V,"L'XML funziona così. Ogni segno dice che cosa c'è dentro.",.6)]),
('aperta',0,[v('lettore1',1.4)]),
('missione',0,[v('boccaccio2',.5)]),
('titolo',4.4,[])]
