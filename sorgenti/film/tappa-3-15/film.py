"""Anno 3, film prima della tappa 3-15: Dosso Dossi, immagini a punti e immagini a istruzioni.
Vero: Alfonso raccoglie nei camerini quadri di Bellini, Tiziano e Dosso; tutto viene smontato nel 1598; differenza fra immagini raster e vettoriali.
Nostro: le battute, la disposizione della stanza, il volto di Dosso."""
B={'alfonso0':"Sono malato. Mi serve l'aria di mare.",
'lettore0':"Cassa numero ventotto.",
'dosso0':"Io, Dosso, dipingo la stanza preferita di Alfonso. Da vicino vedi solo macchie.",
'lettore1':"Un'immagine può essere fatta di puntini. Oppure di istruzioni: un cerchio qui, una linea là.",
'alfonso1':"Il mio quadro è fatto di puntini?",
'dosso1':"È fatto di colore fresco. Non toccarlo.",
'dosso2':"La prossima cassa viene da Magonza. Gutenberg tiene vicine le lettere più usate."}
B['lucrezia0']="Hai appena mangiato tre anguille."
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('malato',0,[v('alfonso0',.8),v('lucrezia0',.7),v('lettore0',1.4)]),
('camerino',0,[v('dosso0',.8),(None,V,"Lì c'erano anche quadri di Bellini e di Tiziano. Nel 1598 la stanza viene smontata.",.4)]),
('punti',0,[v('lettore1',.8),(None,V,"Se ingrandisci, i puntini diventano quadrati. Le istruzioni si ridisegnano, e il bordo resta liscio.",.6)]),
('fresco',0,[v('alfonso1',.5),v('dosso1',.6)]),
('missione',0,[v('dosso2',.5)]),
('titolo',4.4,[])]
