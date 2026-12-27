"""Il film prima della tappa 1-15: Borso trova la goccia sulla lettera di Cossa. Un disegno del Lettore: le cinque parti di un computer."""
B={'borso0':"Questa è casa mia. E quello dipinto sono io.",'paggio0':"Qui c'è un posto libero.",'paggio1':"Troppo comodo. Mi alzo.",
'cossa0':"Duca, questa lettera l'ho scritta io, Francesco del Cossa.",'borso1':"Ne ho letta metà. Poi mi è caduta la penna.",
'borso2':"La Macchia è nata qui. Tu lo sapevi.",'paggio2':"Gliel'ho portata io, quella lettera.",
'cossa1':"Finite di leggerla. E per costruire il Lettore, andate da Pellegrino Prisciani.",'borso3':"La leggo dopo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('casa',0,[(None,V,"Borso si fece dipingere nel Salone dei Mesi, a Schifanoia.",.7),v('borso0',.5)]),
('posto',0,[v('paggio0',1.5),v('paggio1',1.3)]),
('disegno',0,[(None,V,'Quasi tutti i computer hanno queste parti. Dati e istruzioni stanno nella stessa memoria.',2.4)]),
('lettera',0,[v('cossa0',.7),(None,V,'Il 25 marzo 1470 Cossa chiese a Borso una paga più giusta.',.5)]),
('goccia',0,[v('borso1',.6)]),
('sapevi',0,[v('borso2',1.0),v('paggio2',.9)]),
('missione',0,[v('cossa1',.5),v('borso3',.6)]),
('titolo',4.2,[])]
