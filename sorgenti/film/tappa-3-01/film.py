"""Anno 3, film prima della tappa 3-1: Eratostene e i numeri sotto lo zero. Alfonso ha la valigia pronta, ma arriva una cassa.
Vero: Alfonso I e' duca dal 1505; Eratostene calcola il giro della Terra dalle ombre; il computer usa la ruota dei numeri (complemento a due). I ducati, la cassa e la valigia sono inventati.
Il legame fra il giro della Terra e la ruota dei numeri e' nostro: Eratostene non scrisse numeri negativi."""
B={'alfonso0':"Io sono Alfonso, il nuovo duca. La valigia è pronta.",
'alfonso1':"Vado a vedere il mondo.",
'lettore0':"È arrivata una cassa. Numero ventidue.",
'lucrezia0':"Chi la manda?",
'lettore1':"Non c'è scritto.",
'eratostene0':"Io, Eratostene, ho misurato la Terra con un bastone e la sua ombra.",
'alfonso2':"Io avevo tre ducati. Ne ho spesi cinque.",
'lettore2':"Ne restano due, dalla parte sbagliata dello zero.",
'eratostene1':"La Terra è rotonda. Vai indietro, e arrivi dall'altra parte.",
'lucrezia1':"Quindi abbiamo un debito.",
'alfonso3':"Allora disfo la valigia.",
'eratostene2':"La prossima cassa viene da Frombork. Copernico divide uno per tre, e non finisce mai."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('valigia',0,[(None,V,"Nel 1505 Alfonso d'Este diventa duca di Ferrara.",.7),v('alfonso0',.4),v('alfonso1',.5)]),
('cassa',0,[v('lettore0',1.5),v('lucrezia0',.5),v('lettore1',.6)]),
('bastone',0,[v('eratostene0',1.0),(None,V,"Eratostene, ad Alessandria, calcolò il giro della Terra confrontando le ombre di due città.",.4)]),
('zero',0,[v('alfonso2',.6),v('lettore2',.9)]),
('ruota',0,[v('eratostene1',.6),(None,V,"Il computer fa così: un passo indietro da zero, e l'ultima casella vale meno uno.",.4)]),
('debito',0,[v('lucrezia1',.5),v('alfonso3',.8)]),
('missione',0,[v('eratostene2',.6)]),
('titolo',4.4,[])]
