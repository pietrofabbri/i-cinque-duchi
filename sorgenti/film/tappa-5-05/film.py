"""Anno 5, film prima della tappa 5-5: von Neumann e Ulam (il metodo Monte Carlo).
Vero: a Los Alamos si progettavano le bombe atomiche; Ulam racconto' di avere avuto l'idea nel 1946, convalescente, giocando a un solitario; von Neumann la porto' sui primi calcolatori. Il verso e' di Ariosto, Orlando furioso, canto I, ottava 77.
Nostro: il laghetto, i fagioli, la stanza, le battute. Settantotto su cento e' un tiro plausibile: il cerchio nel quadrato ne prende in media 78 o 79, e il «piu' o meno quattro» e' l'errore giusto per cento tiri."""
B={'alfonsoii0':"Quanto è grande il laghetto? Voglio saperlo oggi.",
'paggio0':"Nel fango non si può entrare. Però posso buttarci i fagioli.",
'lettore0':"«Poi rivolgendo a caso gli occhi, mira»",
'neumann0':"L'idea fu di Stanisław Ulam. Era malato e faceva solitari.",
'neumann1':"Quante volte riescono? Il conto è troppo lungo. Allora ne giochi cento, e guardi.",
'paggio1':"Cento fagioli a caso. Settantotto nel laghetto.",
'leonora0':"Settantotto parti su cento, più o meno quattro. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('fango',0,[v('alfonsoii0',.6),v('paggio0',.4)]),
('legge',0,[v('lettore0',.6)]),
('stanza',0,[(None,V,"Los Alamos. Qui si progettavano le bombe atomiche, e ci lavorava John von Neumann.",.7),v('neumann0',.5)]),
('solitario',0,[v('neumann1',.6)]),
('fagioli',0,[v('paggio1',.6)]),
('firma',0,[v('leonora0',.6)]),
('titolo',4.4,[])]
