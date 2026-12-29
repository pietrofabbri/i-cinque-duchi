"""Anno 3, film prima della tappa 3-27: Olympe de Gouges e la porta con i gradini.
Vero: nel 1791 Olympe riscrive la Dichiarazione dei diritti mettendo le donne dove mancavano; l'accessibilita' toglie gli ostacoli: immagini descritte a parole, contrasto, uso senza mouse.
Nostro: le battute e il palazzo."""
B={'alfonso0':"La porta è aperta. Vado!",
'lucrezia0':"Aperta sì. Ma non si passa.",
'lettore0':"Cassa numero sedici.",
'olympe0':"Io, Olympe, leggo: tutti gli uomini nascono liberi. E le donne?",
'olympe1':"Questa porta è aperta a tutti. Ma prima ci sono sei gradini.",
'lettore1':"Anche una pagina ha i suoi gradini: una foto senza parole, una scritta troppo chiara.",
'olympe2':"La prossima cassa viene da Torino. Apritela piano."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('alfonso0',.8),v('lucrezia0',.9),v('lettore0',1.0)]),
('parigi',0,[v('olympe0',.8),(None,V,"Nel 1791 riscrive la Dichiarazione dei diritti con le parole che mancavano.",.4)]),
('gradini',0,[v('olympe1',.6),(None,V,"Con una sedia a rotelle, quella porta è chiusa. Una rampa la apre davvero.",.6)]),
('pagina',0,[v('lettore1',.7),(None,V,"Togliere i gradini si chiama accessibilità.",.9)]),
('missione',0,[v('olympe2',.6)]),
('titolo',4.4,[])]
