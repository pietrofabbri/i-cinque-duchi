"""Anno 4, film prima della tappa 4-22: Hammurabi (non ripetere).
Vero: la stele di Hammurabi (XVIII secolo a.C., oggi al Louvre) raccoglie quasi trecento leggi, quasi tutte cominciano con «se»; le pene cambiano secondo la condizione delle persone.
Nostro: la visita, le battute, la tabella dei prezzi."""
B={'ercole0':"Quante leggi hai scritto?",
'hammurabi0':"Quasi trecento. Cominciano quasi tutte con: se.",
'hammurabi1':"Io, Hammurabi, faccio incidere tutto su una pietra. Se una frase serve dieci volte, la scrivo dieci volte.",
'hammurabi2':"Se la misura cambia, devo correggere ogni riga. Meglio scriverla una volta sola, e mettere un rimando.",
'renata0':"La legge è uguale per tutti?",
'hammurabi3':"No. Dipende da chi sei.",
'ercole1':"Posto numero ventidue. Una volta sola.",
'lettore0':"C'è un capitano. Ha portato regali piccoli."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('hammurabi0',.5)]),
('stele',0,[v('hammurabi1',.8),(None,V,"Babilonia, quasi quattromila anni fa. La pietra vera, nera, oggi è a Parigi.",.5)]),
('copie',0,[v('hammurabi2',.9),(None,V,"Scrivere ogni cosa in un posto solo si chiama normalizzare.",.6)]),
('uguale',0,[v('renata0',.6),v('hammurabi3',.7),(None,V,"Nelle sue leggi, la pena per un libero e per uno schiavo è diversa.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
