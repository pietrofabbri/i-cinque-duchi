"""Anno 5, film prima della tappa 5-16: un messaggio che gira in tondo (l'albero dei ponti).
Vero: nel 1985 Radia Perlman, che lavorava alla Digital in Massachusetts, pubblico' il modo con cui i ponti fra due reti si mettono d'accordo e spengono i collegamenti di troppo; lo accompagno' con una poesia, Algorhyme. I ponti spenti restano di riserva. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: le tre campane, l'arcipelago, il ponte che parla, le battute. Radia Perlman e' viva: la nomina il cartello."""
B={'paggio0':"Tre campane. Ognuna ripete quello che sente dalle altre.",
'alfonsoii0':"Non smettono più! Fatele tacere!",
'lettore0':"«Io vi lasciai che 'l ponte e la riviera»",
'ponte0':"Sono un ponte fra due reti. Ripeto quello che sento.",
'ponte1':"Siamo in tre, in cerchio. Il messaggio gira in tondo, per sempre.",
'ponte2':"La regola: uno di noi si spegne. Il cerchio diventa un albero.",
'leonora0':"Togliete una corda sola. Il messaggio arriva lo stesso, una volta."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('campane',0,[v('paggio0',.6),v('alfonsoii0',.4)]),
('legge',0,[v('lettore0',.6)]),
('isole',0,[v('ponte0',.6),(None,V,"1985. Radia Perlman trova la regola per i ponti. Poi ci scrive sopra una poesia.",.5)]),
('giro',0,[v('ponte1',.5)]),
('albero',0,[v('ponte2',.5)]),
('corda',0,[v('leonora0',.6)]),
('titolo',4.4,[])]
