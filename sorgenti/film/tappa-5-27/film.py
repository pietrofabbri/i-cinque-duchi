"""Anno 5, film prima della tappa 5-27: girare di poco (reti neurali).
Vero: nel 2012, a Toronto, Alex Krizhevsky, Ilya Sutskever e Geoffrey Hinton vinsero una gara di riconoscimento di immagini con una rete di circa sessanta milioni di numeri da regolare. Li si regola cosi': si guarda lo sbaglio, si cambia ogni numero di poco, si riprova. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: la manopola che parla, il muro di manopole, la zuppa, le battute. Lo sbaglio che si dimezza ogni sera (5; 2,5; 1,2; 0,6; 0,3; 0,2) e' un caso comodo: di solito va meno liscio. I tre sono vivi: li nomina il cartello."""
B={'alfonsoii0':"Questa zuppa è troppo salata. Cacciate il cuoco!",
'leonora0':"Ditegli di quanto. Domani ne mette un po' meno.",
'lettore0':"«dove la vocal tomba di Merlino»",
'manopola0':"Siamo sessanta milioni di manopole. Nessuna di noi sa che cos'è un gatto.",
'manopola1':"La rete sbaglia, e ci girano appena. Sbaglia un po' meno. E da capo.",
'leonora1':"Ogni sera tolgo metà dello sbaglio. Cinque sere, più o meno una. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('zuppa',0,[v('alfonsoii0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('muro',0,[(None,V,"Toronto, 2012. Alex Krizhevsky, Ilya Sutskever e Geoffrey Hinton insegnano a una rete a riconoscere le fotografie.",.6),v('manopola0',.4)]),
('gira',0,[v('manopola1',.5)]),
('sale',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
