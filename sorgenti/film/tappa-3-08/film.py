"""Anno 3, film prima della tappa 3-8: Federico II e la regola che usa se' stessa.
Vero: Castel del Monte ha pianta a otto lati, otto torri a otto lati e un cortile a otto lati; il cantiere e' ricordato in una lettera del 1240; che cosa e' la ricorsione e perche' serve il caso in cui ci si ferma.
Nostro: le battute e le casse una dentro l'altra."""
B={'alfonso0':"Ho dormito vestito, per partire subito.",
'lettore0':"Cassa numero ventinove.",
'lucrezia0':"Dentro c'è un'altra cassa.",
'federico0':"Io, Federico, ho voluto un castello con otto lati. E otto torri, anche loro con otto lati.",
'lucrezia1':"Quante casse sono?",
'lettore1':"Una, più quelle che ci sono dentro.",
'alfonso1':"E quando smetti?",
'lettore2':"Quando trovo una cassa vuota.",
'federico1':"La prossima cassa viene da Pella. Alessandro divide un impero a metà, poi ancora a metà."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('vestito',0,[v('alfonso0',.8),v('lettore0',1.4),v('lucrezia0',.8)]),
('castello',0,[v('federico0',.9),(None,V,"Castel del Monte, in Puglia. Nel 1240 si lavora ancora al cantiere. Anche il cortile ha otto lati.",.4)]),
('quante',0,[v('lucrezia1',.5),v('lettore1',.6)]),
('dentro',0,[(None,V,"Una regola che usa sé stessa si chiama ricorsione.",.4)]),
('smetti',0,[v('alfonso1',.5),v('lettore2',.7)]),
('fuori',0,[(None,V,"Senza una regola per fermarsi, il computer continua finché la memoria è piena.",.5)]),
('missione',0,[v('federico1',.5)]),
('titolo',4.4,[])]
