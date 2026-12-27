"""Anno 2, film prima della tappa 2-23: i copisti. Un errore passa da una copia all'altra; per trovarlo si confrontano le copie e si cerca la prima che cambia.
Copia 1: pane. Copia 2: cane. Copie 3 e 4: cane. L'errore nasce nella seconda.
E' il metodo dei filologi: gli errori in comune mostrano quale libro e' stato copiato da quale. La frase e' inventata; lo scrittorio viene da una miniatura di Echternach (verso il 1040)."""
B={'copista0':"Il monaco dà il pane ai poveri. Copiato.",
'monaco0':"Il monaco dà il cane ai poveri. Strano. Io copio.",
'isabella0':"Mettiamo in fila le copie. La prima che cambia è la seconda.",
'ercoleprimo0':"E chi l'ha scritta?",
'monaco1':"Non c'è la firma. Non c'è mai.",
'copista1':"A Firenze Alberti nasconde le parole. Lui lo fa apposta."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('scrittorio',0,[(None,V,"Un monastero, verso il 1040. Prima della stampa ogni libro si copia a mano.",.7)]),
('primo',0,[v('copista0',.5)]),
('secondo',0,[v('monaco0',.5)]),
('confronto',0,[v('isabella0',.6),(None,V,"Gli studiosi fanno così: dagli errori uguali capiscono quale libro è copia di quale.",.5)]),
('firma',0,[v('ercoleprimo0',.4),v('monaco1',.6)]),
('missione',0,[v('copista1',.5)]),
('titolo',4.4,[])]
