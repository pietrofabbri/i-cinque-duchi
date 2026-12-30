"""Anno 5, film prima della tappa 5-2: Karl Popper (bisezione).
Vero: Popper da ragazzo fece l'apprendista da un falegname di Vienna; per lui un'idea scientifica deve poter essere smentita da una prova. Il verso e' di Ariosto, Orlando furioso, canto XXIII, ottava 124.
Nostro: il tubo, la crepa, le battute. La bottega e' ricostruita a fantasia; Popper vi appare con il volto di quando era anziano, perche' le fotografie sicure sono di allora."""
B={'paggio0':"L'orto è asciutto. C'è una crepa nel tubo, chissà dove.",
'alfonsoii0':"Sessantaquattro passi di tubo. Scavate tutto!",
'lettore0':"«Quel letto, quella casa, quel pastore»",
'popper0':"Ascoltate il tubo a metà. L'acqua passa? Allora la crepa è più avanti.",
'popper1':"Poi a metà della metà. Ogni prova butta via mezzo tubo.",
'popper2':"Un'idea è buona se una prova può darle torto.",
'paggio1':"Sei prove, e una buca sola.",
'leonora0':"La crepa è tra quaranta e quarantuno. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('orto',0,[v('paggio0',.6),v('alfonsoii0',.5)]),
('legge',0,[v('lettore0',.6),(None,V,"Orlando scopre che quello che credeva è falso. Gli basta una casa.",.7)]),
('bottega',0,[(None,V,"Karl Popper, filosofo. Da ragazzo fece l'apprendista falegname, a Vienna.",.7),v('popper0',.4)]),
('meta',0,[v('popper1',.6)]),
('torto',0,[v('popper2',.6)]),
('buca',0,[v('paggio1',.7),v('leonora0',.5)]),
('titolo',4.4,[])]
