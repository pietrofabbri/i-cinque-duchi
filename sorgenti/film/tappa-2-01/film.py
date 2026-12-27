"""Anno 2, film prima della tappa 2-1: Ötzi. Arriva la carta bianca, Ercole parte; un problema grande si divide; una carta tiene solo quello che serve."""
B={'ercoleprimo0':"Io, Ercole, ho ordinato una carta di tutta la penisola. Eccola.",
'isabella0':"Padre, è bianca. C'è solo Ferrara.",
'ercoleprimo1':"La carta è pronta, scrive il cartografo. Che scherzo è?",'isabella1':"La lettera continua.",'ercoleprimo2':"La leggo dopo.",
'ercoleprimo3':"Lettore, riempi la carta!",'lettore0':"Non so da dove cominciare.",
'isabella2':"È troppo grande. Facciamone un pezzo alla volta.",
'ercoleprimo4':"Di chi sono queste montagne?",'otzi0':"Di chi? Qui ci passano le capre.",
'otzi1':"Io, Ötzi, ho sessantuno segni sulla pelle.",'isabella3':"A gruppi si contano meglio.",
'isabella4':"I monti servono. Le capre no.",
'ercoleprimo5':"E qui metto un confine.",'isabella5':"La Macchia si siede sugli errori.",
'otzi2':"A Crotone c'è uno che ha un metodo per tutto. Si chiama Pitagora."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('arriva',0,[(None,V,"Ercole I diventa duca di Ferrara nel 1471. Nella penisola ci sono molti Stati diversi.",.7),v('ercoleprimo0',.5)]),
('bianca',0,[v('isabella0',.9),v('ercoleprimo1',.4,"«La carta è pronta», scrive il cartografo. Che scherzo è?"),v('isabella1',.35),v('ercoleprimo2',.25)]),
('ordine',0,[v('ercoleprimo3',.5),v('lettore0',1.2)]),
('pezzi',0,[v('isabella2',.6),(None,V,"Un problema grande si divide in problemi più piccoli.",.6)]),
('monte',0,[(None,V,"Ötzi visse sulle Alpi più di cinquemila anni fa. Il ghiaccio lo ha conservato fino al 1991.",.7),v('ercoleprimo4',.5),v('otzi0',.4)]),
('segni',0,[v('otzi1',.6),v('isabella3',1.6),(None,V,"Gli studiosi hanno contato 61 segni, in 19 gruppi.",.4)]),
('capre',0,[v('isabella4',1.0),(None,V,"Una carta tiene quello che serve e lascia fuori il resto. Questo si chiama astrazione.",.5)]),
('confine',0,[v('ercoleprimo5',.4),v('isabella5',2.2)]),
('missione',0,[v('otzi2',.5)]),
('titolo',4.4,[])]
