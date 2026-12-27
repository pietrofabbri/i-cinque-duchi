"""Il film prima della tappa 1-29: Antonioni, la pagina scritta bene, la colonna della fonte, il nome del paggio."""
B={'lettore0':"Ho scritto la pagina sul mago Chiozzino. Il diavolo lo aiutò.",
'borso0':"È falsa. Chiozzi io l'ho incontrato!",
'antonioni0':"E come lo dimostri a chi non c'era?",
'paggio0':"E il mio nome, dove l'hai trovato?",'lettore1':"Mi sembrava un bel nome.",'paggio1':"Allora lo cancello io.",
'antonioni1':"In questa storia manca un'inquadratura: quella su Borso.",'antonioni2':"La tua pagina è nella chiesa accanto. Scrivila tu, prima che lo faccia il Lettore."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('pagina',0,[v('lettore0',1.4),v('borso0',.5)]),
('prova',0,[v('antonioni0',.5)]),
('blowup',12.0,[(None,V,"In «Blow-Up», un film di Antonioni del 1966, un fotografo crede di vedere un delitto in una foto. Non riesce a dimostrarlo.",.8)]),
('fonte',12.0,[(None,V,"Una pagina scritta bene può essere falsa. Si guarda chi lo dice, quando lo dice e dove lo ha saputo.",.8)]),
('nome',0,[v('paggio0',.6),v('lettore1',1.6)]),
('cancella',0,[v('paggio1',.6)]),
('missione',0,[v('antonioni1',.6),v('antonioni2',.6)]),
('titolo',4.2,[])]
