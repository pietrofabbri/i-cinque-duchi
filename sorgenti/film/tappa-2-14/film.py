"""Anno 2, film prima della tappa 2-14: Dante a Firenze. Un ciclo dentro un altro ciclo: per ogni cerchio, tutti i suoi gironi.
Inferno XII, 110-112: Obizzo d'Este e' fra i tiranni, nel primo girone del settimo cerchio. Il settimo cerchio e' diviso in tre gironi. Obizzo II e' l'antenato del film 7 del primo anno."""
B={'ercoleprimo0':"Nel tuo Inferno c'è qualcuno della mia famiglia?",
'dante0':"Obizzo d'Este. Settimo cerchio, primo girone.",
'lettore0':"Cerco. Cerchio uno, due, tre, quattro, cinque, sei, sette.",'isabella0':"Adesso i gironi, lì dentro.",'lettore1':"Girone uno. Trovato!",
'ercoleprimo1':"Toglilo subito.",'dante1':"Troppo tardi. È già scritto.",
'dante2':"Andate a Palermo, da Federico. Misura i suoi falchi, uno per uno."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('piazza',0,[(None,V,"Firenze. In questo battistero fu battezzato Dante. Il suo Inferno ha nove cerchi.",.7),v('ercoleprimo0',.5),v('dante0',.6)]),
('cerchi',0,[v('lettore0',.7),v('isabella0',.6),v('lettore1',.7)]),
('ciclo',0,[(None,V,"Due cicli, uno dentro l'altro: per ogni cerchio si guardano tutti i suoi gironi.",.5)]),
('famiglia',0,[v('ercoleprimo1',.5),v('dante1',.6),(None,V,"Dante mise Obizzo tra i tiranni, nel canto dodicesimo.",.4)]),
('missione',0,[v('dante2',.6)]),
('titolo',4.4,[])]
