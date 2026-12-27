"""Il film prima della tappa 1-21: Rossetti, le strade false, la pagina che si allunga, un posto a ciascuno."""
B={'rossetti0':"Queste strade non le ho disegnate io.",
'paggio0':"Via Borso, piazza Borso, vicolo Borso. Le ha aggiunte il Lettore.",'borso0':"Vanno tolte.",
'borso1':"La pagina su di me si è allungata. Questa la tengo io.",
'rossetti1':"Il Lettore mette tutto insieme. Io do un posto a ciascuno.",
'rossetti2':"Per togliere le strade false serve la firma del duca Ercole. Lo trovate all'incrocio."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('angolo',0,[(None,V,"Dal 1492 Ferrara si allarga verso nord. Il progetto è di Biagio Rossetti.",.8),v('rossetti0',.5)]),
('pianta',0,[v('paggio0',.9),v('borso0',.7)]),
('tasca',0,[v('borso1',1.2)]),
('posto',0,[v('rossetti1',.6)]),
('sistema',11.5,[(None,V,"Il sistema operativo fa lo stesso con i programmi: dà a ciascuno il suo posto in memoria.",.8)]),
('missione',0,[v('rossetti2',.6)]),
('titolo',4.2,[])]
