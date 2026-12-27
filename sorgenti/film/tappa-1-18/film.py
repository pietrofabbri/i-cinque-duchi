"""Il film prima della tappa 1-18: Tasso dietro la grata, le lettere non lette, l'occhio e la voce del Lettore, la prima parola inventata."""
B={'alfonsoii0':"Io, Alfonso II, non faccio entrare nessuno.",
'tasso0':"La parola è pietose. E queste lettere sono per il duca.",
'borso0':"Avete letto quelle di prima?",'alfonsoii1':"Non ne ho avuto il tempo.",
'paggio0':"Un occhio per leggere. Una voce per parlare.",
'lettore0':"Che 'l gran sepolcro ritrovò di Cristo.",'paggio1':"Lì non c'era scritto così.",
'alfonsoii2':"Non ho figli. Chi comanderà dopo di me?",'alfonsoii3':"In una piazza c'è una colonna. Andate a vedere chi c'è sopra."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[(None,V,"Torquato Tasso restò chiuso all'ospedale di Sant'Anna dal 1579 al 1586.",.7),v('alfonsoii0',.5)]),
('grata',0,[v('tasso0',.7)]),
('lettere',0,[v('borso0',.5),v('alfonsoii1',.5)]),
('monta',0,[v('paggio0',.6)]),
('bus',0,[(None,V,'Tastiera, schermo e stampante si chiamano periferiche. I dati viaggiano su una strada comune, il bus.',1.0)]),
('bagnata',0,[v('lettore0',1.0),v('paggio1',.7)]),
('missione',0,[v('alfonsoii2',.4),v('alfonsoii3',.5)]),
('titolo',4.2,[])]
