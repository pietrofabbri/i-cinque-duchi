"""Anno 4, film prima della tappa 4-15: Omero, chi legge e chi esegue (scrivere un interprete).
Vero: i poemi nascono cantati, con formule ripetute come «Achille piede veloce»; non si sa se Omero sia esistito.
Nostro: la visita, le battute."""
B={'ercole0':"Dicono che sei cieco.",
'omero0':"Dicono anche che non esisto.",
'omero1':"Io, Omero, non uso la pagina. Se nessuno canta, il poema tace.",
'omero2':"Mi serve un guerriero: prendo Achille. Poi dico com'è, e che cosa fa.",
'renata0':"Ieri l'hai cantato in un altro modo.",
'omero3':"Le regole erano le stesse.",
'ercole1':"Posto numero quindici. Siamo a metà.",
'lettore0':"C'è un re. Scrive sulle pietre."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('omero0',.6)]),
('chio',0,[v('omero1',.8),(None,V,"Chi cantava univa pezzi imparati a memoria. Molti tornano sempre uguali.",.4)]),
('verso',0,[v('omero2',.9),(None,V,"Un interprete fa così: legge un comando, cerca il pezzo giusto e lo esegue.",.7)]),
('ieri',0,[v('renata0',.6),v('omero3',.8),(None,V,"Se Omero sia esistito, non lo sappiamo.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
