"""Anno 5, film prima della tappa 5-30, l'ultimo: sei pagine bianche (il progetto completo).
Vero: Alfonso II mori' nell'ottobre 1597 senza figli; Ferrara torno' al papa e nel gennaio 1598 gli Este partirono per Modena, portando via carte e quadri. Leonora era morta nel 1581. Daniel Kahneman racconto' che lui e i colleghi pensavano di scrivere un libro di testo in circa due anni; ce ne vollero otto. Uno di loro sapeva che gli altri gruppi ci avevano messo almeno sette anni, e che molti non avevano finito. Il verso e' il primo dell'Orlando furioso di Ariosto (dati/furioso/citazioni.json).
Nostro: il libro che parla, i nove traslochi del foglio (inventati: 9, 11, 12, 13, 14, 15, 16, 17, 19 giorni; media 14), il quaderno, la nave, le battute. Kahneman e' morto nel 2024: non compare, lo nomina il cartello."""
B={'paggio0':"Quando partiamo? Due giorni, dicono tutti.",
'lettore0':"«Le donne, i cavallier, l'arme, gli amori»",
'libro0':"Sono quel libro. Ci hanno messo otto anni.",
'libro1':"Bastava chiedere quanto ci avevano messo gli altri.",
'paggio1':"Allora chiedo a chi ha già traslocato. Quattordici giorni, più o meno cinque.",
'quaderno0':"Sono il libro di Leonora. Lei non c'è più, e io ho sei pagine bianche.",
'quaderno1':"Quanto. Più o meno quanto. Firma. Adesso tocca a te.",
'paggio2':"Ehi! La nave si è mossa!"}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('carri',0,[(None,V,"Gennaio 1598. Il duca è morto senza figli. Ferrara va al papa, e la famiglia d'Este parte per Modena.",.7),v('paggio0',.4)]),
('legge',0,[v('lettore0',.6)]),
('studio',0,[(None,V,"Anni Settanta. Daniel Kahneman e i suoi colleghi devono scrivere un libro di scuola. Dicono: due anni.",.6),v('libro0',.4),v('libro1',.4)]),
('traslochi',0,[v('paggio1',.6)]),
('pagine',0,[v('quaderno0',.6),v('quaderno1',.6)]),
('acqua',0,[v('paggio2',.8)]),
('titolo',5.0,[])]
