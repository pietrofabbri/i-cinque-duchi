"""Anno 3, film prima della tappa 3-17: Josquin, suoni e numeri.
Vero: la messa Hercules dux Ferrarie prende le note dalle vocali del titolo (re ut re ut re fa mi re); Ercole I e' il padre di Alfonso; Petrucci la stampa nel 1505; un CD usa 44 100 misure al secondo.
Nostro: le battute, la cappella."""
B={'alfonso0':"Esco con i musicisti. Suono il liuto.",
'lucrezia0':"Allora suona.",
'lettore0':"Cassa numero ventiquattro.",
'josquin0':"Io, Josquin, prendo le vocali di Hercules dux Ferrarie. Ogni vocale diventa una nota.",
'lettore1':"Per salvare un suono lo misuro tante volte al secondo. Fra una misura e l'altra, non so.",
'josquin1':"La prossima cassa viene dalla Spagna. Contiene il riassunto di un libro lunghissimo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('liuto',0,[v('alfonso0',.8),v('lucrezia0',.6),v('lettore0',1.8)]),
('cappella',0,[v('josquin0',.8)]),
('vocali',0,[(None,V,"Ercole è il padre di Alfonso. La messa è stampata a Venezia nel 1505.",3.2)]),
('misure',0,[v('lettore1',.8),(None,V,"In un CD le misure sono quarantaquattromilacento al secondo.",.6)]),
('missione',0,[v('josquin1',.5)]),
('titolo',4.4,[])]
