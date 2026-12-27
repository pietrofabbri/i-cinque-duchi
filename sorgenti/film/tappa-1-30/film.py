"""Il film prima della tappa 1-30: San Cristoforo. La pagina di Borso, gli amici, la lettera a Cossa, il paggio senza nome, il colore, Schifanoia."""
B={'borso0':"Qui c'è la mia pagina. Il Lettore ci ha messo solo complimenti.",
'borso1':"E la Macchia copre tutto, anche le cose vere. Da dove comincio?",
'marfisa0':"Da quello che sappiamo noi. Siamo venuti ad aiutarti.",
'borso2':"Cossa, avevi ragione tu. Ti chiedo scusa.",
'paggio0':"La Macchia è tornata nel calamaio!",
'borso3':"Lettore, se non sai una cosa, dillo. Come si chiama il paggio?",'lettore0':"Non lo so.",
'borso4':"Un paggio di corte. Il nome non lo conosciamo. Senza di lui questo libro sarebbe bianco.",
'paggio1':"Guarda, torna il colore!",'paggio2':"Io resto qui. Sono a casa.",
'ercoleprimo0':"Il prossimo viaggio tocca a me.",'borso5':"Leggi le lettere fino in fondo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('fuori',6.2,[(None,V,"La chiesa di San Cristoforo comincia nel 1498. Borso è morto da ventisette anni.",.7)]),
('pagina',0,[v('borso0',.7),v('borso1',.6)]),
('amici',0,[v('marfisa0',2.2)]),
('scrive',9.5,[(None,V,"Di Borso restano una Bibbia dipinta, un salone, un monastero e la lettera di Cossa.",.7)]),
('scusa',0,[v('borso2',.6)]),
('calamaio',0,[v('paggio0',2.0)]),
('ordine',0,[v('borso3',.5),v('lettore0',1.6)]),
('riga',0,[v('borso4',.6)]),
('colore',7.5,[v('paggio1',.9)]),
('aprile',0,[(None,V,"Nella scena di aprile Cossa ha dipinto un giovane con un falco, seduto sul bordo.",.7),v('paggio2',.6)]),
('ercole',0,[v('ercoleprimo0',.7),v('borso5',.6)]),
('titolo',4.4,[])]
