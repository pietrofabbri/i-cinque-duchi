"""Anno 2, film prima della tappa 2-2: Pitagora a Crotone. Il Lettore tira a caso; un po' di sale; che cos'e' un algoritmo; la corda a meta'; quello che un metodo non fa."""
B={'ercoleprimo0':"Lettore, disegna la costa!",'isabella0':"Sta tirando a caso.",
'pitagora0':"Io, Pitagora, prima penso ai passi. Dategli un ordine facile.",
'ercoleprimo1':"Metti un po' di sale nella zuppa.",'isabella1':"Ce l'ha messo tutto.",'ercoleprimo2':"Un po', avevo detto!",'lettore0':"Quanto è un po'?",
'pitagora1':"Un cucchiaino. Una volta sola. Così lo capisce chiunque.",
'pitagora2':"Dimezza la corda: suona la stessa nota, più in alto. Funziona ogni volta.",
'isabella2':"C'è un metodo anche per scegliere gli amici?",'pitagora3':"No. Per quello no.",
'isabella3':"Allora: segui la riva, segna un punto ogni cento passi, fermati alla fine del foglio.",
'pitagora4':"A Roma vi racconteranno come è nata la città. Attenti: le storie sono due."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('costa',0,[(None,V,"Crotone fu fondata dai Greci. Del suo grande tempio sul mare resta una colonna.",.7),v('ercoleprimo0',.5)]),
('caso',0,[v('isabella0',1.9)]),
('zuppa',0,[v('pitagora0',.6),v('ercoleprimo1',.5)]),
('sale',0,[v('isabella1',1.7),v('ercoleprimo2',.35),v('lettore0',.4)]),
('passi',0,[v('pitagora1',.5),(None,V,"Un algoritmo è un elenco di passi: sono chiari, si possono eseguire e prima o poi finiscono.",.5)]),
('corda',0,[(None,V,"Pitagora arriva a Crotone verso il 530 avanti Cristo. Secondo la tradizione studia le note con una corda.",.5),v('pitagora2',.5)]),
('amici',0,[v('isabella2',.6),v('pitagora3',.6)]),
('punti',0,[v('isabella3',.5)]),
('missione',0,[v('pitagora4',.6)]),
('titolo',4.4,[])]
