"""Anno 3, film prima della tappa 3-28: Primo Levi. Qui non c'e' fantasia: niente Macchia, Levi non parla e non e' un personaggio, si vede in una fotografia. Solo fatti e una domanda.
Vero: Levi, chimico di Torino, deportato ad Auschwitz nel febbraio 1944 perche' ebreo; tornato in Italia nell'ottobre 1945; Se questo e' un uomo esce nel 1947; molti incontri nelle scuole, e le risposte ai ragazzi sono nell'appendice del libro.
Nostro: le due battute di Alfonso e del Lettore; l'aula."""
B={'alfonso0':"Questa cassa è vuota.",
'lettore0':"Per te sì. È successo quattro secoli dopo.",
'narra0':"Primo Levi è un chimico di Torino. Nel febbraio del 1944 viene deportato ad Auschwitz, perché è ebreo.",
'narra1':"Torna nell'autunno del 1945. Racconta quello che ha visto in «Se questo è un uomo», che esce nel 1947.",
'narra2':"Per molti anni va nelle scuole. I ragazzi fanno domande, e lui risponde.",
'narra3':"Anche una pagina può rispondere a una domanda. Ma dice solo quello che una persona ci ha scritto.",
'narra4':"Come si ascolta un testimone?",
'lettore1':"La prossima cassa viene da Roma."}
F,V='fantasia','vero'
v=lambda k,p=.5,t=None:(k,V if k[0]=='n' else F,t or B[k],p)
QUADRI=[
('cassa',0,[v('alfonso0',1.4),v('lettore0',.9)]),
('foto',0,[v('narra0',.9)]),
('libro',0,[v('narra1',.8)]),
('scuola',0,[v('narra2',.9)]),
('pagina',0,[v('narra3',.8)]),
('domanda',9.5,[v('narra4',1.6)]),
('missione',0,[v('lettore1',.9)]),
('titolo',4.4,[])]
