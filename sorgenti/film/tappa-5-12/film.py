"""Anno 5, film prima della tappa 5-12: Jorge Luis Borges (automi a stati finiti).
Vero: nel racconto «La biblioteca di Babele» (1941) ci sono tutti i libri possibili, in gallerie a sei lati; Borges diresse la Biblioteca Nazionale di Buenos Aires dal 1955, quando ormai quasi non vedeva. Il verso e' di Ariosto, Orlando furioso, canto XI, ottava 4.
Nostro: la parola d'ordine, le battute, l'automa a cinque caselle, che e' il ponte verso l'informatica: Borges non parlo' di automi."""
B={'paggio0':"Di notte entra solo chi sa la parola: nave. Ma c'è chi la grida lunga.",
'lettore0':"«Con questo fe' gl'incanti uscire in ciancia»",
'borges0':"Nella mia biblioteca ci sono tutti i libri possibili. Quasi nessuno ha senso.",
'borges1':"Per riconoscere una parola, leggi una lettera alla volta. Ricorda solo in che casella sei.",
'paggio1':"Naaaaave! Passa.",
'paggio2':"Nve. Non passa.",
'leonora0':"Cinque caselle bastano per infinite grida. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('guardia',0,[v('paggio0',.6)]),
('legge',0,[v('lettore0',.6),(None,V,"Un anello magico, e gli incantesimi svaniscono.",.6)]),
('galleria',0,[(None,V,"Jorge Luis Borges, scrittore argentino. Diresse una grande biblioteca quando quasi non vedeva più.",.7),v('borges0',.5)]),
('caselle',0,[v('borges1',.6),v('paggio1',.6),v('paggio2',.6)]),
('firma',0,[v('leonora0',.6)]),
('titolo',4.4,[])]

TENERE={'paggio1':4,'paggio2':2}   # la 4 e' la prova 1 con la «a» allungata da allunga.py; nella 2 la parola senza «a» si sente
