"""Il film prima della tappa 1-12: a Casa Romei le Sibille sono diventate grigie. Tre luci bastano per ridare i colori."""
B={'borso0':"Romei! Finalmente uno che conosco.",
'romei0':"Le mie Sibille hanno perso i colori.",'romei1':"Annunciavano il futuro. Adesso non le guarda nessuno.",
'paggio0':"Rosso e verde insieme fanno giallo!",
'romei2':"Io, Romei, il pittore l'ho pagato caro. Voi, duca, non pagavate mai.",'borso1':"Bella, quella gialla.",
'monaca0':"Vengo dal convento qui vicino. In un ritratto è sparita la faccia di una duchessa.",'romei3':"Prendete le tre luci."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('cortile',0,[(None,V,'Giovanni Romei, mercante, costruì questa casa a metà del Quattrocento.',.6),v('borso0',.5)]),
('grigie',0,[v('romei0',.6),v('romei1',.5)]),
('luci',0,[(None,V,'Anche uno schermo fa i colori con tre luci: rossa, verde e blu.',2.4)]),
('giallo',0,[v('paggio0',1.3)]),
('conto',0,[v('romei2',.5),v('borso1',.5)]),
('dito',4.6,[(None,'racconta','Il dito indica Schifanoia. Il paggio non dice niente.',1.6)]),
('monaca',0,[v('monaca0',.9),v('romei3',.5)]),
('titolo',4.2,[])]
