"""Il film prima della tappa 1-10: la Macchia ha imparato a leggere. Guarino insegna a Borso a spostare le lettere, come Cesare."""
B={'guarino0':"Io, Guarino, per imparare il greco sono andato fino a Costantinopoli.",
'guarino1':"Tuo fratello Leonello lo imparava subito.",'borso0':"Mio fratello faceva tutto subito.",
'guarino2':"La Macchia sa leggere? Allora spostiamo le lettere.",
'borso1':"Duomo. Questo lo scrivo io.",
'paggio0':"Cerca una via che si chiama così.",'borso2':"Buona fortuna.",
'guarino3':"Bravo, Borso.",'borso3':"Hai sentito? Ha detto bravo.",'paggio1':"Me l'hai già raccontato nove volte.",
'guarino4':"Questa viene dalla corte di Ercole. Solo quadratini. Non è un cifrario.",'guarino5':"Adesso riportala a chi l'ha scritta."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('aula',0,[(None,V,'Palazzo Paradiso fu costruito nel 1391. Oggi è una biblioteca.',.6),v('guarino0',.5)]),
('fratello',0,[v('guarino1',.5),v('borso0',.5)]),
('scaffale',0,[v('guarino2',1.3)]),
('cesare',0,[(None,V,'Lo storico Svetonio racconta che Cesare spostava ogni lettera di tre posti.',3.2)]),
('scrive',5.2,[v('borso1',.4)]),
('strada',0,[v('paggio0',1.0),v('borso2',.6)]),
('bravo',0,[v('guarino3',.4),v('borso3',.6),v('paggio1',.5)]),
('lettera',0,[v('guarino4',.6),v('guarino5',.5)]),
('titolo',4.2,[])]
