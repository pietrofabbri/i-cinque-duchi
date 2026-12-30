"""Anno 4, film prima della tappa 4-7: Leibniz, un comando e tanti modi di eseguirlo (polimorfismo).
Vero: la macchina di Leibniz fa le quattro operazioni (progetto dagli anni 1670, esemplare finito nel 1694; il riporto non funzionava sempre); Newton e Leibniz trovano il calcolo infinitesimale ognuno per conto suo e poi litigano.
Nostro: la visita, le battute, i tre modi di fare 7 per 6."""
B={'ercole0':"Quanto fa sette per sei?",
'leibniz0':"Chiedilo alla mia macchina. Basta girare la manovella.",
'leibniz1':"Io, Leibniz, ho costruito ruote che moltiplicano. Io intanto penso ad altro.",
'leibniz2':"Do a tutti lo stesso ordine. Ognuno lo esegue a modo suo.",
'renata0':"E se due persone scoprono la stessa cosa?",
'leibniz3':"Newton dice che l'ho copiato. Non è vero.",
'ercole1':"Due nomi, una scoperta. Posto numero sette.",
'lettore0':"C'è un medico. Ha una pianta in mano."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('leibniz0',.5)]),
('studio',0,[v('leibniz1',.8),(None,V,"Nel 1694 è pronta una macchina che fa le quattro operazioni.",.4)]),
('comando',0,[v('leibniz2',.8),(None,V,"Un nome solo, tanti modi di eseguirlo. In informatica è il polimorfismo.",.8)]),
('newton',0,[v('renata0',.6),v('leibniz3',.7),(None,V,"Newton e Leibniz trovarono il calcolo infinitesimale ognuno per conto suo.",.4)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
