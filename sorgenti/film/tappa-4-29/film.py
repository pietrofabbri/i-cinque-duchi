"""Anno 4, film prima della tappa 4-29: Marie Curie (di chi sono i dati).
Vero: i suoi quaderni sono in scatole di piombo; i Curie non brevettano il metodo per ricavare il radio; nel 1911 i giornali pubblicano sue lettere private; il GDPR si applica dal 2018.
Nostro: la visita, le battute. Non si racconta che cosa dicevano le lettere: e' il punto della tappa."""
B={'ercole0':"Quel quaderno lo possiamo leggere tutti?",
'curie0':"Con i guanti. È ancora radioattivo.",
'curie1':"Sono Marie Curie. Il radio l'ho studiato per anni, a mani nude.",
'curie2':"Le misure sono per tutti. Anche il metodo per ricavare il radio. Le mie lettere, no.",
'renata0':"E chi decide che cosa si pubblica?",
'curie3':"Sulla mia vita, decido io.",
'ercole1':"Posto numero ventinove. Dentro le misure, fuori le lettere.",
'lettore0':"Resta un posto solo. Alla porta non c'è nessuno."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('curie0',.4)]),
('laboratorio',0,[v('curie1',.8),(None,V,"Parigi. I suoi quaderni si conservano in scatole di piombo.",.5)]),
('cassetti',0,[v('curie2',.9),(None,V,"Nel 1911 i giornali stamparono le sue lettere private senza chiederle niente.",.6)]),
('chi',0,[v('renata0',.6),v('curie3',.6),(None,V,"Oggi in Europa i dati di una persona sono protetti da una legge, il GDPR.",.6)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
