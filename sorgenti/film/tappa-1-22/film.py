"""Il film prima della tappa 1-22: Ercole I e i suoi cantieri, il nome del paggio, la pagina falsa, i turni."""
B={'borso0':"Eccovi, fratello mio!",'ercoleprimo0':"Mettetevi in fila. Uno alla volta.",
'paggio0':"Tu lo sai come mi chiamo?",'lettore0':"Certo. Ecco il nome, il padre e la madre.",'paggio1':"A Borso non lo dico.",
'borso1':"Qui adesso c'è scritto che Ercole non ha mai governato.",
'ercoleprimo1':"Adesso tocca a voi. C'è qualcosa che non va?",'borso2':"No. Va tutto bene.",
'ercoleprimo2':"Ecco la firma. Questa polvere fa tossire tutti.",'ercoleprimo3':"Andate dal medico Brasavola a prendere una medicina."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('cantieri',0,[(None,V,"Ercole I è fratello di Borso e duca dopo di lui. Dopo la guerra con Venezia ingrandisce Ferrara.",.8),v('borso0',.5),v('ercoleprimo0',.5)]),
('nome',0,[v('paggio0',.6),v('lettore0',.7),v('paggio1',.9)]),
('pagina',0,[v('borso1',1.0)]),
('turni',12.0,[(None,V,"Un programma in corso si chiama processo. Il processore ne serve uno per volta, poi passa al prossimo.",.8)]),
('tocca',0,[v('ercoleprimo1',.6),v('borso2',1.0)]),
('missione',0,[v('ercoleprimo2',1.0),v('ercoleprimo3',.5)]),
('titolo',4.2,[])]
