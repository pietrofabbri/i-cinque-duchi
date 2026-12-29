"""Anno 3, film prima della tappa 3-14: Machiavelli, le versioni di un documento e le note.
Vero: nella lettera del 10 dicembre 1513 Machiavelli pensa di offrire il libro a Giuliano de' Medici; Il Principe che leggiamo e' dedicato a Lorenzo, suo nipote; Git e' il sistema per le versioni piu' usato.
Nostro: le battute."""
B={'alfonso0':"Ho cambiato il nome sulla valigia.",
'lucrezia0':"C'è scritto Alfredo.",
'lettore0':"Cassa numero diciotto.",
'machiavelli0':"Io, Niccolò Machiavelli, ho cambiato la dedica del mio libro. Il resto è uguale.",
'lettore1':"A ogni versione aggiungo una nota: chi l'ha cambiata, quando e perché.",
'lucrezia1':"E perché proprio Alfredo?",
'alfonso1':"Non l'ho scritto. Non me lo ricordo più.",
'machiavelli1':"La prossima cassa contiene un quadro. L'ha dipinto Dosso, qui a Ferrara."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('nome',0,[v('alfonso0',.8),v('lucrezia0',.8),v('lettore0',1.4)]),
('casa',0,[v('machiavelli0',.8),(None,V,"Nel 1513 pensa a Giuliano de' Medici. Il Principe che leggiamo è dedicato a suo nipote Lorenzo.",.4)]),
('versioni',0,[v('lettore1',.8),(None,V,"I programmatori fanno così con il codice. Il programma più usato per le versioni si chiama Git.",.6)]),
('perche',0,[v('lucrezia1',.5),v('alfonso1',.7)]),
('missione',0,[v('machiavelli1',.5)]),
('titolo',4.4,[])]
