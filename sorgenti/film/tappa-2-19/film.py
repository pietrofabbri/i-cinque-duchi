"""Anno 2, film prima della tappa 2-19: Porsenna a Chiusi. Due versioni della stessa storia: si mette alla prova ognuna con un fatto e si guarda dove si rompe.
Livio racconta che Roma resiste (Orazio Coclite, Muzio Scevola, Clelia). Plinio (Storia naturale XXXIV, 139) riporta il trattato in cui Porsenna vieta ai romani il ferro, tranne che per coltivare. Tacito (Storie III, 72) scrive che la citta' si arrese.
Il film dice che la versione della resistenza si incrina, non che l'altra sia dimostrata."""
B={'porsenna0':"Due versioni. Roma ha resistito, oppure Roma si è arresa.",
'isabella0':"Mettiamole alla prova con un fatto.",
'ercoleprimo0':"Chi ha resistito non accetta un divieto così!",
'isabella1':"Questa si è rotta. L'altra, per ora, regge.",
'porsenna1':"A Roma Augusto dice che non è cambiato niente. Guardate dentro."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('chiusi',0,[(None,V,"Chiusi, città etrusca. Verso il 500 avanti Cristo il suo re, Porsenna, attacca Roma.",.7)]),
('versioni',0,[v('porsenna0',.5),v('isabella0',.6)]),
('prova',0,[(None,V,"Plinio, un romano, scrive che Porsenna vietò ai romani il ferro, tranne che per coltivare.",.5),v('ercoleprimo0',.6)]),
('regge',0,[v('isabella1',.5),(None,V,"Anche Tacito, un altro romano, scrive che la città si arrese. La certezza però non c'è.",.4)]),
('missione',0,[v('porsenna1',.6)]),
('titolo',4.4,[])]
