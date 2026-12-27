"""Anno 2, film prima della tappa 2-5: Appio Claudio sulla via Appia. Una casella con un nome e un valore; quando ci entra un valore nuovo, quello vecchio sparisce.
Censura di Appio Claudio e inizio della via Appia: 312 avanti Cristo (Livio, IX, 29)."""
B={'appio0':"Ogni pietra al suo posto. Ogni posto con il suo nome.",
'ercoleprimo0':"Allora conto le mie terre: dieci.",'appio1':"Una casella. Un nome. Un valore.",
'ercoleprimo1':"Ne ho altre tre. Terre: tre!",'ercoleprimo2':"Dove sono le mie dieci?",'lettore0':"Non ci sono più.",
'isabella0':"Gli hai detto tre, e lui ha messo tre.",
'isabella1':"Rimettiamo dieci. Adesso: terre, quelle di prima più tre.",
'ercoleprimo3':"Adesso sono tredici!",
'appio2':"Andate a Elea, da Parmenide. Nella sua casella entrano due parole soltanto: vero, oppure falso."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('via',0,[(None,V,"Nel 312 avanti Cristo Appio Claudio fa cominciare una strada da Roma verso sud. La via Appia porta ancora il suo nome.",.7),v('appio0',.5)]),
('conta',0,[v('ercoleprimo0',.5)]),
('casella',0,[v('appio1',.5)]),
('tre',0,[v('ercoleprimo1',.4),v('ercoleprimo2',1.5)]),
('sparite',0,[v('lettore0',.5),v('isabella0',.5)]),
('nome',0,[(None,V,"In un programma questa casella si chiama variabile. Tiene un valore solo: l'ultimo.",.6)]),
('somma',0,[v('isabella1',.5),v('ercoleprimo3',.8)]),
('missione',0,[v('appio2',.6)]),
('titolo',4.4,[])]
