"""Anno 5, film prima della tappa 5-1: Enrico Fermi (errori e stime).
Vero: il terremoto del novembre 1570, le tende della corte, piu' di duemila scosse fino al 1574; Fermi lavoro' alla bomba atomica e chiedeva agli studenti stime come questa. Il verso e' di Ariosto, Orlando furioso, canto I, ottava 32.
Nostro: la nave, il libro dei forse, le battute; i numeri di Chicago sono arrotondati, il conto delle scosse di quella notte e' inventato."""
B={'alfonsoii0':"La parete è venuta giù. E la nave non ha un graffio.",
'alfonsoii1':"Quante scosse avremo, stanotte? Voglio il numero giusto.",
'lettore0':"«Ferma, Baiardo mio, deh, ferma il piede!»",
'fermi0':"Il numero giusto non ce l'ho. Uno abbastanza vicino, sì.",
'fermi1':"Quanti accordatori di pianoforte ci sono, a Chicago?",
'fermi2':"Conto le persone, i pianoforti, le giornate di lavoro.",
'fermi3':"Cinquanta. Forse trenta, forse ottanta. Cinquemila no.",
'leonora0':"Stanotte dodici scosse, più o meno quattro. Firmo.",
'paggio0':"Quindici! Le ho contate coi fagioli.",
'leonora1':"Ho sbagliato di tre. Ci stava."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('nave',0,[(None,V,"Ferrara, novembre 1570. Dopo il terremoto il duca dorme in tenda.",.9),v('alfonsoii0',.4)]),
('duca',0,[v('alfonsoii1',.6)]),
('legge',0,[v('lettore0',.6),(None,V,"Questo verso è di Ariosto: Rinaldo grida al cavallo, che non si ferma.",.7)]),
('aula',0,[v('fermi0',.8),(None,V,"Enrico Fermi, fisico. Lavorò anche alla bomba atomica.",.6)]),
('piano',0,[v('fermi1',.6)]),
('conto',0,[v('fermi2',.8),v('fermi3',.7)]),
('riga',0,[v('leonora0',.7)]),
('mattina',0,[v('paggio0',.8),v('leonora1',.4)]),
('titolo',4.4,[])]
