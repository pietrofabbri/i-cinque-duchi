"""Anno 2, film prima della tappa 2-28: i corrieri. Il nome diventa un indirizzo (DNS), la lettera si divide in pezzi numerati (pacchetti), ogni pezzo fa la sua strada, all'arrivo si rimettono in fila.
Vero: nel Quattrocento le poste usano stazioni con i cavalli freschi. La lettera e' inventata, e i corrieri veri non tagliavano le lettere: e' un modo per spiegare Internet."""
B={'ercoleprimo0':"Questa lettera va a Giovanni, a Milano.",
'corriere0':"Dove abita? Chiedo a chi tiene l'elenco dei nomi.",
'corriere1':"La lettera è grande. La divido in quattro pezzi, con un numero sopra.",
'corriere2':"Se una strada è chiusa, passo da un'altra.",
'isabella0':"Arrivano in disordine. Ma con i numeri si rimettono in fila.",
'corriere3':"Ora cercate Amerigo Vespucci. Una terra ha il suo nome, e lui non l'ha chiesto."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('cortile',0,[(None,V,"Nel Quattrocento le lettere viaggiano a cavallo, da una stazione all'altra.",.7)]),
('chiede',0,[v('ercoleprimo0',.5),v('corriere0',.5)]),
('elenco',4.6,[(None,V,"Anche in Internet un elenco trasforma ogni nome in un numero.",.4)]),
('pezzi',0,[v('corriere1',.6)]),
('strade',0,[v('corriere2',2.6)]),
('fila',0,[v('isabella0',1.0),(None,V,"Internet spedisce così ogni pagina, foto e messaggio.",.4)]),
('missione',0,[v('corriere3',.5)]),
('titolo',4.4,[])]
