"""Anno 5, film prima della tappa 5-23: una macchina da non spegnere (chiedere e rispondere).
Vero: alla fine del 1990 Tim Berners-Lee, al CERN di Ginevra, fece girare il primo server del web su un computer a forma di cubo nero; sopra c'era un'etichetta scritta a mano che diceva, in inglese, che quella macchina era un server e non andava spenta. Il codice 404 vuol dire «non trovato», 200 «va bene». Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: l'etichetta che parla, tradotta e ingrandita, l'ufficio, le battute. Berners-Lee e' vivo: lo nomina il cartello."""
B={'alfonsoii0':"Chi ha spento la lanterna? Stavo leggendo!",
'paggio0':"Nessuno mi ha detto di lasciarla accesa.",
'lettore0':"«colei, che Logistilla è nominata»",
'etichetta0':"Sono un'etichetta scritta a mano. Dico: non spegnete questa macchina.",
'etichetta1':"Tu chiedi una pagina, lei te la manda. Anche di notte.",
'leonora0':"Foglio due: eccolo. Foglio nove: non c'è. Anche questa è una risposta.",
'leonora1':"Accesa tutte le notti, tranne due o tre. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('buio',0,[v('alfonsoii0',.8),v('paggio0',.4)]),
('legge',0,[v('lettore0',.6)]),
('cubo',0,[(None,V,"Ginevra, 1990. Al CERN, Tim Berners-Lee accende il primo server del web.",.6),v('etichetta0',.4)]),
('notte',0,[v('etichetta1',.5)]),
('fogli',0,[v('leonora0',.6)]),
('firma',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
