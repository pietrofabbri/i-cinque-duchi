"""Anno 3, film prima della tappa 3-19: Erasmo, i segni che dicono come leggere.
Vero: gli Adagia raccolgono piu' di quattromila proverbi con il commento, fra cui Festina lente, «affrettati lentamente»; Markdown e' pubblicato da John Gruber nel 2004.
Nostro: le battute, il biglietto."""
B={'alfonso0':"Le ho lasciato un biglietto: torno presto.",
'lucrezia0':"C'è un asterisco.",
'lettore0':"Cassa numero dodici.",
'erasmo0':"Io, Erasmo da Rotterdam, metto il testo al centro e le mie note tutte intorno.",
'lettore1':"Certi segni non si leggono: dicono come leggere. Il cancelletto fa un titolo. Gli asterischi fanno il grassetto.",
'lucrezia1':"E l'asterisco del biglietto?",
'alfonso1':"Vuol dire: fra qualche mese.",
'erasmo1':"Domani non arriva nessuna cassa. Bellini cerca il suo quadro."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('biglietto',0,[v('alfonso0',.8),v('lucrezia0',.8),v('lettore0',1.4)]),
('studio',0,[v('erasmo0',.8),(None,V,"Ha commentato più di quattromila proverbi antichi. Uno dice: affrettati lentamente.",.4)]),
('segni',0,[v('lettore1',.8),(None,V,"Questo modo di scrivere si chiama Markdown. È nato nel 2004.",.7)]),
('asterisco',0,[v('lucrezia1',.5),v('alfonso1',.6)]),
('missione',0,[v('erasmo1',.5)]),
('titolo',4.4,[])]
