"""Anno 4, film prima della tappa 4-20: i censori a Ferrara (progettare uno schema).
Vero: il primo censimento del Regno d'Italia e' riferito alla notte fra il 31 dicembre 1861 e il primo gennaio 1862.
Nostro: i due rilevatori, Teresa, le battute."""
B={'ercole0':"Nessuno bussa a casa mia.",
'censore0':"Noi bussiamo a tutti. Compili il foglio.",
'censore1':"Noi, i censori, facciamo ogni strada di Ferrara. Le domande sono già stampate.",
'censore2':"Teresa cuce, zappa l'orto e vende le uova. Ma la casella del mestiere è una sola.",
'renata0':"E chi non ha una casa?",
'censore3':"Non ha una porta. Dove bussiamo?",
'ercole1':"Posto numero venti. Il foglio va ridisegnato.",
'lettore0':"C'è una regina. Vuole tutto in fila."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('censore0',.6)]),
('strada',0,[(None,V,"L'Italia è unita da pochi mesi. Nella notte del 31 dicembre 1861 si contano tutti.",.7),v('censore1',.5)]),
('foglio',0,[v('censore2',.9),(None,V,"Chi disegna le caselle decide che cosa si vedrà. Quel disegno si chiama schema.",.7)]),
('fuori',0,[v('renata0',.6),v('censore3',.7),(None,V,"Chi non entra nelle caselle rischia di sparire dal conto.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
