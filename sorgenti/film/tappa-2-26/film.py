"""Anno 2, film prima della tappa 2-26: Lucrezia Borgia, le voci e il dado. Venti persone che ripetono la stessa voce contano come una fonte sola.
Il dado: cento lanci inventati ma possibili. Giusto: 17,15,18,16,19,15. Truccato: 9,11,10,8,12,50. In tutti e due la somma e' 100.
Vero: Lucrezia arriva a Ferrara nel 1502, sposa di Alfonso d'Este. L'accusa dei veleni circola ancora, senza prove."""
B={'lucrezia0':"Venti persone dicono che sono un'avvelenatrice.",
'ercoleprimo0':"Venti? Allora è vero.",
'isabella0':"E a loro chi l'ha detto?",
'lucrezia1':"A tutte e venti, la stessa persona.",
'ercoleprimo1':"Il mio dado però fa spesso sei. Sono fortunato.",
'isabella1':"L'ho lanciato cento volte. Il sei esce cinquanta volte. È truccato.",
'lucrezia2':"Giustiniano ha messo mille leggi in un libro solo. Provate a trovarne una."}
F,V,R='fantasia','vero','racconta'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('sala',0,[(None,V,"Lucrezia Borgia arriva a Ferrara nel 1502, sposa di Alfonso d'Este.",.7)]),
('accusa',0,[v('lucrezia0',.6),v('ercoleprimo0',.5)]),
('venti',0,[v('isabella0',.6),v('lucrezia1',1.6),(None,R,"Si racconta che avvelenasse i nemici. Non ci sono prove.",.4)]),
('fortuna',0,[v('ercoleprimo1',.5)]),
('dadi',0,[v('isabella1',.7)]),
('missione',0,[v('lucrezia2',.5)]),
('titolo',4.4,[])]
