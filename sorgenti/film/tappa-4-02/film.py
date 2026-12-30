"""Anno 4, film prima della tappa 4-2: la carovana di Ibn Battuta, la fila e il mucchio.
Vero: Ibn Battuta parte da Tangeri nel 1325, a ventun anni, per andare alla Mecca; torna in Marocco nel 1349; il suo viaggio lo detta a uno scrittore. Coda e pila sono due modi di tenere in ordine i dati.
Nostro: i cammelli alla porta di Ercole, le battute."""
B={'lettore0':"Ci sono dodici cammelli davanti alla porta.",
'ercole0':"Uno alla volta. Chi è arrivato prima entra prima.",
'battuta0':"Io, Ibn Battuta, volevo andare alla Mecca e tornare. Sono stato via ventiquattro anni.",
'battuta1':"Al pozzo si sta in fila: il primo arrivato beve per primo.",
'battuta2':"Con i sacchi è il contrario. Scarico per primo l'ultimo che ho messo.",
'renata0':"E se un cammello si perde?",
'battuta3':"La fila si chiude. Nessuno vede il buco.",
'ercole1':"Allora prima li conto. Posto numero due.",
'lettore1':"Adesso bussa un imperatore. Vuole misurare la porta."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('lettore0',.8),v('ercole0',.5)]),
('cairo',0,[v('battuta0',.8),(None,V,"Ibn Battuta parte da Tangeri nel 1325, a ventun anni. Torna in Marocco nel 1349.",.4)]),
('coda',0,[v('battuta1',.7)]),
('pila',0,[v('battuta2',.7),(None,V,"In informatica la fila si chiama coda. Il mucchio si chiama pila.",.6)]),
('perso',0,[v('renata0',.6),v('battuta3',.7)]),
('posto',0,[v('ercole1',.7),v('lettore1',1.0)]),
('titolo',4.4,[])]
