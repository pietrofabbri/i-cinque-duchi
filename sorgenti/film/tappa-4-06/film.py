"""Anno 4, film prima della tappa 4-6: Gengis Khan e quello che passa ai figli (ereditarieta').
Vero: Temujin prende il titolo di Gengis Khan nel 1206; muore nel 1227 e l'impero passa ai figli e poi si divide; le conquiste uccidono moltissime persone, il numero e' discusso.
Nostro: la visita, le battute, l'elenco cavallo-arco-tenda."""
B={'lettore0':"Quattro fratelli a cavallo. Hanno la stessa sella.",
'ercole0':"Chi gliel'ha data?",
'gengis0':"Io, Gengis Khan, a tutti i miei figli ho lasciato un cavallo, un arco e una tenda.",
'gengis1':"Chi viene dopo riceve tutto questo. Poi ci aggiunge qualcosa di suo.",
'renata0':"E le città bruciate, chi le eredita?",
'gengis2':"Quelle non sono nell'elenco.",
'ercole1':"Allora ce le scrivo io. Posto numero sei.",
'lettore1':"Fuori c'è un signore con una macchina che fa i conti."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('lettore0',.8),v('ercole0',.5)]),
('steppa',0,[v('gengis0',.8),(None,V,"Nel 1206 riunisce i popoli della steppa. Nel 1227 muore e l'impero passa ai figli.",.4)]),
('albero',0,[v('gengis1',.8),(None,V,"Anche una classe può nascere da un'altra. Si chiama ereditarietà.",.6)]),
('citta',0,[v('renata0',.6),v('gengis2',.7),(None,V,"Le sue guerre uccisero moltissime persone. Quante, non si sa.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore1',1.0)]),
('titolo',4.4,[])]
