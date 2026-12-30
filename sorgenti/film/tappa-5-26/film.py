"""Anno 5, film prima della tappa 5-26: la maschera bianca (con chi sbaglia).
Vero: Joy Buolamwini, al MIT, provo' un programma che riconosceva i volti: il suo non lo vedeva finche' lei non si mise una maschera bianca. Nel 2018, con Timnit Gebru, misuro' tre programmi in vendita, che dovevano dire se un volto era di uomo o di donna: con gli uomini dalla pelle chiara sbagliavano al massimo lo 0,8 per cento delle volte, con le donne dalla pelle scura fino al 34,7. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: la maschera che parla, lo studio, le battute. I cento pallini arrotondano. Joy Buolamwini e' viva: la nomina il cartello."""
B={'alfonsoii0':"Il paggio riconosce tutti i miei ospiti?",
'leonora0':"Quelli che ha già visto, sì. Gli altri li confonde.",
'lettore0':"«Sei da me molto discosto»",
'maschera0':"Sono una maschera di plastica. Il programma vedeva me, e non lei.",
'maschera1':"Aveva imparato da fotografie quasi tutte uguali.",
'leonora1':"Quanto sbaglia? Dipende con chi. Firmo due numeri, non uno."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('ospiti',0,[v('alfonsoii0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('studio',0,[(None,V,"Vicino a Boston, anni Dieci. Un programma vede il volto di Joy Buolamwini solo se lei mette una maschera bianca.",.6),v('maschera0',.4)]),
('foto',0,[v('maschera1',.5)]),
('cento',0,[(None,V,"2018. Lei misura i programmi in vendita: su cento volti, un errore con alcuni, trentacinque con altre.",.6),v('leonora1',.4)]),
('titolo',4.4,[])]
