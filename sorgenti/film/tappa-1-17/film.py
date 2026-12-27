"""Il film prima della tappa 1-17: il Lettore dimentica quando si spegne. La memoria che non si svuota cambia una parola di Tasso."""
B={'marfisa0':"Io, Marfisa d'Este, dormo poco. Entrate, c'è la minestra.",
'marfisa1':"Fategli leggere questo verso.",
'borso0':"Stanotte faccio la guardia io.",
'paggio0':"Ha dimenticato tutto. Gli monto una memoria che non si svuota.",
'marfisa2':"Una parola è diversa.",'borso1':"Avrete sentito male.",
'marfisa3':"Ho sentito benissimo. Il verso è di Tasso. Lo tengono chiuso a Sant'Anna.",'marfisa4':"Andate a chiedergli la parola giusta."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('casa',0,[(None,V,'Nel 1598 gli Este lasciarono Ferrara. Marfisa rimase.',.7),v('marfisa0',.5)]),
('verso',0,[v('marfisa1',.5),(None,V,'È il primo verso della Gerusalemme liberata.',1.5)]),
('guardia',0,[v('borso0',.6)]),
('spento',0,[(None,V,'Quando il computer si spegne, la memoria RAM si svuota. Il disco conserva tutto.',.8)]),
('alba',0,[v('paggio0',.5)]),
('diversa',0,[v('marfisa2',2.2),v('borso1',.5)]),
('missione',0,[v('marfisa3',.4),v('marfisa4',.4)]),
('titolo',4.2,[])]
