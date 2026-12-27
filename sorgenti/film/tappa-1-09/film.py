"""Il film prima della tappa 1-9: al Teatro Comunale la Macchia ha trasformato i copioni in numeri e ogni attore li legge a modo suo. Serve una tabella sola per tutti."""
B={'foschini0':"Io, Foschini, su questa sala ho litigato per anni. Stasera si apre.",
'foschini1':"E adesso guarda i copioni!",'paggio0':"Sono tutti numeri.",
'borso0':"Combatterò per la rana!",
'borso1':"Senti come ridono. Gli piaccio!",'paggio1':"Dovevi dire Roma.",
'paggio2':"Ognuno legge con una tabella diversa.",'foschini2':"E allora usiamone una sola.",
'foschini3':"La Macchia ha guardato la tabella tutta la sera. Adesso sa leggere.",'borso2':"Anche il registro?",
'foschini4':"Anche quello. Da oggi si scrive in segreto. Chiedi a Guarino."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('sala',0,[(None,V,'Il Teatro Comunale fu inaugurato il 2 settembre 1798.',.6),v('foschini0',.5)]),
('copione',0,[v('foschini1',.4),v('paggio0',1.0)]),
('palco',0,[v('borso0',1.0)]),
('ridono',0,[v('borso1',.9),v('paggio1',.7)]),
('rana',0,[v('paggio2',.7),v('foschini2',.7)]),
('tabella',0,[(None,V,'Questa tabella si chiama ASCII. Fu pubblicata negli Stati Uniti nel 1963.',2.6)]),
('palchetto',0,[v('foschini3',.8),v('borso2',.6),v('foschini4',.7)]),
('titolo',4.2,[])]
