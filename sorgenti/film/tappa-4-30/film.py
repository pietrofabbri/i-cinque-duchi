"""Anno 4, film prima della tappa 4-30, l'ultima: quelli che non hanno firmato (tutto insieme, il valore che manca).
Vero: di moltissime persone nessun registro riporta il nome; in un database un valore mancante e' NULL, diverso da zero e da un testo vuoto; il terremoto di Ferrara e' del novembre 1570 (qui non si dice ancora).
Nostro: il cassetto di Renata, i foglietti, la nave, le battute."""
B={'ercole0':"Ventinove posti pieni. Ne manca uno.",
'lettore0':"La riga trenta non ha un nome.",
'renata0':"Ho un cassetto che non ti ho mai aperto.",
'renata1':"La levatrice. Il rematore. Chi ha cucito la vela.",
'ercole1':"Allora inventiamo i nomi.",
'renata2':"No. Scriviamo che mancano.",
'ercole2':"La nave è finita. Ma è più larga della porta.",
'renata3':"Per farla uscire ci vorrebbe un terremoto."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('lettore0',.5),v('renata0',.7)]),
('cassetto',0,[v('renata1',1.1),(None,V,"Di moltissime persone nessun registro ha scritto il nome.",.7)]),
('inventa',0,[v('ercole1',.6),v('renata2',.5)]),
('registro',0,[(None,V,"In un database la casella senza valore si chiama NULL. Non è zero, e non è uno spazio.",1.6)]),
('nave',0,[v('ercole2',1.2),v('renata3',1.0)]),
('titolo',4.8,[])]
