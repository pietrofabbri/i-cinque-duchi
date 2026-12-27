"""Anno 2, film prima della tappa 2-7: Cincinnato al suo campo. Un solco dopo l'altro finche' il campo e' finito; il Lettore senza la regola per fermarsi ara anche la strada.
La chiamata del Senato nel 458 avanti Cristo, i messaggeri che lo trovano al lavoro, il comando lasciato dopo sedici giorni: Livio, III, 26-29. Il campo, per Livio, era appena fuori Roma, oltre il Tevere; il teatro di Tuscolo sullo sfondo e' una scelta nostra, perche' la tappa e' li'."""
B={'cincinnato0':"Prima finisco il campo. Poi vengo.",
'cincinnato1':"Finché c'è campo: fai un solco, torna indietro, spostati di un passo.",
'ercoleprimo0':"Lettore, ara!",'isabella0':"Ha arato anche la strada!",'ercoleprimo1':"Fermati!",'lettore0':"Nessuno mi ha detto quando.",
'cincinnato2':"Avevo finito. Sono tornato a casa.",
'cincinnato3':"Andate a Milano, da Leonardo. Scrive al contrario: vedete se il Lettore lo capisce."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('campo',0,[(None,V,"Nel 458 avanti Cristo Roma è in pericolo e il Senato chiama Cincinnato. I messaggeri lo trovano che lavora il campo.",.7),v('cincinnato0',.5)]),
('solchi',0,[v('cincinnato1',.5)]),
('ordine',0,[v('ercoleprimo0',.5)]),
('strada',0,[v('isabella0',3.0)]),
('basta',0,[v('ercoleprimo1',.4),v('lettore0',.6)]),
('ciclo',0,[(None,V,"Ripetere gli stessi passi si chiama ciclo. Ogni ciclo ha bisogno di una regola per fermarsi.",.5)]),
('casa',0,[(None,V,"Cincinnato vince la guerra. Dopo sedici giorni lascia il comando.",.5),v('cincinnato2',.5)]),
('missione',0,[v('cincinnato3',.6)]),
('titolo',4.4,[])]
