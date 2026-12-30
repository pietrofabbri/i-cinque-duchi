"""Anno 5, film prima della tappa 5-14: Alonzo Church (la fermata).
Vero: nel 1936 Alonzo Church, a Princeton, e Alan Turing dimostrarono, ognuno a modo suo, che certe domande non hanno un metodo che risponda sempre; Turing poi fece il dottorato con lui. Del gioco «pari: dimezza, dispari: per tre piu' uno» nessuno sa ancora dire se arrivi a uno per tutti i numeri (congettura di Collatz). Il verso e' di Ariosto, Orlando furioso, canto XXXII, ottava 102.
Nostro: il paggio che conta, le battute, il VOLTO di Church: non abbiamo trovato fotografie libere, quindi e' inventato."""
B={'leonora0':"Il paggio conta da stamattina. Ha finito?",
'paggio0':"Non ancora. Pari, dimezza. Dispari, per tre più uno.",
'lettore0':"«E quel che non si sa non si de' dire»",
'church0':"Se finisce, lo vedrai. Se non finisce, starai qui ad aspettare.",
'church1':"Parti da sei: arrivi a uno. Da ventisette ci metti centoundici passi.",
'church2':"Ci arrivano tutti i numeri? Nessuno l'ha dimostrato.",
'church3':"Una regola che dica sempre chi si ferma e chi no non esiste.",
'leonora1':"Allora scrivo: non lo so. E firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('conta',0,[v('leonora0',.6),v('paggio0',.4)]),
('legge',0,[v('lettore0',.6)]),
('studio',0,[(None,V,"Alonzo Church, Princeton, 1936. Lui e Alan Turing arrivano alla stessa risposta per strade diverse.",.7),v('church0',.5)]),
('sei',0,[v('church1',.6),v('church2',.6)]),
('regola',0,[v('church3',.6)]),
('firma',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
