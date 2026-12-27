"""Il film prima della tappa 1-24: l'appello di Tancredi Mosti, due nomi in piu', i permessi e le copie."""
B={'mosti0':"Nel mio elenco ci sono due nomi in più.",
'mosti1':"Borso d'Este, eroe di Vicenza.",'mosti2':"E quest'altro chi è?",'paggio0':"Sono io, presente!",
'mosti3':"Chi è scritto qui è partito davvero. Qualcuno non è tornato.",
'borso0':"I nomi li ha aggiunti il Lettore. Ha scritto anche questa pagina, e io l'ho nascosta.",'paggio1':"A me ha dato un nome.",
'mosti4':"In questo «Orlando furioso» ci sono canti che nessuno conosce.",'mosti5':"Portatelo ad Ariosto: ci dirà se sono suoi."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('appello',0,[(None,V,"Nell'aprile del 1848 Tancredi Mosti parte da Ferrara con i volontari: i Bersaglieri del Po.",.8),v('mosti0',.5)]),
('nomi',0,[v('mosti1',.9),v('mosti2',.6),v('paggio0',.9)]),
('davvero',0,[v('mosti3',.8)]),
('verita',0,[v('borso0',.7),v('paggio1',.8)]),
('permessi',12.0,[(None,V,"Il permesso dice chi può leggere un file e chi può scriverlo. La copia salva le pagine buone.",.8)]),
('missione',0,[v('mosti4',.7),v('mosti5',.5)]),
('titolo',4.2,[])]
