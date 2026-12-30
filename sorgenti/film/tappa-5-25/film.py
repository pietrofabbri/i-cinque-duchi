"""Anno 5, film prima della tappa 5-25: largo non vuol dire vicino (banda e latenza).
Vero: nel 1950 Claude Shannon, ai laboratori Bell nel New Jersey, costrui' un topo di legno coi baffi di rame che cercava l'uscita in un labirinto di 25 caselle; la memoria stava nei rele' sotto il piano. Al secondo giro andava dritto. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: la strada disegnata, i due tubi, le battute."""
B={'alfonsoii0':"L'acqua della fontana arriva tardi. Fate un tubo più largo!",
'leonora0':"Ne arriva di più. Ma la prima goccia ci mette lo stesso tempo.",
'lettore0':"«Lesse la carta quattro volte e sei»",
'shannon0':"La prima volta il mio topo prova tutte le strade, e si sbaglia.",
'shannon1':"La seconda va dritto. Però la memoria non è sua: sta sotto il tavolo.",
'leonora1':"Largo dice quanta acqua. Lungo dice quando. Firmo tutti e due."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('fontana',0,[v('alfonsoii0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('topo',0,[(None,V,"New Jersey, 1950. Claude Shannon costruisce un topo di legno che cerca l'uscita di un labirinto.",.6),v('shannon0',.4)]),
('dritto',0,[v('shannon1',.5)]),
('tubi',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
