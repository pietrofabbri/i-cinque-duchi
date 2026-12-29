"""Anno 3, film prima della tappa 3-30: Isabella e l'elenco. Le trenta casse le ha mandate lei. La casella 1 e' vuota: e' la valigia di Alfonso.
Vero: Isabella d'Este, sorella di Alfonso, vive a Mantova, scrive migliaia di lettere e raccoglie opere d'arte nel suo studiolo; un sito tiene i dati in un elenco e li mostra nell'ordine scelto.
Nostro: le casse, la valigia, le battute, il mappamondo di Ercole."""
B={'lettore0':"Cassa numero trenta. C'è solo un elenco.",
'lucrezia0':"Conosco questa scrittura. È di tua sorella.",
'isabella0':"Io, Isabella, le ho mandate tutte. Una per ogni posto che mio fratello non ha visto.",
'isabella1':"Se cambi l'ordine, cambi quello che vedi.",
'lettore1':"Manca la numero uno.",
'lucrezia1':"È quella vicino alla porta. Da trent'anni.",
'alfonso0':"È vuota. Non ho mai saputo che cosa metterci.",
'ercole0':"Padre, io un'idea ce l'ho. Ci serve una nave."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('elenco',0,[v('lettore0',1.2),v('lucrezia0',.7)]),
('studiolo',0,[v('isabella0',.8),(None,V,"Isabella d'Este vive a Mantova. Scrive migliaia di lettere e raccoglie opere d'arte.",.4)]),
('ordine',0,[v('isabella1',.9),(None,V,"Un sito tiene le cose in un elenco. Chi lo visita sceglie come metterle in fila.",.6)]),
('manca',0,[v('lettore1',.7),v('lucrezia1',.6)]),
('vuota',0,[v('alfonso0',2.6)]),
('nave',0,[v('ercole0',1.2)]),
('titolo',4.4,[])]
