"""Anno 5, film prima della tappa 5-6: una tavoletta di Babilonia (successioni e radice di due).
Vero: la tavoletta YBC 7289 (circa 1800-1600 a.C.), conservata a Yale, porta un quadrato con le diagonali e i numeri sessagesimali 1 24 51 10, cioe' 1,41421296: la radice di due e' 1,41421356. Su un chilometro lo scarto e' di poco piu' di mezzo millimetro. Il verso e' di Ariosto, Orlando furioso, canto V, ottava 23.
Nostro: la tavoletta che parla, il telo, le battute. Che fosse un compito di scuola lo pensano gli studiosi, e non e' certo."""
B={'paggio0':"Mi serve una corda da un angolo all'altro. Quanto lunga?",
'lettore0':"«che come suol tornar da la radice»",
'tavoletta0':"Io lo so. Sono di argilla, e sto in una mano.",
'tavoletta1':"Lato uno. Diagonale: uno, ventiquattro, cinquantuno, dieci.",
'tavoletta2':"Su un chilometro, sbaglio di mezzo millimetro.",
'tavoletta3':"Chi mi ha scritta? Non ha lasciato il nome.",
'leonora0':"Quattordici braccia e un decimo. Io il nome lo metto."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('corda',0,[v('paggio0',.6)]),
('legge',0,[v('lettore0',.6),(None,V,"Un albero tagliato ricresce dalla radice. Anche i numeri hanno radici.",.6)]),
('cortile',0,[v('tavoletta0',.7),(None,V,"Babilonia, quasi quattromila anni fa. Forse è il compito di uno scolaro.",.6)]),
('cifre',0,[v('tavoletta1',.6)]),
('scarto',0,[v('tavoletta2',.6),v('tavoletta3',.5)]),
('firma',0,[v('leonora0',.6)]),
('titolo',4.4,[])]
