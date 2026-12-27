"""Anno 2, film prima della tappa 2-6: Parmenide a Elea, davanti a Porta Rosa. Vero o falso, niente in mezzo; e le domande che non hanno due sole risposte.
La guerra persa: guerra di Ferrara contro Venezia, 1482-1484, pace di Bagnolo, il Polesine resta ai veneziani. Booleano da George Boole (1815-1864)."""
B={'parmenide0':"Una cosa è, oppure non è. In mezzo non c'è niente.",
'ercoleprimo0':"Io ho vinto tutte le guerre.",'lettore0':"Questo è falso.",'ercoleprimo1':"Quasi vero!",'lettore1':"Non c'è.",
'isabella0':"Dieci è più di tre?",'lettore2':"Questo è vero.",'isabella1':"Tre è uguale a dieci?",'lettore3':"Questo è falso.",
'isabella2':"Ed Elea, è bella?",'parmenide1':"Questa non chiederla a lui.",
'parmenide2':"Andate a Tuscolo. Cincinnato ripete lo stesso solco, finché il campo è finito."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[(None,V,"Elea, oggi Velia, è la città di Parmenide. Nel suo poema scrive di ciò che è, e di ciò che non è.",.7),v('parmenide0',.5)]),
('guerre',0,[v('ercoleprimo0',.4),v('lettore0',.5),v('ercoleprimo1',.5),v('lettore1',.5),(None,V,"Ercole perse contro Venezia, nel 1484, le terre del Polesine.",.5)]),
('lampada',0,[(None,V,"Un valore che può essere solo vero o falso si chiama booleano, dal matematico George Boole.",.5)]),
('domande',0,[v('isabella0',.5),v('lettore2',.5),v('isabella1',.5),v('lettore3',.5)]),
('bella',0,[v('isabella2',.5),v('parmenide1',.9)]),
('missione',0,[v('parmenide2',.6)]),
('titolo',4.4,[])]
