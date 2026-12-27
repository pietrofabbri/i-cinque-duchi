"""Il film prima della tappa 1-5: Guido manda Borso da Chiozzi, che pesa tutto con quattro pesi; la Macchia ha mischiato le sue carte con quelle del mago."""
B={'guido0':"Io, Guido, sono preoccupato. A Pomposa la gente si ammala, è colpa della palude.",'borso0':"Chi se ne intende, di acque?",
'guido1':"Un ingegnere. Però tutti lo chiamano mago.",
'borso1':"Vai avanti tu.",'paggio0':"Perché io?",'borso2':"Perché ci vedi meglio.",
'chiozzi0':"Chi è? Sono Chiozzi, e sto lavorando!",
'paggio1':"Solo quattro pesi?",'chiozzi1':"Uno, due, quattro, otto. Bastano.",'borso3':"E per fare cinque?",'chiozzi2':"Quattro più uno.",
'chiozzi3':"Le mie carte! Sono finite in mezzo a quelle del mago.",'borso4':"Come si riconoscono?",
'chiozzi4':"Uno, se il peso c'è. Zero, se non c'è.",'borso5':"Allora questa quanto fa?"}
F,V,R='fantasia','vero','racconta'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('saluto',0,[v('guido0',.7),v('borso0',.8),v('guido1',.7)]),
('palude',0,[(None,V,"Nei secoli seguenti l'abbazia si svuotò, anche per la malaria.",.4)]),
('pagina',4.0,[]),
('vicolo',0,[(None,V,'Il vicolo del Chiozzino, fra via Ripagrande e via Piangipane.',.5),v('borso1',.6),v('paggio0',.8),v('borso2',.8)]),
('porta',0,[v('chiozzi0',1.2)]),
('chi',0,[(None,V,'Bartolomeo Chiozzi, ingegnere delle acque. Nacque a Mantova nel 1671.',.4)]),
('ombra',0,[(None,R,'Si racconta che avesse un patto con il diavolo e un servo, Magrino.',.4)]),
('pesi',0,[v('paggio1',.6),v('chiozzi1',.7)]),
('cinque',0,[v('borso3',.5),v('chiozzi2',.8)]),
('carte',0,[v('chiozzi3',1.6),v('borso4',.7)]),
('cifre',7.0,[v('chiozzi4',.5)]),
('quanto',4.6,[v('borso5',.9)]),
('titolo',4.2,[])]
