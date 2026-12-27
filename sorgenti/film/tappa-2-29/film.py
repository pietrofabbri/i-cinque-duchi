"""Anno 2, film prima della tappa 2-29: Amerigo Vespucci. Chi da' il nome a una cosa? In un documento condiviso resta scritto chi ha cambiato che cosa, e si puo' tornare indietro.
Vero: nel 1507 una carta stampata a Saint-Die' (Waldseemuller) usa il nome America, da Amerigo. Vespucci non l'aveva chiesto. Quelle terre erano abitate e avevano gia' molti nomi."""
B={'vespucci0':"Io, Amerigo, ho scritto delle lettere. Quel nome l'ha messo un altro.",
'isabella0':"E chi ci viveva già, come la chiamava?",
'vespucci1':"In molti modi. Nessuno l'ha chiesto a loro.",
'ercoleprimo0':"Io sulla carta scrivo Ercolia. Al posto di Ferrara.",
'isabella1':"Si vede chi è stato. E si torna indietro.",
'vespucci2':"La carta è piena. Tornate a Ferrara, vi aspettano in consiglio."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('riva',0,[(None,V,"Nel 1507 una carta stampata chiama una terra America, dal nome di Amerigo Vespucci.",.7)]),
('nome',0,[v('vespucci0',.6)]),
('prima',0,[v('isabella0',.5),v('vespucci1',.7)]),
('ercolia',0,[v('ercoleprimo0',.5)]),
('insieme',0,[v('isabella1',1.2),(None,V,"In un documento condiviso resta scritto chi ha cambiato ogni parola.",.4)]),
('missione',0,[v('vespucci2',.5)]),
('titolo',4.4,[])]
