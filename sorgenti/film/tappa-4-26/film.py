"""Anno 4, film prima della tappa 4-26: Malintzin e Cortes (unire due tabelle).
Vero: nel 1519 Malintzin (Marina, Malinche) viene data agli spagnoli insieme ad altre diciannove donne; parla nahuatl e maya; all'inizio un secondo interprete passa dal maya allo spagnolo, poi lei impara lo spagnolo.
Nostro: la visita, le battute."""
B={'ercole0':"Chi di voi due comanda?",
'cortes0':"Io, naturalmente.",
'malintzin0':"Ma senza di me non capisce una parola.",
'malintzin1':"Io, Malintzin, parlo nahuatl e maya. Lo spagnolo lo imparo in fretta.",
'malintzin2':"Una tabella ha nahuatl e maya. L'altra ha maya e spagnolo. Le unisco con la parola che hanno in comune.",
'renata0':"Tu volevi stare con loro?",
'malintzin3':"Nessuno me l'ha chiesto.",
'ercole1':"Posto numero ventisei. Il suo nome va per primo.",
'lettore0':"C'è un'infermiera. Sta contando."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('cortes0',.4),v('malintzin0',.4)]),
('messico',0,[v('malintzin1',.8),(None,V,"Messico, 1519. Fra spagnoli e aztechi ogni frase passa da lei.",.5)]),
('ponte',0,[v('malintzin2',.9),(None,V,"Unire due tabelle con una colonna uguale: in informatica si chiama join.",.6)]),
('chiesto',0,[v('renata0',.6),v('malintzin3',.8),(None,V,"L'avevano data agli spagnoli come un regalo, con altre diciannove donne.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
