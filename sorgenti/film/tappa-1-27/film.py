"""Il film prima della tappa 1-27: Teodoro Bonati, la piena cancellata, il dato strano ma vero."""
B={'borso0':"In fondo c'è la mia tomba. La vedrò dopo.",
'paggio0':"La Macchia ha coperto una misura. Allora è falsa, la tolgo.",
'bonati0':"Rimettila! Quella piena c'è stata davvero.",'bonati1':"Se nessuno la ricorda, la prossima farà più danni.",
'borso1':"La Macchia cancella tutto quello che le sembra strano. Anche il vero.",
'bonati2':"Prima di inseguirla, guardate che cosa succede a una città che dimentica.",'bonati3':"Andate da Giorgio Bassani, al cimitero ebraico. Lì, senza macchina e senza registro."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('certosa',0,[(None,V,"Borso ha fondato la Certosa nel 1452, come monastero.",.7),v('borso0',.5)]),
('coperta',0,[v('paggio0',1.0)]),
('piena',0,[v('bonati0',.5),v('bonati1',.6)]),
('grafico',13.0,[(None,V,"Un numero strano può essere un errore. Prima di toglierlo si cercano altre misure degli stessi giorni.",.8)]),
('strano',0,[v('borso1',.6)]),
('missione',0,[v('bonati2',.6),v('bonati3',.6)]),
('titolo',4.2,[])]
