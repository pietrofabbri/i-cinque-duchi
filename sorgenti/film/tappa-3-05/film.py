"""Anno 3, film prima della tappa 3-5: Pericle e l'ordinamento per inserimento.
Vero: il cantiere del Partenone comincia nel 447 a.C.; la legge del 451 sui cittadini; l'eccezione per il figlio avuto da Aspasia; il nome dell'algoritmo.
Nostro: le battute e i blocchi con i numeri."""
B={'alfonso0':"Stivali nuovi. Vado.",
'lettore0':"Cassa numero undici.",
'lucrezia0':"È marmo. Pesa.",
'pericle0':"Io, Pericle, ricostruisco la rocca di Atene. Ogni pietra ha il suo posto.",
'lettore1':"Arriva una pietra nuova. Le più alte si spostano, e lei entra.",
'lucrezia1':"E io, in che punto entro?",
'pericle1':"Tu non entri. La mia legge chiede padre e madre di Atene.",
'alfonso1':"Che strana regola, per una fila.",
'pericle2':"La prossima cassa è di Platone. Trova un nome fra mille, con dieci domande."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('stivali',0,[v('alfonso0',.8),v('lettore0',1.4),v('lucrezia0',.8)]),
('rocca',0,[v('pericle0',.9),(None,V,"Il cantiere del Partenone comincia nel 447 avanti Cristo.",.4)]),
('fila',0,[v('lettore1',1.0),(None,V,"Si chiama ordinamento per inserimento. Chi entra in fondo costa poco, chi entra in testa sposta tutti.",.5)]),
('punto',0,[v('lucrezia1',.6)]),
('legge',0,[v('pericle1',.5),(None,V,"Anni dopo gli ateniesi fecero un'eccezione: per suo figlio, che aveva la madre straniera.",.5)]),
('regola',0,[v('alfonso1',.5)]),
('missione',0,[v('pericle2',.5)]),
('titolo',4.4,[])]
