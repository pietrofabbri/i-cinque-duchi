"""Anno 2, film prima della tappa 2-25: Biagio Rossetti e la grafica con la tartaruga. Avanti 6, gira 90, quattro volte: il quadrato si chiude perche' 4 x 90 = 360.
Ercole dice «gira un po'»: il Lettore gira di 70 gradi (scelti qui) e il disegno non si chiude. La scena e' inventata; vero e' che dal 1492 la citta' si allarga verso nord attorno a una piazza nuova, oggi piazza Ariostea."""
B={'rossetti0':"Avanti sei passi, poi gira. Quattro volte.",
'ercoleprimo0':"Ora provo io. Avanti sei, gira un po'. Quattro volte.",
'isabella0':"Un po' quanto? Lui non lo sa.",
'rossetti1':"Un quarto di giro. Novanta gradi, sempre. Così si torna al punto di partenza.",
'ercoleprimo1':"Lo stavo per dire.",
'rossetti2':"Ora andate a corte. Di Lucrezia Borgia se ne raccontano tante."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('cantiere',0,[(None,V,"Dal 1492 Ferrara cresce verso nord. Nel disegno di Rossetti c'è una grande piazza nuova.",.7)]),
('quadrato',0,[v('rossetti0',4.2)]),
('storto',0,[v('ercoleprimo0',3.6)]),
('quanto',0,[v('isabella0',.6)]),
('giro',0,[v('rossetti1',.5),(None,V,"Quattro volte novanta fa trecentosessanta: un giro intero.",.5)]),
('detto',0,[v('ercoleprimo1',.5)]),
('missione',0,[v('rossetti2',.5)]),
('titolo',4.4,[])]
