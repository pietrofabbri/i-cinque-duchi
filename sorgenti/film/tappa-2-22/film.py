"""Anno 2, film prima della tappa 2-22: Marco Polo a Venezia. Ricerca lineare: si aprono le porte una per una, dalla prima, finche' si trova quella giusta.
Il pepe e' alla settima porta su otto: sette porte aperte. Nel caso peggiore si aprono tutte.
Marco Polo parte nel 1271 e torna nel 1295: ventiquattro anni. Le botteghe sono inventate; la corte e' quella detta del Milion, dove si dice che fosse la casa dei Polo."""
B={'polo0':"Cerco la bottega del pepe. Non ricordo quale porta è.",
'isabella0':"Apriamole una per una, dalla prima.",
'ercoleprimo0':"Settima porta: il pepe!",
'polo1':"Funziona, ma è già sera.",
'polo2':"Domani andate dai copisti. Un errore passa di mano in mano."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('corte',0,[(None,V,"Venezia, 1295. Marco Polo torna a casa dopo ventiquattro anni di viaggio.",.7)]),
('dubbio',0,[v('polo0',.5),v('isabella0',.5)]),
('porte',0,[v('ercoleprimo0',7.0),(None,V,"Con mille porte, nel caso peggiore, se ne aprono mille.",.6)]),
('sera',0,[v('polo1',.6),v('polo2',.7)]),
('titolo',4.4,[])]
