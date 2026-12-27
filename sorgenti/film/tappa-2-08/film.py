"""Anno 2, film prima della tappa 2-8: Leonardo a Milano. La scrittura allo specchio; il linguaggio di programmazione che non perdona una lettera.
Leonardo a Milano dal 1482; Beatrice d'Este, figlia di Ercole I, sposa Ludovico Sforza nel 1491. In Python print scrive a schermo; prnt da' errore (NameError)."""
B={'leonardo0':"Scrivo con la sinistra, da destra a sinistra.",'isabella0':"Allo specchio si legge!",
'ercoleprimo0':"Lettore, esegui!",'lettore0':"Non capisco.",
'isabella1':"Gli parlo nella sua lingua.",'lettore1':"Non capisco.",'isabella2':"Ho saltato una lettera.",'lettore2':"Ciao.",
'leonardo1':"Tuo padre avrebbe capito lo stesso.",'ercoleprimo1':"Forse, con fatica.",
'leonardo2':"Andate a Roma, da Cicerone. Aspetta una lettera che non arriva mai."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('castello',0,[(None,V,"Dal 1482 Leonardo lavora a Milano per Ludovico Sforza. Ludovico sposerà Beatrice, la sorella di Isabella.",.7),v('leonardo0',.5)]),
('specchio',0,[v('isabella0',2.2)]),
('esegui',0,[v('ercoleprimo0',.4),v('lettore0',.6)]),
('lingua',0,[v('isabella1',.4),v('lettore1',1.2),v('isabella2',.7),v('lettore2',1.0)]),
('regola',0,[(None,V,"Python è un linguaggio di programmazione: «print» gli dice di scrivere. Se manca una lettera, si ferma.",.4)]),
('padre',0,[v('leonardo1',.5),v('ercoleprimo1',.6)]),
('missione',0,[v('leonardo2',.6)]),
('titolo',4.4,[])]
