"""Anno 2, film prima della tappa 2-15: Federico II a Palermo. Massimo, minimo e media; la media e' un conto e puo' non corrispondere a nessuno.
Federico II scrisse il De arte venandi cum avibus, sulla caccia con i falchi. Le tre altezze (38, 44, 62 centimetri) sono inventate ma possibili: somma 144, media 48."""
B={'federico0':"Quanto sono alti i miei tre falchi?",
'lettore0':"Massimo sessantadue. Minimo trentotto. Media quarantotto.",
'ercoleprimo0':"Io voglio quello da quarantotto!",'isabella0':"Non c'è. Quarantotto è solo la media.",
'federico1':"E la media non vola.",
'federico2':"Andate a Taranto, da Archita. Ha una colomba di legno, e dicono che voli."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('palazzo',0,[(None,V,"Palermo. L'imperatore Federico II scrisse un libro sulla caccia con i falchi.",.7),v('federico0',.5)]),
('misura',0,[v('lettore0',.7)]),
('media',0,[(None,V,"Per la media si sommano le tre altezze, poi si divide per tre.",.4),v('ercoleprimo0',.6),v('isabella0',.6)]),
('vola',0,[v('federico1',.8)]),
('missione',0,[v('federico2',.6)]),
('titolo',4.4,[])]
