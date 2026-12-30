"""Anno 4, film prima della tappa 4-24: Zheng He (creare e modificare una tabella).
Vero: dal 1405 al 1433 sette viaggi per ordine degli imperatori Ming; una giraffa arriva a corte come dono; molti documenti dei viaggi sono perduti.
Nostro: la visita, le battute, la tabella."""
B={'ercole0':"Quante navi hai?",
'zhenghe0':"Tante. Per questo le scrivo.",
'zhenghe1':"Io, Zheng He, non salgo a bordo se manca il registro. Una riga per ogni nave.",
'zhenghe2':"Creo la tabella: nome, uomini, carico. Al ritorno mi serve una colonna nuova: animali.",
'renata0':"E dopo l'ultimo viaggio?",
'zhenghe3':"È arrivato un ordine. Non si parte più.",
'ercole1':"Posto numero ventiquattro. Questo registro resta.",
'lettore0':"C'è un uomo. Ha cambiato cognome per restare libero."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('zhenghe0',.5)]),
('nanchino',0,[v('zhenghe1',.8),(None,V,"Nanchino, 1405. Secondo le cronache partono più di ventimila uomini.",.5)]),
('colonne',0,[v('zhenghe2',.9),(None,V,"Creare una tabella e cambiarne la forma sono due comandi diversi.",.6)]),
('ordine',0,[v('renata0',.6),v('zhenghe3',.7),(None,V,"Molti documenti dei suoi viaggi sono perduti. Qualcuno li fece sparire, forse.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
