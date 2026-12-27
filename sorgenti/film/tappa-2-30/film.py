"""Anno 2, film prima della tappa 2-30: il consiglio di corte. La carta e' piena di citta', ma mancano le persone. Isabella finisce di leggere la lettera arrivata nella prima tappa. Ercole lascia il titolo in bianco.
Vero: dal 1492 Ercole I allarga Ferrara. Il consiglio, il muratore, il contadino e la lettera sono inventati."""
B={'ercoleprimo0':"La carta è piena! Ci sono tutte le città.",
'muratore0':"Duca, manca qualcosa. Manchiamo noi.",
'ercoleprimo1':"E voi chi siete?",
'muratore1':"Quelli che hanno fatto le strade.",
'isabella0':"Padre, la lettera ha ancora una riga.",
'isabella1':"Metteteci le persone che incontrate, non le terre che possedete.",
'ercoleprimo2':"Allora il titolo lo lascio bianco.",
'isabella2':"Lo scrive chi viene dopo. Alfonso ha già fatto la valigia."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('torna',0,[(None,V,"Dal 1492 Ercole I allarga Ferrara: strade nuove, mura nuove.",.7),v('ercoleprimo0',.5)]),
('manca',0,[v('muratore0',.6),v('ercoleprimo1',.4),v('muratore1',.4)]),
('riga',0,[v('isabella0',.6)]),
('lettera',0,[v('isabella1',.8,"«Metteteci le persone che incontrate, non le terre che possedete.»")]),
('persone',0,[(None,V,"Chi disegna una carta sceglie che cosa si vede e che cosa resta fuori.",1.0)]),
('bianco',0,[v('ercoleprimo2',.5),v('isabella2',.6)]),
('titolo',4.4,[])]
