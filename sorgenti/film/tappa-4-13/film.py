"""Anno 4, film prima della tappa 4-13: Ipazia e le formule scritte bene (grammatiche).
Vero: insegna matematica e filosofia ad Alessandria; commenta opere di altri; muore uccisa da una folla nel 415; quasi nulla di suo si puo' leggere con certezza; restano lettere del suo allievo Sinesio.
Nostro: la visita, le battute, gli esempi."""
B={'ercole0':"I segni ci sono tutti. Perché non torna?",
'ipazia0':"Sono in disordine.",
'ipazia1':"Io, Ipazia, insegno matematica. Correggo i libri degli altri, riga per riga.",
'ipazia2':"Numero, segno, numero. E ogni parentesi aperta si chiude.",
'renata0':"Dei tuoi libri che cosa resta?",
'ipazia3':"Quasi niente. Raccontano solo come sono morta.",
'ercole1':"Qui scriviamo che cosa insegnavi. Posto numero tredici.",
'lettore0':"C'è un imperatore. Viene da una città sull'acqua."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('ipazia0',.5)]),
('alessandria',0,[v('ipazia1',.8),(None,V,"Intorno all'anno 400 insegna ad Alessandria. I suoi allievi vengono da lontano.",.4)]),
('formula',0,[v('ipazia2',.9),(None,V,"L'insieme di queste regole si chiama grammatica. Ce l'ha ogni linguaggio di programmazione.",.7)]),
('resta',0,[v('renata0',.6),v('ipazia3',.8),(None,V,"Nel 415 fu uccisa da una folla. Ci restano le lettere di un suo allievo.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
