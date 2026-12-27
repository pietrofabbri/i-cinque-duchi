"""Il film prima della tappa 1-16: il Lettore non parte finche' Borso non impara a dare un ordine. Prendi, capisci, fai."""
B={'prisciani0':"Io, Pellegrino Prisciani, li guardo. Montano una macchina e non si parlano.",
'borso0':"Parti, macchina!",'borso1':"Parti, ho detto!",'prisciani1':"Un ordine va dato in modo che l'altro lo capisca.",
'borso2':"Prendi. Capisci. Fai.",'paggio0':"Guardate, si muove!",
'borso3':"E adesso rispondi sempre.",'prisciani2':"Io non l'avrei detto.",
'prisciani3':"Che cosa hai letto un minuto fa?",'prisciani4':"Non lo sa. Gli serve una memoria. Andate da Marfisa d'Este."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('archivio',0,[(None,V,"Nel 1488 Prisciani scrisse l'elenco dei documenti degli Este.",.7)]),
('monta',0,[v('prisciani0',.5)]),
('parti',0,[v('borso0',.7),v('borso1',1.1),v('prisciani1',.7)]),
('ciclo',0,[(None,V,"Il processore prende un'istruzione, la capisce e la esegue. Poi passa alla prossima.",1.0)]),
('muove',0,[v('borso2',.5),v('paggio0',.9)]),
('sempre',0,[v('borso3',.6),v('prisciani2',.8)]),
('memoria',0,[v('prisciani3',.4),v('prisciani4',1.6)]),
('titolo',4.2,[])]
