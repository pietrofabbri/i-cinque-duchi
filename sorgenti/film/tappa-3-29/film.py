"""Anno 3, film prima della tappa 3-29: i tipografi di Roma, chi puo' copiare e chi puo' leggere.
Vero: i privilegi di stampa davano a uno solo, per alcuni anni, il diritto di stampare un libro (Aldo e Ariosto ne chiesero); l'Indice dei libri proibiti esce a Roma nel 1559; una licenza dice che cosa si puo' fare con un'opera.
Nostro: il tipografo, le battute, la piazza."""
B={'alfonso0':"Su ogni cassa scrivo: è mia.",
'lucrezia0':"Ma le ha mandate qualcun altro.",
'lettore0':"Cassa numero venticinque.",
'tipografo0':"Io stampo con privilegio. Per dieci anni questo libro lo posso stampare solo io.",
'lettore1':"Oggi puoi scriverlo tu, accanto a quello che fai. Copialo. Cambialo. Ma metti il mio nome.",
'tipografo1':"Questo invece è proibito. Lo leggono in tanti.",
'tipografo2':"L'ultima cassa viene da Mantova. Dentro c'è l'elenco di tutte le altre."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('mia',0,[v('alfonso0',.8),v('lucrezia0',.6),v('lettore0',1.4)]),
('campo',0,[v('tipografo0',.8),(None,V,"Il privilegio lo dava il papa, o il governo di una città. Si scriveva sulla prima pagina.",.4)]),
('licenza',0,[v('lettore1',.7),(None,V,"Queste regole si chiamano licenza.",.6)]),
('proibito',0,[v('tipografo1',.8),(None,V,"Nel 1559 Roma pubblica un elenco di libri vietati. Molti continuano a girare di nascosto.",.5)]),
('missione',0,[v('tipografo2',.5)]),
('titolo',4.4,[])]
