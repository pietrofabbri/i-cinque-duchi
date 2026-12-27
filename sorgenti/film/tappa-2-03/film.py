"""Anno 2, film prima della tappa 2-3: Romolo al Campidoglio. Una regola con un dubbio dentro (primo o di piu'?); rombi e frecce; il Lettore fermo al bivio.
Gli avvoltoi e le due versioni della morte di Remo: Livio, Storia di Roma, I, 7. Romolo e' leggenda; le capanne dell'eta' del ferro sul Palatino no."""
B={'ercoleprimo0':"Romolo, com'è nata Roma?",
'romolo0':"Eravamo due fratelli. Regnava chi vedeva gli avvoltoi. Remo ne vide sei. Poi io ne vidi dodici.",
'isabella0':"Ma lui li ha visti prima!",'romolo1':"E io di più.",'ercoleprimo1':"Allora chi ha vinto?",'romolo2':"La regola non lo diceva.",
'isabella1':"Un rombo è una domanda. Le frecce sono le risposte: sì, oppure no.",
'lettore0':"Sì o no?",'ercoleprimo2':"Forse sì, forse no.",'isabella2':"Forse non è una strada.",
'isabella3':"Riscriviamo la regola: vince chi ne vede di più. Adesso la strada è una sola.",
'romolo3':"Una regola chiara, prima. Mio fratello sarebbe ancora qui.",
'romolo4':"Andate a Squillace, da Cassiodoro. Lui dà ordini senza disegni: solo parole, una dopo l'altra."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('colle',0,[(None,V,"La leggenda dice che Romolo fondò Roma il 21 aprile del 753 avanti Cristo.",.7),v('ercoleprimo0',.5)]),
('uccelli',0,[v('romolo0',.6)]),
('lite',0,[v('isabella0',.5),v('romolo1',.35),v('ercoleprimo1',.5),v('romolo2',.5)]),
('rombo',0,[v('isabella1',.6)]),
('bivio',0,[v('lettore0',.7),v('ercoleprimo2',.5),v('isabella2',1.6)]),
('strada',0,[v('isabella3',.5),(None,V,"Questo disegno si chiama diagramma di flusso.",.5)]),
('versioni',0,[(None,V,"Lo storico Tito Livio racconta due versioni: Remo morì in una rissa, oppure perché saltò le mura nuove.",.5),v('romolo3',.6)]),
('missione',0,[v('romolo4',.6)]),
('titolo',4.4,[])]
