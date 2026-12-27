"""Anno 2, film prima della tappa 2-11: Zenone di Elea. La scelta: se e' vero una strada, se e' falso l'altra; poi le due strade si ritrovano.
Zenone, allievo di Parmenide, V secolo a.C. Il paradosso di Achille e della tartaruga lo racconta Aristotele nella Fisica. Le due porte vengono dall'affresco della biblioteca dell'Escorial."""
B={'zenone0':"Al bivio fatti una domanda. Se è vero, di là. Se no, di qua.",
'isabella0':"Sta piovendo?",'lettore0':"Questo è falso.",'isabella1':"Allora di qua.",
'ercoleprimo0':"E dall'altra parte?",'zenone1':"Arrivavi qui lo stesso.",
'ercoleprimo1':"Io corro più di una tartaruga.",'zenone2':"Se parte prima, non la raggiungi mai.",
'zenone3':"Andate sulle Alpi, da Annibale. A ogni montagna i suoi soldati sono di meno."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[(None,V,"Elea, oggi Velia. Zenone era allievo di Parmenide.",.7),v('zenone0',.5)]),
('bivio',0,[v('isabella0',.6),v('lettore0',.6),v('isabella1',.5),(None,V,"Nei programmi la scelta si scrive con «se». In inglese, «if».",.6)]),
('insieme',0,[v('ercoleprimo0',.5),v('zenone1',.9)]),
('sfida',0,[v('ercoleprimo1',.5),v('zenone2',.6)]),
('corsa',0,[(None,V,"Quando Achille arriva dov'era la tartaruga, lei è già un po' più avanti. E così sempre. Eppure, in una gara vera, la supera.",.4)]),
('missione',0,[v('zenone3',.6)]),
('titolo',4.4,[])]
