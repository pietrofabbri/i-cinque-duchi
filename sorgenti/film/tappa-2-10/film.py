"""Anno 2, film prima della tappa 2-10: Cornelia. Un elenco si legge in ordine; l'indice dice a che punto sei.
Cornelia Nepote riporta due pezzi di una lettera di Cornelia a Gaio, forse autentici: lei gli chiede di non candidarsi a tribuno della plebe, o almeno di aspettare che lei non ci sia piu'. Gaio fu tribuno nel 123 a.C. Le tre lettere del film sono una parafrasi ridotta. Index in latino: chi indica, e anche il dito."""
B={'cornelia0':"Ho scritto a mio figlio Gaio. Le lettere si sono mescolate.",
'lettore0':"Allora aspetta. Non candidarti. Lo fai lo stesso?",'ercoleprimo0':"Qui non si capisce proprio niente.",
'isabella0':"Seguiamo i numeri con il dito.",'lettore1':"Non candidarti. Lo fai lo stesso? Allora aspetta.",
'ercoleprimo1':"E Gaio ha aspettato?",'cornelia1':"No. Si è candidato subito.",
'cornelia2':"Andate a Elea, da Zenone. Lì ogni strada si divide in due."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('casa',0,[(None,V,"Roma, più di duemila anni fa. Cornelia è la madre di Tiberio e Gaio Gracco, due politici famosi.",.7),v('cornelia0',.5)]),
('mescolate',0,[v('lettore0',1.2),v('ercoleprimo0',.4)]),
('ordine',0,[v('isabella0',.4),v('lettore1',.9)]),
('indice',0,[(None,V,"Anche un programma legge un elenco in ordine. L'indice, come il dito, dice a che punto è arrivato.",.4)]),
('figli',0,[v('ercoleprimo1',.5),v('cornelia1',.6)]),
('missione',0,[v('cornelia2',.6)]),
('titolo',4.4,[])]
