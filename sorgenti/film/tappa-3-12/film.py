"""Anno 3, film prima della tappa 3-12: Alcuino e il formato CSV.
Vero: Alcuino guida la scuola di palazzo di Carlo Magno e nel 799 gli scrive che i copisti trascurano i punti; il Capitulare de villis chiede ai fattori un elenco annuale, galline e uova comprese; come funziona un file CSV.
Nostro: le battute, la riga di Tours e i suoi numeri. Le virgole come separatore di caselle sono di oggi, non di Alcuino."""
B={'alfonso0':"Mi nascondo dietro la cassa e poi esco.",
'lucrezia0':"Si vede la barba.",
'lettore0':"Cassa numero otto.",
'alcuino0':"Io, Alcuino, ho diretto la scuola di Carlo Magno. I miei copisti dimenticano i punti.",
'lettore1':"Ogni virgola separa due caselle. Qui ce n'è una di troppo, e tutto si sposta.",
'lucrezia1':"Quaranta vescovi a Tours?",
'alfonso1':"Erano galline.",
'alcuino1':"La prossima cassa viene da Milano. Leonardo ha disegnato un cavallo troppo grande."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('dietro',0,[v('alfonso0',.8),v('lucrezia0',.7),v('lettore0',.7)]),
('palatina',0,[v('alcuino0',.8),(None,V,"Lo scrive davvero a Carlo, nel 799. E nelle terre del re si contano anche le galline.",.4)]),
('virgola',0,[v('lettore1',.8)]),
('vescovi',0,[v('lucrezia1',.5),v('alfonso1',.6)]),
('virgolette',0,[(None,V,"Questo tipo di file si chiama CSV. Se una virgola fa parte del testo, il testo va tra virgolette.",.6)]),
('missione',0,[v('alcuino1',.5)]),
('titolo',4.4,[])]
