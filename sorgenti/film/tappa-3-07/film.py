"""Anno 3, film prima della tappa 3-7: Belisario e il conto dei passi.
Vero: nel 540 Belisario entra a Ravenna senza battaglia, dopo aver finto di accettare la corona offerta dai Goti (Procopio); Procopio scrive le Guerre e, a parte, la Storia segreta; i saluti fra n persone sono n(n-1)/2: 4 -> 6, 8 -> 28, 1000 -> 499.500.
Nostro: le battute e i saluti dei soldati."""
B={'alfonso0':"Stavolta esco dalla finestra.",
'lettore0':"Cassa numero quattordici.",
'lucrezia0':"Un elmo ammaccato.",
'belisario0':"Io, Belisario, sono entrato a Ravenna senza combattere.",
'belisario1':"Ogni soldato saluta tutti gli altri. Conta i saluti.",
'lettore1':"Quattro soldati, sei saluti.",
'lettore2':"Otto soldati, ventotto saluti.",
'alfonso1':"E con mille soldati?",
'lettore3':"Quasi mezzo milione di saluti.",
'lucrezia1':"Chi ha scritto questa storia?",
'belisario2':"La prossima cassa viene da Castel del Monte. C'è una scatola dentro una scatola."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('finestra',0,[v('alfonso0',.8),v('lettore0',1.4),v('lucrezia0',.8)]),
('mura',0,[v('belisario0',.9),(None,V,"Nel 540 i Goti gli offrono una corona. Lui finge di accettarla, e loro aprono la porta.",.4)]),
('saluti',0,[v('belisario1',.5),v('lettore1',1.0),v('lettore2',1.6),(None,V,"I soldati raddoppiano. Il lavoro diventa più di quattro volte tanto.",.5)]),
('mille',0,[v('alfonso1',.5),v('lettore3',.9)]),
('libri',0,[v('lucrezia1',.5),(None,V,"Il suo segretario Procopio. Scrisse le guerre in un libro per tutti, e i segreti in un altro.",.5)]),
('missione',0,[v('belisario2',.5)]),
('titolo',4.4,[])]
