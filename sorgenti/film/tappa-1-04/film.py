"""Il film prima della tappa 1-4: Salinguerra affida una canzone a Borso; Guido la legge, ma la Macchia sposta le note."""
B={'salinguerra0':"Devo uscire a trattare.",'borso0':"E se è una trappola?",'salinguerra1':"Può darsi. Ma vado lo stesso.",
'salinguerra2':"La mia gente ha una canzone. Nessuno la canta più giusta.",'salinguerra3':"C'è un monaco, si chiama Guido. Portala a lui.",
'paggio0':"Ma Guido sta duecento anni più indietro!",'guido0':"Fatemi vedere.",'paggio1':"La Macchia! Sta spostando le note!",
'guido1':"Adesso suona così.",'paggio2':"No! Io la so a memoria, e non è così.",
'guido2':"Le note ci sono tutte. Hanno solo cambiato riga.",'guido3':"Se la nota sale, il suono sale. Se scende, scende.",
'borso1':"Quindi conta il posto.",'guido4':"Sì. La rimettiamo a posto?",'borso2':"Da dove comincio?"}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('strada',0,[v('salinguerra0',.9),v('borso0',1.0),v('salinguerra1',1.1)]),
('canzone',0,[v('salinguerra2',.5),v('salinguerra3',.9)]),
('parte',0,[(None,V,'Nel 1240 Salinguerra uscì davvero a trattare. Lo fecero prigioniero.',.4)]),
('indietro',0,[v('paggio0',.5)]),
('pagina',4.4,[]),
('chiostro',0,[(None,V,'Il chiostro di San Romano. Oggi è il Museo della Cattedrale.',.5),(None,V,'Guido insegnava canto a Pomposa, verso il 1020.',.3)]),
('foglio',0,[v('guido0',.9)]),
('macchia',7.6,[v('paggio1',2.0)]),
('storta',7.2,[v('guido1',.4)]),
('memoria',8.0,[v('paggio2',.4)]),
('riga',0,[v('guido2',.5)]),
('sale',7.0,[v('guido3',.5)]),
('anni',0,[(None,V,'Prima per imparare i canti servivano anche dieci anni.',.3),(None,V,'Guido scrisse che con il suo metodo ne bastavano uno o due.',.3)]),
('posto',0,[v('borso1',.4),v('guido4',1.0),v('borso2',1.2)]),
('titolo',4.2,[])]

TENERE={'guido4':1}  # prova scelta a mano: e' una domanda, il tono deve salire
