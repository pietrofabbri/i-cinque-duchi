"""Il film prima della tappa 1-26: Giulio Natta, il numero coperto, celle e formule."""
B={'natta0':"Il totale è sbagliato, e la Macchia mi ha coperto un numero.",
'natta1':"Rifaccio la somma senza quel numero. Adesso torna.",'natta2':"L'unico sbagliato era quello. Lo aveva scritto il Lettore.",
'paggio0':"Allora la Macchia ci sta aiutando!",'borso0':"Il registro lo lascio aperto.",
'natta3':"Una prova sola non basta. Rifatela con numeri che non siano i miei.",'natta4':"Teodoro Bonati ha misurato le piene del Po. Lo trovate alla Certosa."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[(None,V,"Nel 1938 il chimico Giulio Natta lavora al primo impianto italiano di gomma sintetica, a Ferrara.",.8),v('natta0',.5)]),
('tabella',0,[v('natta1',1.6),v('natta2',.9)]),
('aiuto',0,[v('paggio0',.6),v('borso0',.7)]),
('formula',12.5,[(None,V,"In una cella si scrive un numero o una formula. Se cambia un numero, la formula rifà il conto da sola.",.8)]),
('missione',0,[v('natta3',.6),v('natta4',.6)]),
('titolo',4.2,[])]
