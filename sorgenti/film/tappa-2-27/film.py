"""Anno 2, film prima della tappa 2-27: Giustiniano. CERCA: si trova la parola e si legge la riga accanto. SE: una domanda, due risposte.
Vero: il Digesto esce nel 533 in cinquanta libri. Le Dodici Tavole, secondo Plinio, facevano pagare 25 assi per ogni albero altrui tagliato: qui «monete». Le altre parole dell'elenco sono inventate."""
B={'giustiniano0':"Le leggi erano sparse dappertutto. Io, Giustiniano, le ho messe in ordine.",
'ercoleprimo0':"Mi hanno tagliato un albero. Leggo tutto, dalla prima pagina.",
'isabella0':"No. Cerca la parola albero, e leggi la riga accanto.",
'ercoleprimo1':"E se l'albero l'ho tagliato io?",
'giustiniano1':"Se era tuo, zero. Altrimenti, venticinque.",
'giustiniano2':"A Ferrara una lettera sta partendo a pezzi. Seguite i corrieri."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('vitale',0,[(None,V,"Nel 533 Giustiniano pubblica il Digesto: cinquanta libri di diritto romano.",.7)]),
('ordine',0,[v('giustiniano0',.5),v('ercoleprimo0',.5)]),
('cerca',0,[v('isabella0',1.4),(None,V,"Nelle leggi più antiche di Roma, un albero tagliato costava venticinque monete.",.5)]),
('dubbio',0,[v('ercoleprimo1',.5)]),
('se',0,[v('giustiniano1',.9)]),
('missione',0,[v('giustiniano2',.5)]),
('titolo',4.4,[])]
