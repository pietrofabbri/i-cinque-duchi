"""Anno 3, film prima della tappa 3-2: Copernico e i numeri che non finiscono.
Vero: laurea a Ferrara nel 1503; il calendario giuliano sbaglia di circa undici minuti l'anno, e nel Cinquecento la primavera era indietro di circa dieci giorni; un decimo in base due non finisce mai e il computer lo arrotonda.
Nostro: le battute, la cassa, i conti in virgola. Copernico contava in sessantesimi, dove un terzo si scrive esatto (venti minuti): nel film non scrive numeri con la virgola, lo fa il Lettore."""
B={'alfonso0':"Stavolta parto davvero.",
'lettore0':"Cassa numero sette.",
'lucrezia0':"Dentro c'è solo un foglio di conti.",
'copernico0':"Io, Copernico, ho studiato nella vostra città. Poi sono tornato qui, a misurare il cielo.",
'lucrezia1':"Quanto fa uno diviso tre?",
'lettore1':"Zero virgola tre, tre, tre, tre, tre.",
'alfonso1':"E dopo?",
'lettore2':"Dopo finisce la carta.",
'copernico1':"L'errore è piccolo. Ma si somma, un anno dopo l'altro.",
'alfonso2':"Anche i miei cannoni sbagliano di poco.",
'lucrezia2':"Basta sapere di quanto.",
'copernico2':"La prossima cassa viene da Roma. Per trovare una casella servono due numeri."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('foglio',0,[v('alfonso0',.8),v('lettore0',1.4),v('lucrezia0',.7)]),
('torre',0,[v('copernico0',.9),(None,V,"Niccolò Copernico si laurea a Ferrara nel 1503.",.4)]),
('terzo',0,[v('lucrezia1',.5),v('lettore1',.5),v('alfonso1',.6),v('lettore2',.4)]),
('decimo',0,[(None,V,"Al computer succede con un decimo: nelle sue cifre non finisce mai. Lui lo taglia, e il conto sbaglia di pochissimo.",.6)]),
('calendario',0,[v('copernico1',.5),(None,V,"Il vecchio calendario sbagliava di undici minuti l'anno. Al tempo di Copernico erano già dieci giorni.",.4)]),
('quanto',0,[v('alfonso2',.6),v('lucrezia2',.7)]),
('missione',0,[v('copernico2',.6)]),
('titolo',4.4,[])]
