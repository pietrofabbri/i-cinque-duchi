"""Anno 3, film prima della tappa 3-20, prova di corte: rifare il camerino con le copie.
Vero: il Festino degli dei di Bellini (1514) e' a Washington; Bacco e Arianna di Tiziano a Londra; la Festa di Venere e gli Andrii a Madrid; una foto PNG non perde informazioni quando si salva.
Nostro: le battute, la stanza com'era."""
B={'lucrezia0':"Alfonso, dove sono i quadri?",
'alfonso0':"Non li ho presi io. In valigia non ci stanno.",
'bellini0':"Io, Giovanni Bellini, ho dipinto una festa di dei proprio per questa stanza.",
'lettore0':"Posso rifarla con le copie. Mi serve una foto grande, salvata senza buttare niente.",
'lucrezia1':"E che cosa manca?",
'bellini1':"La tela. E le mie pennellate, viste di lato.",
'bellini2':"La prossima cassa viene da Aquisgrana. Carlo Magno di notte impara a scrivere."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('vuota',0,[v('lucrezia0',.8),v('alfonso0',.7)]),
('festa',0,[v('bellini0',.8)]),
('mappa',0,[(None,V,"Oggi quel quadro è a Washington. Quelli di Tiziano sono a Londra e a Madrid.",.8)]),
('copie',0,[v('lettore0',.7)]),
('manca',0,[v('lucrezia1',.5),v('bellini1',.7)]),
('missione',0,[v('bellini2',.5)]),
('titolo',4.4,[])]
