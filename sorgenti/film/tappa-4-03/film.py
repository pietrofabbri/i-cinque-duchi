"""Anno 4, film prima della tappa 4-3: Qin Shi Huang, lo stampo e i soldati di terracotta.
Vero: nel 221 a.C. unisce i regni della Cina; pesi, monete, scrittura e larghezza dei carri diventano uguali; accanto alla sua tomba ci sono migliaia di soldati di terracotta, fatti con stampi e finiti a mano.
Nostro: la visita alla porta, le battute. I soldati veri stavano sottoterra."""
B={'qin0':"Quanto è larga questa porta?",
'ercole0':"Due passi.",
'qin1':"Due passi di chi?",
'qin2':"Io, Qin Shi Huang, ho dato a tutti la stessa misura. Stesso peso, stessa moneta, stessi carri.",
'qin3':"Lo stampo è uno solo. Da qui escono tutti i miei soldati.",
'renata0':"Però hanno tutti una faccia diversa.",
'qin4':"Le facce le hanno finite a mano.",
'ercole1':"Due passi miei, allora. E questo va al posto numero tre.",
'lettore0':"C'è una regina che ha una barba finta."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('qin0',.9),v('ercole0',.5),v('qin1',.7)]),
('xian',0,[v('qin2',.7),(None,V,"Nel 221 a.C. unisce i regni della Cina. Pesi, monete e scrittura diventano uguali per tutti.",.4)]),
('stampo',0,[v('qin3',.7),(None,V,"Lo stampo si chiama classe. Quello che ne esce si chiama oggetto.",.6)]),
('facce',0,[v('renata0',.8),v('qin4',.6),(None,V,"Vicino alla sua tomba ci sono migliaia di soldati di terracotta.",.4)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
