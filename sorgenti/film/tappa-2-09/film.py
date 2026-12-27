"""Anno 2, film prima della tappa 2-9: Cicerone. Le variabili: una casella con un nome; un nome quasi giusto e' un'altra casella.
Attico: l'amico a cui Cicerone scrisse le lettere raccolte in 16 libri. Attio: nome romano vero (Publio Attio Varo visse in quegli anni), la consegna sbagliata e' inventata. Cicerone dice di aver letto le lettere di Cornelia nel Brutus (211)."""
B={'cicerone0':"Ho scritto al mio amico Attico. Non risponde.",'ercoleprimo0':"Lettore, dov'è la lettera?",
'lettore0':"Nella casella di Attio.",'isabella0':"Attio? Manca una C!",
'cicerone1':"Quindi Attio legge la mia posta!",'ercoleprimo1':"E forse gli piace.",
'cicerone2':"Andate da Cornelia. Ho letto le sue lettere: vanno prese in ordine."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('foro',0,[(None,V,"Roma, più di duemila anni fa. Di Cicerone ci restano centinaia di lettere, molte all'amico Attico.",.7),v('cicerone0',.5),v('ercoleprimo0',.4)]),
('caselle',0,[v('lettore0',1.8),v('isabella0',.6)]),
('nomi',0,[(None,V,"In un programma, una variabile è come una casella con un nome. Un nome quasi giusto è un'altra casella.",.4)]),
('posta',0,[v('cicerone1',.5),v('ercoleprimo1',.5)]),
('missione',0,[v('cicerone2',.6)]),
('titolo',4.4,[])]
