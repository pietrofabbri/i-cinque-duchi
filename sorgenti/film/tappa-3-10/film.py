"""Anno 3, film prima della tappa 3-10, prova di corte: Alfonso mette in fila i cannoni.
Vero: Alfonso I fondeva cannoni e aveva un'artiglieria famosa in tutta Europa; con dodici pezzi l'ordinamento per selezione fa 66 confronti e al massimo 11 scambi.
Nostro: le battute, il numero dei cannoni."""
B={'alfonso0':"Nessuna cassa, oggi. Parto!",
'lucrezia0':"No. Oggi spieghi tu.",
'alfonso1':"Ho dodici cannoni da mettere in fila, dal più leggero al più pesante.",
'alfonso2':"Guardare costa poco. Spostare un cannone costa una mattina intera.",
'alfonso3':"Allora cerco il più leggero e lo porto in testa. Poi ricomincio con gli altri.",
'lucrezia1':"Quanti spostamenti?",
'alfonso4':"Undici, al massimo.",
'alfonso5':"Domani viene Ariosto. Le sue storie si fermano sempre sul più"}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('alfonso0',.8),v('lucrezia0',.7)]),
('fonderia',0,[v('alfonso1',.8),(None,V,"L'artiglieria di Alfonso Primo era famosa in tutta Europa.",.4)]),
('costa',0,[v('alfonso2',.6)]),
('fila',0,[v('alfonso3',.8),(None,V,"Si chiama ordinamento per selezione. Fa tanti confronti, ma pochi spostamenti.",.6)]),
('quanti',0,[v('lucrezia1',.5),v('alfonso4',.6)]),
('missione',0,[v('alfonso5',.5)]),
('titolo',4.4,[])]
