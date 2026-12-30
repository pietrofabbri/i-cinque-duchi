"""Anno 5, film prima della tappa 5-13: la macchina di Turing.
Vero: Alan Turing consegno' l'articolo nel maggio 1936, a ventitre' anni; racconto' a un amico di averci pensato steso sui prati di Grantchester. Il verso e' di Ariosto, Orlando furioso, canto I, ottava 2.
Nostro: la macchina ha occhio, rocchetti e tabella perche' l'abbiamo disegnata noi: nell'articolo e' solo descritta. Le battute sono inventate."""
B={'alfonsoii0':"Voglio un servo che faccia i conti e non si sbagli mai.",
'lettore0':"«Cosa non detta in prosa mai né in rima»",
'macchina0':"Eccomi. Ho un nastro, un occhio e una tabella di regole.",
'macchina1':"Leggo una casella. La cambio, se la regola lo dice. Mi sposto. Ricomincio.",
'macchina2':"Ho aggiunto uno. Che cosa ho contato? Non lo so.",
'leonora0':"Fa i conti giusti e non sa che cosa conta. A noi tocca saperlo. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('servo',0,[v('alfonsoii0',.6)]),
('legge',0,[v('lettore0',.6)]),
('prato',0,[(None,V,"Alan Turing, 1936. Ha ventitré anni, e raccontò di averci pensato steso su un prato.",.7),v('macchina0',.5)]),
('nastro',0,[v('macchina1',.6)]),
('uno',0,[v('macchina2',.7)]),
('firma',0,[v('leonora0',.6)]),
('titolo',4.4,[])]
