"""Anno 5, film prima della tappa 5-20: cominciamo da un muro (la casa di Pirro Ligorio).
Vero: dopo il terremoto del novembre 1570 Pirro Ligorio, architetto e antiquario del duca, scrisse un trattato sui terremoti e disegno' una casa che resistesse: muri di mattoni piu' spessi, angoli e sostegni di pietra. Per lui il danno veniva soprattutto dalle case costruite male. E' fra i primi progetti di questo tipo che si conoscano. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: la casa in costruzione, le battute, i venti giorni. Pirro Ligorio non compare: lo nomina il cartello."""
B={'alfonsoii0':"Rifacciamo tutto: mura, torri, strade, camini. Entro domani!",
'leonora0':"Tutto entro domani vuol dire niente.",
'lettore0':"«di Zibeltaro e de l'Erculeo segno»",
'alfonsoii1':"Muri spessi, angoli di pietra, mattoni buoni. Questa sta in piedi!",
'alfonsoii2':"Allora ne voglio cento.",
'leonora1':"Prima il muro che regge gli altri. Il resto dopo, in fila.",
'leonora2':"Un muro, venti giorni, più o meno cinque. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('tutto',0,[v('alfonsoii0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('casa',0,[(None,V,"Ferrara, 1571. Pirro Ligorio disegna una casa che resista ai terremoti: uno dei primi progetti che si conoscano.",.6),v('alfonsoii1',.4),v('alfonsoii2',.4)]),
('fila',0,[v('leonora1',.6)]),
('firma',0,[v('leonora2',.6)]),
('titolo',4.4,[])]
