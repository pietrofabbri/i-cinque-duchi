"""Anno 4, film prima della tappa 4-19: Ibn al-Haytham, la stanza buia (tabelle e chiavi).
Vero: Ibn al-Haytham (circa 965-1040), fra Bassora e Il Cairo, studia la luce che passa da un foro e scrive prove ripetute; invita a dubitare anche degli autori antichi.
Nostro: la visita, le battute, la tabella."""
B={'ercole0':"Perché hai spento le candele?",
'haytham0':"Per vedere meglio.",
'haytham1':"Io, Ibn al-Haytham, faccio un buco piccolo. La piazza entra da lì, a testa in giù.",
'haytham2':"Queste due righe sembrano uguali. Ma sono due prove diverse. Allora do un numero a ogni prova.",
'renata0':"E se ti sei sbagliato?",
'haytham3':"Rifaccio la prova. Non credo nemmeno a me.",
'ercole1':"Posto numero diciannove. Il numero lo metto per primo.",
'lettore0':"Bussano. Sono in due, con un foglio stampato."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('haytham0',.6)]),
('stanza',0,[v('haytham1',.8),(None,V,"Il Cairo, circa mille anni fa. Lui cambia una cosa sola, riprova e scrive che cosa vede.",.5)]),
('tabella',0,[v('haytham2',.9),(None,V,"Quella colonna si chiama chiave. Il numero non si ripete mai, e trova una riga sola.",.7)]),
('dubbio',0,[v('renata0',.6),v('haytham3',.7),(None,V,"Nei suoi libri invita a dubitare anche degli autori più famosi.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
