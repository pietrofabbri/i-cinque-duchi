"""Il film prima della tappa 1-20: Boldini, i pezzi della macchina e la frase che nessuno ha scritto."""
B={'boldini0':"Napoleone? Non ho tempo.",'boldini1':"Quella macchina invece mi piace. Il cappello no.",
'boldini2':"Un ritratto deve piacere a chi lo paga.",
'lettore0':"Borso d'Este fu il duca più grande di tutti. E pagò sempre i suoi pittori.",
'paggio0':"Questa frase non l'ha scritta nessuno.",'borso0':"Per essere una macchina ha buon gusto.",
'boldini3':"La strada che mi ha indicato non esiste!",'boldini4':"Fatevi dare la pianta giusta da Biagio Rossetti."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('studio',0,[(None,V,"Giovanni Boldini nasce a Ferrara nel 1842. A Parigi diventa famoso per i suoi ritratti.",.8),v('boldini0',.5)]),
('cappello',0,[v('boldini1',.5)]),
('pezzi',12.4,[(None,V,"Per montare un calcolatore non basta avere i pezzi: devono andare bene insieme.",1.0),(None,V,"Questa memoria ha la tacca nel posto sbagliato. L'altra entra.",.6)]),
('paga',0,[v('boldini2',.6)]),
('legge',0,[v('lettore0',.8),v('paggio0',.6),v('borso0',.6)]),
('missione',0,[v('boldini3',.7),v('boldini4',.5)]),
('titolo',4.2,[])]
