"""Anno 4, film prima della tappa 4-8: Linneo e le caselle (diagramma delle classi).
Vero: Linneo insegna a Uppsala e cura il giardino botanico; nel 1753 «Species plantarum» da' a circa seimila piante un nome di due parole; divide anche gli esseri umani in gruppi e attribuisce loro caratteri: un giudizio, non una descrizione.
Nostro: la visita, le battute, il disegno."""
B={'ercole0':"Che pianta è?",
'linneo0':"Conta le parti del fiore, e ti dico il nome.",
'linneo1':"Io, Linneo, do a ogni pianta un nome di due parole. Così ci capiamo tutti.",
'linneo2':"Una casella per ogni gruppo. Dentro, quello che serve a riconoscerlo. Poi le linee.",
'linneo3':"Ho messo in caselle anche le persone.",
'renata0':"Quello non è un disegno. È un giudizio.",
'ercole1':"Teniamo le piante. Posto numero otto.",
'lettore0':"C'è una carovana. Viene dal deserto."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('linneo0',.5)]),
('giardino',0,[v('linneo1',.8),(None,V,"Nel 1753 pubblica un libro con i nomi di circa seimila piante.",.4)]),
('caselle',0,[v('linneo2',.8),(None,V,"Chi progetta un programma fa lo stesso disegno: il diagramma delle classi.",.7)]),
('giudizio',0,[v('linneo3',.6),v('renata0',.6),(None,V,"Linneo divise gli esseri umani in gruppi. Sbagliava: le razze umane non esistono.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
