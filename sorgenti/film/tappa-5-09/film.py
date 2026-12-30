"""Anno 5, film prima della tappa 5-9: John Snow (epidemie).
Vero: Londra, Soho, estate 1854; Snow segno' i morti di colera casa per casa e li trovo' intorno alla pompa di Broad Street; tra gli operai della fabbrica di birra vicina nessuno mori'. La maniglia fu tolta quando i casi stavano gia' calando. Il verso e' di Ariosto, Orlando furioso, canto XXIII, ottava 40.
Nostro: il pozzo del campo, le battute, la piantina, che e' semplificata e non riporta i numeri veri."""
B={'alfonsoii0':"In tanti hanno il mal di pancia. Sarà l'aria cattiva?",
'paggio0':"Chi sta male ha bevuto al pozzo di sotto.",
'lettore0':"«Per l'orme che di fresco eran scolpite»",
'snow0':"Ho segnato ogni morto sulla pianta, casa per casa.",
'snow1':"In mezzo c'è una pompa.",
'snow2':"Nella fabbrica di birra lì accanto non è morto nessuno. Bevevano birra.",
'leonora0':"Chiudete il pozzo di sotto. Poi contiamo ancora."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('campo',0,[v('alfonsoii0',.6),v('paggio0',.4)]),
('legge',0,[v('lettore0',.6),(None,V,"Un cavaliere segue le orme ancora fresche, per capire chi è passato.",.6)]),
('strada',0,[(None,V,"John Snow, medico. Londra, 1854: c'è il colera.",.7),v('snow0',.4)]),
('pianta',0,[v('snow1',.9),v('snow2',.6)]),
('maniglia',0,[(None,V,"Tolsero la maniglia della pompa. L'epidemia, però, stava già calando.",.9)]),
('pozzo',0,[v('leonora0',.6)]),
('titolo',4.4,[])]
