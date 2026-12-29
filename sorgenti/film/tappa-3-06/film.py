"""Anno 3, film prima della tappa 3-6: Platone e la ricerca a metà.
Vero: l'Accademia, scuola di Platone, in un bosco di ulivi fuori dalle mura; dieci dimezzamenti bastano per mille nomi (2 alla decima fa 1024); la ricerca funziona solo su un elenco in ordine.
Nostro: le battute e l'elenco. Il metodo non e' di Platone: lui parla di dividere una linea in due parti, e il legame lo facciamo noi."""
B={'alfonso0':"Guanti, cappello, e vado.",
'lettore0':"Cassa numero ventisei.",
'lucrezia0':"Un elenco di mille nomi.",
'platone0':"Io, Platone, insegno in un bosco di ulivi. Faccio molte domande.",
'platone1':"Cerca un nome. Apri a metà. Viene prima o dopo?",
'alfonso1':"I fogli li ho mischiati io.",
'lettore1':"Allora non trovo più niente.",
'lucrezia1':"Dieci domande, ma prima mille nomi da mettere in fila.",
'platone2':"La prossima cassa viene da Ravenna. Belisario conta i passi dei soldati."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('guanti',0,[v('alfonso0',.8),v('lettore0',1.4),v('lucrezia0',.8)]),
('bosco',0,[v('platone0',.9),(None,V,"La scuola di Platone si chiamava Accademia, dal nome del bosco.",.4)]),
('mille',0,[v('platone1',.7),(None,V,"Ogni domanda toglie metà dei nomi. Per mille nomi ne bastano dieci.",.5)]),
('mischiati',0,[v('alfonso1',.7),v('lettore1',.7),(None,V,"La ricerca a metà funziona solo se l'elenco è in ordine.",.4)]),
('fila',0,[v('lucrezia1',.5)]),
('missione',0,[v('platone2',.5)]),
('titolo',4.4,[])]
