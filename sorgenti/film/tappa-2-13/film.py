"""Anno 2, film prima della tappa 2-13: Catone il Censore. Un elenco contiene solo quello che qualcuno ha deciso di scriverci: chi manca?
Catone fu censore nel 184 a.C.; i censori facevano il censimento. Le donne sole e gli orfani stavano in elenchi a parte e non entravano nel totale. Nomi dell'elenco inventati, romani veri."""
B={'catone0':"Conto i cittadini uno per uno. Non me ne scappa nessuno.",
'lettore0':"Marco, Quinto, Lucio, Tito. Totale: quattro.",
'isabella0':"E Livia, Giulia e Flavia?",'catone1':"Le donne non entrano nel totale.",
'ercoleprimo0':"Lettore, con la sua regola, noi tre quanti siamo?",'lettore1':"Siete due.",'isabella1':"Siamo in tre!",
'catone2':"Andate a Firenze, da Dante. Il suo Inferno è fatto di cerchi, uno dentro l'altro."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('foro',0,[(None,V,"Roma, 184 avanti Cristo. Catone è censore: fa l'elenco dei cittadini.",.7),v('catone0',.5)]),
('conta',0,[v('lettore0',.5),v('isabella0',.6),v('catone1',.6)]),
('regola',0,[(None,V,"Le donne sole e gli orfani finivano in elenchi separati, fuori dal totale.",.4),(None,V,"In un elenco c'è solo quello che qualcuno ha deciso di scriverci.",.5)]),
('noi',0,[v('ercoleprimo0',.5),v('lettore1',.6),v('isabella1',.4)]),
('missione',0,[v('catone2',.6)]),
('titolo',4.4,[])]
