"""Anno 2, film prima della tappa 2-18: Giulio Cesare. Un nome che vale solo dentro (variabile locale) e un nome che vale dappertutto (globale).
Dentro casa «Ercole» indica il cane, fuori indica il duca. «Cesare» diventa un titolo: Kaiser e zar vengono da li'. Il cane e la casa sono inventati.
Volto: busto di Tuscolo, museo di antichita' di Torino, forse l'unico ritratto fatto in vita."""
B={'cesare0':"Ercole! Vieni qui!",
'ercoleprimo0':"Eccomi, sono qui!",
'cesare1':"Non tu. In casa mia Ercole è il cane.",
'isabella0':"Dentro casa, il nome Ercole indica il cane. Fuori, indica te.",
'cesare2':"Cesare, invece, sono io dappertutto.",
'cesare3':"A Chiusi, Porsenna vi dirà che Roma si è arresa. Qui nessuno lo ammette."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('casa',0,[(None,V,"Roma. Il volto di Cesare viene da un busto trovato a Tuscolo, forse fatto quando era vivo.",.7)]),
('chiama',0,[v('cesare0',.4),v('ercoleprimo0',.9),v('cesare1',.5)]),
('nomi',0,[v('isabella0',.5),v('cesare2',.6),(None,V,"Dal suo nome vengono due parole per dire imperatore: Kaiser in tedesco e zar in russo.",.4)]),
('missione',0,[v('cesare3',.6)]),
('titolo',4.4,[])]
