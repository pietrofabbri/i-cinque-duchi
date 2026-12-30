"""Anno 5, film prima della tappa 5-3: Isaac Newton (il metodo di Newton).
Vero: nel 1665 l'universita' di Cambridge chiuse per la peste e Newton torno' a Woolsthorpe; il metodo e' in uno scritto di pochi anni dopo (la forma che usiamo oggi deve molto anche a Raphson e a Simpson). I conti sono giusti: da 18 si va a 11,5, poi a 9,663, poi a 9,488; la radice di 90 e' 9,4868. Il verso e' di Ariosto, Orlando furioso, canto XXII, ottava 30.
Nostro: la tela del padiglione, le battute, la stanza. Il volto e' del ritratto del 1689: a Woolsthorpe aveva poco piu' di vent'anni."""
B={'leonora0':"Un telo quadrato da novanta braccia. Quanto misura un lato?",
'paggio0':"Boh. Diciotto?",
'lettore0':"«Stava mirando se vedea venire»",
'newton0':"Diciotto è sbagliato. Ma ti dice da che parte andare.",
'newton1':"Guardo quanto pende la curva, e scivolo giù. Undici e mezzo.",
'newton2':"Ancora: nove e sessantasei. Ancora: nove e quarantanove. Ci siamo.",
'newton3':"Attento a dove parti. Dal posto storto, scappi via.",
'leonora1':"Stanotte otto scosse, più o meno tre. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('telo',0,[v('leonora0',.6),v('paggio0',.4)]),
('legge',0,[v('lettore0',.6),(None,V,"Astolfo cerca qualcuno che gli mostri la strada.",.6)]),
('stanza',0,[(None,V,"Isaac Newton. Nel 1665 c'è la peste: l'università chiude e lui torna in campagna.",.7),v('newton0',.4)]),
('curva',0,[v('newton1',.6),v('newton2',.8)]),
('storto',0,[v('newton3',.6)]),
('riga',0,[v('leonora1',.7)]),
('titolo',4.4,[])]
