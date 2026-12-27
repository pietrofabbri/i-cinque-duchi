"""Anno 2, film prima della tappa 2-17: Tiberio Gracco, 133 a.C. La legge come una funzione: entrano le terre, escono i campi; con le stesse terre esce sempre lo stesso.
Limite di 500 iugeri di terra pubblica; il resto torna allo Stato e si divide in campi da 30 iugeri (la misura di 30 e' quella piu' ripetuta dagli storici, non e' certa). 800: 300 da dividere, 10 campi. 650: 150, 5 campi. Un iugero e' circa un quarto di ettaro.
Semplificazione detta nel film: per i figli si poteva tenere di piu' (250 iugeri ciascuno, secondo Appiano)."""
B={'gracco0':"La mia legge è una macchina. Entrano le terre, escono i campi.",
'gracco1':"Cinquecento iugeri li tieni. Il resto si divide in campi da trenta.",
'lettore0':"Entra ottocento. Escono dieci campi.",
'ercoleprimo0':"Ma io sono un duca!",
'lettore1':"Entra ottocento. Escono dieci campi.",
'isabella0':"La macchina non guarda chi sei. Guarda solo quanta terra hai.",
'gracco2':"Andate da Giulio Cesare. Lì troverete un altro Ercole."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('agro',0,[(None,V,"Vicino a Roma, 133 avanti Cristo. Pochi ricchi occupano quasi tutta la terra pubblica.",.7)]),
('legge',0,[v('gracco0',.5)]),
('regola',0,[v('gracco1',.5),v('lettore0',.6)]),
('duca',0,[v('ercoleprimo0',.4)]),
('uguale',0,[v('lettore1',.5),v('isabella0',.5),(None,V,"La legge vera lasciava qualcosa in più a chi aveva figli. Quella regola qui manca.",.4)]),
('missione',0,[v('gracco2',.6)]),
('titolo',4.4,[])]
