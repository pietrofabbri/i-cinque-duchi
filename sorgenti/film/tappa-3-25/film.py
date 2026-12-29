"""Anno 3, film prima della tappa 3-25: Aldo Manuzio e lo stile separato dal testo.
Vero: Aldo stampa a Venezia libri piccoli in corsivo; il primo tutto in corsivo e' il Virgilio del 1501; il CSS e' il foglio che descrive l'aspetto della pagina, separato dal testo; colori troppo simili non si leggono.
Nostro: le battute e la facciata della bottega."""
B={'alfonso0':"Ho messo un vestito nuovo alla valigia.",
'lucrezia0':"Dentro però è la stessa.",
'lettore0':"Cassa numero quindici.",
'manuzio0':"Io, Aldo Manuzio, stampo libri piccoli, con le lettere inclinate. Così stanno in tasca.",
'lettore1':"Le parole stanno in un foglio. Il vestito sta in un altro. Cambio il vestito, e le parole restano.",
'alfonso1':"Rosso su rosso. Bellissimo!",
'lucrezia1':"Non si legge niente.",
'manuzio1':"La prossima cassa viene da Westminster. Caxton non sa come si scrive uova."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('vestito',0,[v('alfonso0',.8),v('lucrezia0',.6),v('lettore0',1.4)]),
('bottega',0,[v('manuzio0',.8),(None,V,"Il primo libro tutto in corsivo è un Virgilio, stampato a Venezia nel 1501.",.4)]),
('stile',0,[v('lettore1',.6),(None,V,"Il foglio del vestito si chiama CSS.",.5)]),
('rosso',0,[v('alfonso1',.9),v('lucrezia1',.7)]),
('missione',0,[v('manuzio1',.5)]),
('titolo',4.4,[])]
