"""Il film prima della tappa 1-23: Brasavola, la pianta sbagliata, gli indirizzi della memoria."""
B={'paggio0':"Lettore, quale pianta serve per la tosse?",'lettore0':"Serve questa qui.",
'borso0':"Che cos'hai mangiato?",
'brasavola0':"Quella pianta è velenosa. L'ho curato, adesso sta meglio.",
'borso1':"Perché non hai detto che non lo sapevi?",'lettore1':"Mi avete ordinato di rispondere sempre.",
'brasavola1':"Una cosa va controllata, anche quando è scritta bene.",
'brasavola2':"Portate queste medicine a Tancredi Mosti, per i suoi feriti.",'brasavola3':"Controllate le etichette, una per una."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('orto',0,[(None,V,"Antonio Musa Brasavola, medico di Ferrara, nel 1536 pubblica un libro sulle piante che curano.",.8),v('paggio0',.5),v('lettore0',.6)]),
('male',0,[v('borso0',1.9)]),
('letto',0,[v('brasavola0',.7),v('borso1',.7),v('lettore1',.7)]),
('indirizzi',12.0,[(None,V,"Nella memoria ogni casella ha un numero, l'indirizzo. Quello che non serve si cancella e il posto torna libero.",.8)]),
('regola',0,[v('brasavola1',.6)]),
('missione',0,[v('brasavola2',.6),v('brasavola3',.5)]),
('titolo',4.2,[])]
