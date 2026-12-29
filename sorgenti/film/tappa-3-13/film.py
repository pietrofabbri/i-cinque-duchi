"""Anno 3, film prima della tappa 3-13: Leonardo, un lavoro grande diviso in pezzi.
Vero: il cavallo per Francesco Sforza doveva superare i sette metri e resto' un modello di creta; nel 1494 Ludovico il Moro mando' il bronzo a Ercole I d'Este, duca di Ferrara, per farne artiglieria (Europeana, The Colossus of Leonardo da Vinci); che cosa sono le funzioni.
Nostro: le battute."""
B={'alfonso0':"Porto la valigia ad aggiustare. Torno subito.",
'lucrezia0':"Non è rotta.",
'lettore0':"Cassa numero tredici.",
'leonardo0':"Io, Leonardo, ho disegnato un cavallo alto più di sette metri.",
'alfonso1':"Era un ottimo bronzo.",
'leonardo1':"Un lavoro troppo grande si divide in pezzi. Ogni pezzo ha un nome, e si prova da solo.",
'leonardo2':"La prossima cassa viene da Firenze. Machiavelli ha cambiato la dedica del suo libro."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('aggiusta',0,[v('alfonso0',.8),v('lucrezia0',.7),v('lettore0',1.4)]),
('cavallo',0,[v('leonardo0',.9),(None,V,"Resta un modello di creta. Nel 1494 il bronzo va a Ferrara, al padre di Alfonso, per fare cannoni.",.4)]),
('bronzo',0,[v('alfonso1',.6)]),
('pezzi',0,[v('leonardo1',.8),(None,V,"In un programma questi pezzi si chiamano funzioni. Se una è sbagliata, cambi solo quella.",.6)]),
('missione',0,[v('leonardo2',.5)]),
('titolo',4.4,[])]
