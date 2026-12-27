"""Il film prima della tappa 1-8: Alfonso I costruisce una cassa con otto caselle. Borso vuole chiudere dentro anche l'ultima goccia: le caselle tornano a zero e il coperchio salta."""
B={'borso0':"Mi serve una cassa per chiudere la Macchia.",
'alfonso0':"Io, Alfonso, fondo cannoni. Questo si chiama Giulia.",
'alfonso1':"Otto caselle. Ognuna può essere vuota o piena.",
'alfonso2':"Tutte piene. Basta così.",'paggio0':"Ne manca una goccia.",'borso1':"Dentro anche quella!",'alfonso3':"No! Non ci sta!",
'borso2':"La tua cassa non funziona.",'alfonso4':"La cassa va benissimo. Sei tu che non sai contare.",
'alfonso5':"La Macchia è entrata nel teatro. Stasera lo inaugurano.",'borso3':"E chi avvisa Foschini?",'alfonso6':"Devi andarci tu."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('castello',0,[(None,V,'Il Castello fu cominciato nel 1385, dopo una rivolta dei ferraresi.',.5),v('borso0',.5)]),
('cannone',0,[v('alfonso0',.8),(None,V,'Era fatto con il bronzo di una statua di papa Giulio II, opera di Michelangelo.',.7)]),
('cassa',0,[v('alfonso1',.8)]),
('entra',0,[v('alfonso2',4.2)]),
('goccia',0,[v('paggio0',.5),v('borso1',.6),v('alfonso3',.3)]),
('zero',5.6,[]),
('scoppia',3.4,[]),
('litigio',0,[v('borso2',.7),v('alfonso4',.6)]),
('finestra',0,[v('alfonso5',.8),v('borso3',.6),v('alfonso6',.9)]),
('titolo',4.2,[])]
