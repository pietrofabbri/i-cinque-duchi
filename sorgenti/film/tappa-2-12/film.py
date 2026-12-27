"""Anno 2, film prima della tappa 2-12: Annibale sulle Alpi. Un numero che scende a ogni giro, e la regola per fermarsi.
Polibio (III, 56 e 60): 38.000 fanti al passaggio del Rodano, 20.000 in Italia; dice di aver letto i numeri dell'arrivo su una lastra di bronzo fatta scrivere da Annibale a capo Lacinio, vicino a Crotone. Le tre montagne con 6.000 uomini in meno ciascuna sono una semplificazione."""
B={'annibale0':"Prima dei monti avevo trentottomila soldati a piedi.",
'ercoleprimo0':"Lettore, togline seimila a ogni montagna!",
'lettore0':"Trentadue. Ventisei. Venti. Quattordici. Otto. Due. Meno quattro.",
'isabella0':"Meno quattromila soldati?",'annibale1':"Le montagne erano tre!",
'isabella1':"Gli diciamo quando fermarsi.",'lettore1':"Trentadue. Ventisei. Venti. Fine.",
'annibale2':"A Roma c'è Catone, che conta tutti. Cercate chi manca dal suo elenco."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('neve',0,[(None,V,"218 avanti Cristo. Annibale porta un esercito in Italia passando dalle Alpi, con gli elefanti.",.7),v('annibale0',.5)]),
('ordine',0,[v('ercoleprimo0',.5)]),
('scende',0,[v('lettore0',.5),v('isabella0',.6),v('annibale1',.4)]),
('ferma',0,[v('isabella1',.5),v('lettore1',.7),(None,V,"Un programma che ripete ha bisogno di una regola per fermarsi. Se manca, continua.",.5)]),
('bronzo',0,[(None,V,"Lo storico Polibio dice che ne arrivarono ventimila. Lo lesse su una lastra di bronzo scritta per Annibale.",.4)]),
('missione',0,[v('annibale2',.6)]),
('titolo',4.4,[])]
