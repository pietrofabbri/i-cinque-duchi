"""Anno 2, film prima della tappa 2-24: Leon Battista Alberti. Cifrare vuol dire scambiare ogni lettera con un'altra; chi conta le lettere piu' frequenti trova lo scambio.
Messaggio inventato: LA CENA E ALLE SETTE, spostato di tre lettere sull'alfabeto di 21: OD FHQD H DOOH VHZZH. La E compare 5 volte, quindi la H 5 volte.
Vero: nel trattato sulle cifre (1466-67) Alberti parla di quanto sono frequenti le lettere e propone due dischi, da girare di tanto in tanto nel corso del messaggio."""
B={'alberti0':"Giro il disco, e ogni lettera diventa un'altra.",
'ercoleprimo0':"Così nessuno la legge.",
'isabella0':"Io conto. La acca torna cinque volte. Nella nostra lingua la lettera più comune è la e.",
'ercoleprimo1':"La cena è alle sette. Era facile.",
'alberti1':"Allora giro il disco anche a metà messaggio. Contare non basta più.",
'alberti2':"A Ferrara Rossetti disegna una piazza. Cercate un pennello."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('novella',0,[(None,V,"Firenze, 1470. Alberti ha finito questa facciata. Ha scritto anche un libro sui messaggi segreti.",.7)]),
('disco',0,[v('alberti0',.5)]),
('sicuro',0,[v('ercoleprimo0',.4)]),
('conta',0,[v('isabella0',.6)]),
('letto',0,[v('ercoleprimo1',.5)]),
('meta',0,[v('alberti1',.5),(None,V,"L'idea è sua: cambiare lo scambio mentre si scrive.",.4)]),
('missione',0,[v('alberti2',.5)]),
('titolo',4.4,[])]
