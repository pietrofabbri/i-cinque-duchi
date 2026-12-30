"""Anno 5, film prima della tappa 5-10: una lavatrice (validare un modello e leggere un grafico).
Vero: Hans Rosling, medico svedese, porto' una lavatrice sul palco di una conferenza nel 2010 per parlare di energia e di tempo per leggere. Tagliare l'asse di un grafico fa sembrare grande una differenza piccola. Il verso e' di Ariosto, Orlando furioso, canto VIII, ottava 1.
Nostro: la lavatrice che parla, il palco, i numeri delle scosse. Rosling e' morto nel 2017: non e' in scena, lo nomina il cartello."""
B={'alfonsoii0':"Le scosse crollano! Guardate che discesa.",
'leonora0':"Hai tagliato il foglio, Alfonso.",
'lettore0':"«Oh quante sono incantatrici, oh quanti»",
'lavatrice0':"Io lavo i panni. E qualcuno, intanto, può leggere un libro.",
'lavatrice1':"Stessi numeri, due disegni. In questo l'asse parte da ottanta.",
'lavatrice2':"In questo parte da zero. La discesa? Quasi non si vede.",
'leonora1':"Trenta sere, trenta previsioni. Ventidue giuste, otto no. Firmo anche quelle."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('discesa',0,[v('alfonsoii0',.6),v('leonora0',.6)]),
('legge',0,[v('lettore0',.6)]),
('palco',0,[(None,V,"Hans Rosling, medico svedese, la portava sul palco quando spiegava i numeri.",.7),v('lavatrice0',.5)]),
('due',0,[v('lavatrice1',.6),v('lavatrice2',.7)]),
('sere',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
