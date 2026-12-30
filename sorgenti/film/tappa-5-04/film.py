"""Anno 5, film prima della tappa 5-4: la lastra di Vera Rubin (area sotto una curva).
Vero: negli anni Settanta Vera Rubin e Kent Ford misurarono, dagli osservatori dell'Arizona, la velocita' delle stelle nelle galassie: lontano dal centro non rallentano come ci si aspettava. Che cosa pesi li' non e' ancora noto. Il verso e' di Ariosto, Orlando furioso, canto XXXIV, ottava 49.
Nostro: la lastra che parla, il rubinetto, i secchi, le battute. Vera Rubin (morta nel 2016) non e' in scena: la nomina il cartello."""
B={'paggio0':"Quanta acqua è uscita stanotte? Prima correva, poi meno.",
'leonora0':"Ho una misura ogni ora. E in mezzo?",
'lettore0':"«Zafir, rubini, oro, topazi e perle»",
'lastra0':"Sono una lastra di vetro. Ho raccolto per ore la luce di una galassia.",
'lastra1':"Le stelle lontane dal centro dovevano andare più piano. Non lo fanno.",
'lastra2':"Lì c'è qualcosa che pesa e non si vede. Che cos'è? Non si sa ancora.",
'leonora1':"Io taglio la notte a strisce, una per ora. Poi sommo.",
'leonora2':"Centoventi secchi, più o meno dieci. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('acqua',0,[v('paggio0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6),(None,V,"Astolfo cammina sulla cima di un monte altissimo, vicino alla Luna.",.6)]),
('cupola',0,[(None,V,"Arizona, anni Settanta. Vera Rubin e Kent Ford misurano come girano le galassie.",.7),v('lastra0',.4)]),
('curva',0,[v('lastra1',.6)]),
('buio',0,[v('lastra2',.6)]),
('strisce',0,[v('leonora1',.6),v('leonora2',.6)]),
('titolo',4.4,[])]
