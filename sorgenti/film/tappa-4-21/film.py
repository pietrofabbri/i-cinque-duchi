"""Anno 4, film prima della tappa 4-21: Isabella di Castiglia (dal disegno alle tabelle).
Vero: nel 1492 i re di Castiglia e Aragona ordinano agli ebrei di convertirsi o andarsene; nello stesso anno Ercole I d'Este, nonno di Ercole II, accoglie a Ferrara famiglie ebree cacciate dalla Spagna.
Nostro: la visita, le battute."""
B={'castiglia0':"Quanto disordine, qui dentro.",
'ercole0':"Tu come faresti?",
'castiglia1':"Io, Isabella di Castiglia, voglio il mio regno in fila. Righe e colonne.",
'castiglia2':"Ogni riquadro diventa una tabella. La linea in mezzo diventa una colonna in più.",
'renata0':"Hai cancellato delle righe.",
'castiglia3':"Ho firmato un ordine. Sono partiti.",
'ercole1':"Mio nonno ha aperto la porta.",
'ercole2':"Posto numero ventuno. Scrivo anche chi è stato cacciato.",
'lettore0':"C'è un re. Ripete sempre la stessa frase."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('castiglia0',.8),v('ercole0',.5)]),
('segovia',0,[v('castiglia1',.8),(None,V,"Segovia, fine del Quattrocento. In questa città Isabella è diventata regina.",.5)]),
('tabelle',0,[v('castiglia2',.9),(None,V,"Così il disegno di un archivio diventa un archivio vero, pronto da riempire.",.6)]),
('righe',0,[v('renata0',.6),v('castiglia3',.6),(None,V,"1492. Gli ebrei di Spagna devono cambiare fede o andarsene.",.5)]),
('nonno',0,[v('ercole1',.7),(None,V,"Nel 1492 Ercole I accoglie a Ferrara famiglie di ebrei cacciate dalla Spagna.",.4)]),
('posto',0,[v('ercole2',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
