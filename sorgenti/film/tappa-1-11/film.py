"""Il film prima della tappa 1-11: i quadratini vuoti non li ha fatti la Macchia. La tabella del teatro non ha le lettere accentate del francese."""
B={'ercole0':"Io, Ercole, non ho scritto niente. La lettera è di mia moglie Renata.",
'borso0':"È stata la Macchia! Prendetela!",
'renata0':"Io scrivo in francese. Mi servono gli accenti.",'paggio0':"La tabella del teatro non li ha.",
'borso1':"Allora non sei stata tu.",'borso2':"Ecco. Scusa.",
'ercole1':"In questa casa si accusa in fretta. Lo so bene.",
'ercole2':"Rosso, verde e blu. Sono i colori di Casa Romei.",'ercole3':"Riportateli là."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('sala',0,[(None,V,'Ercole II sposò Renata di Francia nel 1528.',.6),v('ercole0',.5)]),
('accusa',0,[v('borso0',.5)]),
('insegue',3.6,[]),
('accenti',0,[v('renata0',.5),v('paggio0',.7)]),
('unicode',0,[(None,V,'Unicode è una tabella sola per tutte le scritture del mondo.',2.2)]),
('scuse',0,[v('borso1',.8),v('borso2',1.1)]),
('ammette',0,[v('ercole1',.5),(None,V,'Nel 1554 Ercole fece chiudere Renata nel Castello per le sue idee religiose.',.5)]),
('gocce',0,[v('ercole2',.9),v('ercole3',.4)]),
('titolo',4.2,[])]
