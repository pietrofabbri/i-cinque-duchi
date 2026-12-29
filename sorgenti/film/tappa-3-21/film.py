"""Anno 3, film prima della tappa 3-21: Carlo Magno e le lettere disegnate.
Vero: Eginardo racconta che Carlo teneva le tavolette sotto il cuscino e provava a scrivere, con poco successo perche' aveva cominciato tardi; le minuscole di oggi vengono dalla carolina, ripresa dagli umanisti; un carattere digitale e' fatto di contorni.
Nostro: le battute."""
B={'alfonso0':"Parto di notte. Così non mi vede nessuno.",
'lucrezia0':"Però ti sentono tutti.",
'lettore0':"Cassa numero ventuno.",
'carlo0':"Io, Carlo, tengo le tavolette sotto il cuscino. Quando non dormo, provo a scrivere.",
'carlo1':"La mia enne sembra una rana.",
'lettore1':"Una lettera è un contorno: pochi punti uniti da linee e curve. Poi la riempio di puntini.",
'carlo2':"La prossima cassa viene da Certaldo. Boccaccio apre cento storie, e le chiude tutte."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('notte',0,[v('alfonso0',.8),v('lucrezia0',.7),v('lettore0',1.4)]),
('palatina',0,[v('carlo0',.8),(None,V,"Lo racconta Eginardo, che viveva a corte. Aveva cominciato troppo tardi.",.4)]),
('rana',0,[v('carlo1',.7)]),
('lettera',0,[v('lettore1',.8),(None,V,"Le lettere disegnate insieme formano un font. Le nostre minuscole vengono da quelle del suo tempo.",.7)]),
('missione',0,[v('carlo2',.5)]),
('titolo',4.4,[])]
