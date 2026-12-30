"""Anno 4, film prima della tappa 4-18: Solimano, quanti a quanti (cardinalita' e vincoli).
Vero: i registri ottomani elencano le famiglie per quartiere, fede, mestiere; chi non era musulmano pagava una tassa in piu'.
Nostro: la visita, le battute."""
B={'ercole0':"Una riga per persona. Non basta?",
'solimano0':"Una persona non sta in una riga sola.",
'solimano1':"Io, Solimano, ho una città piena di gente. Chiedo: tu di chi sei? Ognuno mi dà più risposte.",
'solimano2':"In un quartiere abitano molte persone. Ma una persona può avere due mestieri, e un mestiere ha molte persone.",
'renata0':"E chi cambia fede?",
'solimano3':"Allora devo rifare la riga.",
'ercole1':"Posto numero diciotto. Lascio spazio per correggere.",
'lettore0':"C'è una stanza buia. Dentro, la città è a testa in giù."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('solimano0',.6)]),
('citta',0,[v('solimano1',.8),(None,V,"Costantinopoli, Cinquecento. I registri contano le famiglie per quartiere, fede e mestiere.",.5)]),
('linee',0,[v('solimano2',.9),(None,V,"Uno a molti. Molti a molti. Si chiama cardinalità: quanti da una parte, quanti dall'altra.",.7)]),
('fede',0,[v('renata0',.6),v('solimano3',.7),(None,V,"Chi non era musulmano pagava una tassa in più. Quella parola nella riga contava.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
