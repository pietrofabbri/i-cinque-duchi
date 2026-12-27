"""Anno 2, film prima della tappa 2-16: Archita di Taranto. La misura comune di due corde: togliere la corta dalla lunga finche' sono uguali (algoritmo di Euclide, Elementi VII).
30 e 18: 12 e 18, 12 e 6, 6 e 6. La colomba di legno che vola la racconta Aulo Gellio (Notti attiche X, 12), citando Favorino."""
B={'archita0':"Una corda di trenta palmi, una di diciotto. Quale pezzo le misura tutte e due?",
'ercoleprimo0':"Un palmo!",'archita1':"Sì, ma io voglio il più lungo.",
'isabella0':"Tolgo la corta dalla lunga, finché sono uguali.",
'lettore0':"Dodici e diciotto. Dodici e sei. Sei e sei.",'ercoleprimo1':"Sei palmi!",
'archita2':"A Roma Tiberio Gracco divide le terre. Per ognuno, la stessa regola."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('vola',0,[(None,V,"Taranto. Un autore antico racconta che Archita costruì una colomba di legno, e che volava.",.7)]),
('corde',0,[v('archita0',.5),v('ercoleprimo0',.5),v('archita1',.4)]),
('taglia',0,[v('isabella0',.5),v('lettore0',.7),v('ercoleprimo1',.5)]),
('prova',0,[(None,V,"Il pezzo da sei sta cinque volte nella prima corda e tre nella seconda. Il metodo è nel libro di Euclide.",.4)]),
('missione',0,[v('archita2',.6)]),
('titolo',4.4,[])]
