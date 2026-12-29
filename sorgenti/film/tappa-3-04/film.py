"""Anno 3, film prima della tappa 3-4: Solone e l'ordinamento per selezione.
Vero: Solone divide gli ateniesi in classi secondo il raccolto (in medimni: piu' di 500, 300, 200, meno); le leggi erano scritte su assi di legno che giravano; il nome dell'algoritmo.
Nostro: le battute, i quattro sacchi, il luogo. L'anno e' discusso (594 o 591 a.C.): nel film si dice «quasi seicento anni prima di Cristo»."""
B={'alfonso0':"Il cavallo è sellato. Ciao.",
'lettore0':"Cassa numero diciannove.",
'lucrezia0':"Quattro sacchi di grano.",
'solone0':"Io, Solone, ho diviso gli ateniesi in quattro classi. Conta quanto raccogli.",
'lettore1':"Cerco il sacco più grande e lo metto davanti. Poi ricomincio con quelli rimasti.",
'alfonso1':"Come i cannoni. Prima quelli grossi.",
'lucrezia1':"E chi raccoglie poco resta in fondo.",
'solone1':"Metterli in fila è facile. Difficile è scegliere che cosa pesare.",
'solone2':"La prossima cassa viene ancora da Atene. Pericle ha una fila dove non entrano tutti."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('cavallo',0,[v('alfonso0',.8),v('lettore0',1.4),v('lucrezia0',.8)]),
('piazza',0,[(None,V,"Atene, quasi seicento anni prima di Cristo. Le leggi sono scritte su assi di legno che girano.",.7),v('solone0',.5)]),
('sacchi',0,[v('lettore1',1.0),(None,V,"Si chiama ordinamento per selezione: a ogni giro un sacco va al suo posto.",.5)]),
('fondo',0,[v('alfonso1',.6),v('lucrezia1',.6)]),
('pesare',0,[v('solone1',.6)]),
('missione',0,[v('solone2',.5)]),
('titolo',4.4,[])]
