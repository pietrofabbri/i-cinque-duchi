"""Anno 4, film prima della tappa 4-10, prova di corte: Ercole II descrive l'archivio (modellare un sistema).
Vero: nel 1598 gli Este lasciano Ferrara e l'archivio va a Modena; una parte delle carte e' andata persa.
Nostro: il deposito, le battute, il foglio bianco al posto numero dieci."""
B={'lettore0':"Oggi non viene nessuno. Descrivi l'archivio.",
'ercole0':"Ci vivo da mesi. È facile.",
'ercole1':"Io, Ercole Secondo, vedo scaffali, carte e nomi. Da dove comincio?",
'ercole2':"Un posto contiene una carta. Una carta parla di una persona.",
'renata0':"E le carte che mancano, dove le scrivi?",
'ercole3':"Non so nemmeno quante sono.",
'ercole4':"Posto numero dieci. Ci metto un foglio bianco.",
'lettore1':"Bussano. È uno che scrive istruzioni."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('lettore0',.8),v('ercole0',.5)]),
('deposito',0,[v('ercole1',.8),(None,V,"Nel 1598 gli Este lasciano Ferrara. L'archivio va a Modena.",.5)]),
('modello',0,[v('ercole2',.8),(None,V,"Fare un modello vuol dire scegliere che cosa serve sapere, e che cosa no.",.7)]),
('mancano',0,[v('renata0',.6),v('ercole3',.8)]),
('posto',0,[v('ercole4',.7),v('lettore1',1.0)]),
('titolo',4.4,[])]
