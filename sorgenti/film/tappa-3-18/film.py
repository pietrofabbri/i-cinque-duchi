"""Anno 3, film prima della tappa 3-18: Cervantes, comprimere perdendo qualcosa.
Vero: il Don Chisciotte esce in due parti, nel 1605 e nel 1615; JPEG e MP3 buttano informazioni e non si torna indietro. Il disegno usa davvero la trasformata a blocchi di 8 per 8 del JPEG, senza il resto del formato.
Nostro: le battute."""
B={'alfonso0':"Lucrezia è uscita. È il momento.",
'lucrezia0':"Sono già tornata.",
'lettore0':"Cassa numero nove.",
'cervantes0':"Io, Miguel de Cervantes, ho scritto il Don Chisciotte. Qualcuno ne ha fatto un riassunto.",
'lettore1':"Per occupare meno spazio, butto i particolari che si notano poco.",
'lucrezia1':"Qui manca Sancio Panza.",
'cervantes1':"Lui se n'è accorto subito.",
'cervantes2':"La prossima cassa viene da Basilea. Erasmo riempie i margini di note."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('uscita',0,[v('alfonso0',.8),v('lucrezia0',.8),v('lettore0',1.4)]),
('mulini',0,[v('cervantes0',.8),(None,V,"Il romanzo esce in due parti, nel 1605 e nel 1615.",.4)]),
('butto',0,[v('lettore1',.8),(None,V,"Funzionano così le foto JPEG e la musica MP3. Quello che butti non torna più.",.7)]),
('sancio',0,[v('lucrezia1',.6)]),
('accorto',0,[v('cervantes1',.5)]),
('missione',0,[v('cervantes2',.4)]),
('titolo',4.4,[])]
