"""Anno 5, film prima della tappa 5-29: scrivere prima, guardare dopo (metodo scientifico).
Vero: nel 2020 AlphaFold, il programma costruito a Londra da John Jumper, Demis Hassabis e molti altri, previde la forma di tante proteine in una prova alla cieca: le forme vere erano gia' state misurate, ma tenute nascoste fino alla fine. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: la proteina che parla, disegnata come una collana di 46 perle, il laboratorio, le forme del foglio, le battute. Hassabis e Jumper sono vivi: li nomina il cartello."""
B={'alfonsoii0':"La collana si annoda sempre allo stesso modo. Perché?",
'leonora0':"Che si annoda lo so prevedere. Il perché, ancora no.",
'lettore0':"«Tutti cercando il van, tutti gli dánno»",
'collana0':"Sono una proteina: una collana lunghissima, che si piega da sola.",
'collana1':"Per trovare la mia forma ci volevano anni. Il programma la indovina quasi sempre.",
'leonora1':"Prima scrivo la previsione. Poi guardo. Se non torna, cambio idea. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('nodo',0,[v('alfonsoii0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('perle',0,[v('collana0',.6),(None,V,"Londra, 2020. Demis Hassabis, John Jumper e altri fanno una prova alla cieca: le forme vere restano nascoste fino alla fine.",.5)]),
('forma',0,[v('collana1',.5)]),
('busta',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
