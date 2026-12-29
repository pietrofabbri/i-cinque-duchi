"""Anno 3, film prima della tappa 3-23: Tommaso d'Aquino e la pagina coi nomi.
Vero: Tommaso insegna teologia a Parigi nel Duecento; nella Somma ogni articolo parte da una domanda, poi vengono le obiezioni e la risposta; HTML da' un nome a ogni pezzo della pagina (titolo, elenco, paragrafo) e i collegamenti portano altrove.
Nostro: le battute e la sala."""
B={'alfonso0':"So già la risposta: parto!",
'lucrezia0':"E la domanda qual era?",
'lettore0':"Cassa numero quattro.",
'tommaso0':"Io, Tommaso, comincio da una domanda. Poi ascolto chi non è d'accordo. Alla fine rispondo.",
'lettore1':"Anche una pagina web è fatta così. Ogni pezzo ha un nome: titolo, elenco, paragrafo.",
'alfonso1':"Io salto subito alla risposta.",
'lucrezia1':"E non sai a che cosa risponde.",
'tommaso1':"La prossima cassa viene da Norimberga. Dürer ha disegnato un animale che non ha mai visto."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('risposta',0,[v('alfonso0',.8),v('lucrezia0',.6),v('lettore0',1.4)]),
('aula',0,[v('tommaso0',.8),(None,V,"Insegna a Parigi, nel Duecento. La sua Somma va avanti così, domanda dopo domanda.",.4)]),
('pagina',0,[v('lettore1',.8),(None,V,"I nomi si scrivono in HTML. Un collegamento porta a un'altra pagina.",.6)]),
('salta',0,[v('alfonso1',.5),v('lucrezia1',.4)]),
('missione',0,[v('tommaso1',.5)]),
('titolo',4.4,[])]
