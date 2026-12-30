"""Anno 5, film prima della tappa 5-15: una cifra su un assegno (controllare e trovare).
Vero: negli anni Novanta Yann LeCun e i suoi colleghi, in New Jersey, costruirono reti neurali che leggevano le cifre scritte a mano sugli assegni. Dividere sacchi di peso diverso in mucchi uguali e' un problema facile da controllare e, in generale, difficile da risolvere. Quindici sacchi su tre carri: 3 alla 15 prove, 14.348.907, cioe' 166 giorni a una al secondo; con trenta sacchi, sei milioni e mezzo di anni. Il verso e' di Ariosto, Orlando furioso, canto IV, ottava 30.
Nostro: il sette che parla, i sacchi, le battute. Yann LeCun e' vivo: lo nomina il cartello. Lui non c'entra con P e NP: il sette fa da ponte."""
B={'leonora0':"Quindici sacchi, tre carri. Ogni carro deve pesare uguale.",
'paggio0':"Trovato! Ci ho messo tutta la notte.",
'lettore0':"«Disio d'onore e suo fiero destino»",
'cifra0':"Io sono un sette, scritto di fretta su un assegno.",
'cifra1':"Mi guarda a quadretti, prova, sbaglia, corregge. Adesso mi riconosce.",
'leonora1':"Controllo i tre mucchi: cento, cento, cento. Un attimo.",
'leonora2':"Provarli tutti: cinque mesi. Con trenta sacchi, milioni di anni. Firmo questo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('sacchi',0,[v('leonora0',.6),v('paggio0',.5)]),
('legge',0,[v('lettore0',.6)]),
('nastro',0,[(None,V,"New Jersey, anni Novanta. Yann LeCun e i suoi colleghi insegnano a una macchina a leggere gli assegni.",.7),v('cifra0',.5)]),
('quadretti',0,[v('cifra1',.6)]),
('bilancia',0,[v('leonora1',.6),v('leonora2',.6)]),
('titolo',4.4,[])]
