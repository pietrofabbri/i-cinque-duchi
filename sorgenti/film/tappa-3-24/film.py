"""Anno 3, film prima della tappa 3-24: Dürer e il disegno fatto di istruzioni.
Vero: nel 1515 un rinoceronte arriva a Lisbona; Dürer non lo vede, lavora su una descrizione e uno schizzo arrivati a Norimberga; nella xilografia c'e' un cornetto sul dorso che l'animale non ha, e per secoli molti l'hanno copiato; SVG descrive il disegno con forme e coordinate, percio' si ingrandisce senza sgranare.
Nostro: le battute. Il tracciato del film e' ricalcato a mano dalla stampa, semplificato."""
B={'alfonso0':"Ho disegnato il posto dove vado.",
'lucrezia0':"Ma se non l'hai mai visto!",
'lettore0':"Cassa numero sei.",
'durer0':"Io, Dürer, non ho mai visto un rinoceronte. L'ho disegnato da una descrizione.",
'lettore1':"Datemi le istruzioni. Un cerchio qui. Una linea fino a lì. Poi una curva.",
'durer1':"Gli ho messo un cornetto sulla schiena. Quello vero non ce l'ha.",
'durer2':"La prossima cassa viene da Venezia. Aldo Manuzio fa libri che stanno in tasca."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('mappa',0,[v('alfonso0',.8),v('lucrezia0',.6),v('lettore0',1.4)]),
('casa',0,[v('durer0',.8),(None,V,"L'animale era arrivato a Lisbona nel 1515. A Norimberga arrivò solo una lettera con uno schizzo.",.4)]),
('istruzioni',0,[v('lettore1',.6),(None,V,"Un disegno scritto così è un SVG. Lo ingrandisci quanto vuoi e resta nitido.",1.2)]),
('corno',0,[v('durer1',.6),(None,V,"Per secoli molti hanno copiato anche quello.",.4)]),
('missione',0,[v('durer2',.5)]),
('titolo',4.4,[])]
