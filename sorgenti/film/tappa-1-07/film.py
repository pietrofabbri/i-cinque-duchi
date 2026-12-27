"""Il film prima della tappa 1-7: Borso ritrova la sua statua senza nome; Obizzo II cerca nei registri e litiga con lui su quanto vale un chilo."""
B={'borso0':"Quello seduto lassù sono io. Che bella posa!",'paggio0':"Sulla base, però, il tuo nome non c'è.",
'borso1':"Andiamo subito alla mia pagina!",'paggio1':"È l'ultima. Prima vengono gli altri.",
'obizzo0':"Io, Obizzo, governo Ferrara da quando avevo diciassette anni.",
'borso2':"Cerchiamo un decreto del 1275.",'obizzo1':"Eccolo. Le cose importanti le faccio scrivere.",
'obizzo2':"Per copiare tutto, quanto spazio ci vuole?",'borso3':"Più o meno un chilo.",
'obizzo3':"Cioè mille.",'borso4':"No, milleventiquattro!",
'obizzo4':"La Macchia mangia i nomi. I miei registri li voglio sotto chiave.",
'obizzo5':"Al Castello c'è Alfonso. Fonde cannoni, saprà fare una cassa.",'borso5':"E il bronzo dove lo trova?",'obizzo6':"Dalle statue."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('statua',0,[v('borso0',.9),v('paggio0',.9)]),
('base',0,[(None,V,'La statua di Borso fu fusa nel 1796 per fare cannoni. Questa è una copia del 1927.',.4),v('borso1',.6),v('paggio1',.7)]),
('pagina',4.0,[]),
('registri',0,[(None,V,"Obizzo II d'Este diventa signore di Ferrara nel 1264. Governa fino al 1293.",.4),v('obizzo0',.8)]),
('decreto',0,[v('borso2',.5),v('obizzo1',1.0)]),
('spazio',0,[v('obizzo2',.6),v('borso3',.8)]),
('chilo',0,[v('obizzo3',.6),v('borso4',1.3)]),
('macchia',0,[v('obizzo4',1.0)]),
('alfonso',0,[v('obizzo5',.6),v('borso5',.6),v('obizzo6',1.2)]),
('titolo',4.2,[])]
