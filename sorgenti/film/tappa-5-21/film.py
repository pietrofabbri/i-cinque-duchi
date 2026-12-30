"""Anno 5, film prima della tappa 5-21: la strada piu' corta (Dijkstra).
Vero: nel 1956 Edsger Dijkstra, seduto con la fidanzata al tavolino di un caffe' di Amsterdam, penso' in venti minuti, senza carta ne' matita, come trovare la strada piu' corta fra due citta'. Lo racconto' lui in un'intervista. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json): «camin» vuol dire cammino, ma a Ferrara nel 1570 erano caduti i camini.
Nostro: il caffe' disegnato, la mappa delle macerie, i minuti, le battute."""
B={'paggio0':"Per il castello si passa di qui. Ci passo da sempre.",
'leonora0':"Fino a ieri. Oggi c'è un camino in mezzo alla strada.",
'lettore0':"«ma dove per la selva è il camin dritto»",
'dijkstra0':"Non avevo carta né matita. Così ho tenuto solo le cose semplici.",
'dijkstra1':"Parti da dove sei. Vai sempre al posto più vicino che non hai ancora visto.",
'leonora1':"Ieri otto minuti. Oggi dieci, più o meno due. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('camino',0,[v('paggio0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('caffe',0,[(None,V,"Amsterdam, 1956. Al tavolino di un caffè, Edsger Dijkstra trova in venti minuti come cercare la strada più corta.",.6),v('dijkstra0',.4)]),
('mappa',0,[v('dijkstra1',.6),v('leonora1',.8)]),
('titolo',4.4,[])]
