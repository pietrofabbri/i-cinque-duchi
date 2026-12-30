"""Anno 5, film prima della tappa 5-8: Sergej Korolev (oscillazioni e orbite).
Vero: lo Sputnik parti' da Bajkonur il 4 ottobre 1957; pesava circa 84 chili, faceva un giro in circa 96 minuti e cadde dopo tre mesi, frenato dall'aria. Il nome di Korolev resto' segreto fino alla sua morte, nel 1966. Il verso e' di Ariosto, Orlando furioso, canto XXIII, ottava 16.
Nostro: la lanterna, le battute, il cavalletto. Rampa e razzo sono semplificati."""
B={'paggio0':"L'ultima scossa è finita. La lanterna dondola ancora.",
'alfonsoii0':"Quando si ferma?",
'lettore0':"«Ogni vista ne perde in un momento»",
'korolev0':"Una palla grande così, quattro antenne, ottantaquattro chili.",
'korolev1':"Cade di continuo. Ma corre tanto che la Terra le curva via da sotto.",
'korolev2':"Un giro in novantasei minuti. Dopo tre mesi, l'aria l'ha frenata.",
'leonora0':"Anche la lanterna: ogni volta un po' meno. Si ferma tra cento dondolii, più o meno venti."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('lanterna',0,[v('paggio0',.6),v('alfonsoii0',.3)]),
('legge',0,[v('lettore0',.6)]),
('rampa',0,[(None,V,"Sergej Korolëv lancia il primo satellite, nel 1957. Finché visse, il suo nome fu un segreto.",.7),v('korolev0',.5)]),
('orbita',0,[v('korolev1',.6)]),
('giri',0,[v('korolev2',.6)]),
('onda',0,[v('leonora0',.6)]),
('titolo',4.4,[])]
