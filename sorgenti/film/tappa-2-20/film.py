"""Anno 2, film prima della tappa 2-20: Augusto all'Ara Pacis. Rimettere in ordine un programma senza cambiare quello che fa: stessa domanda, stessa risposta, dentro quattro somme diventano una moltiplicazione.
4+4+4+4+4 = 5 x 4 = 20. L'Ara Pacis e' dedicata nel 9 a.C.; Senato e consoli restano, ma le decisioni importanti passano da Augusto."""
B={'augusto0':"Da fuori Roma è come prima. Dentro l'ho cambiata io.",
'ercoleprimo0':"Cinque file da quattro soldati. Quanti sono?",
'lettore0':"Sono venti soldati.",
'isabella0':"Dentro fa quattro somme. Basta una moltiplicazione.",
'ercoleprimo1':"Cinque file da quattro soldati?",
'lettore1':"Sono venti soldati.",
'ercoleprimo2':"Allora non hai cambiato niente!",
'augusto1':"Andate da Carlo Magno. Vuole contare tutto, anche le galline."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('ara',0,[(None,V,"Roma, 9 avanti Cristo. Il Senato si riunisce ancora, ma chi decide è Augusto.",.7)]),
('augusto',0,[v('augusto0',.5)]),
('prima',0,[v('ercoleprimo0',.5),v('lettore0',1.0)]),
('cambio',0,[v('isabella0',.7)]),
('dopo',0,[v('ercoleprimo1',.4),v('lettore1',.7)]),
('niente',0,[v('ercoleprimo2',.4)]),
('missione',0,[v('augusto1',.5)]),
('titolo',4.4,[])]
