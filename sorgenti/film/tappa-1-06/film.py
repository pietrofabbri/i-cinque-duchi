"""Il film prima della tappa 1-6: il MEIS. Qui non c'e' fantasia: niente Macchia, il paggio aspetta fuori, Borso attraversa le sale da solo. Tono sobrio, nessuna battuta."""
B={'borso0':"Chiozzi non sa leggere questo foglio. Qui lo sanno. Entro da solo.",
'narra0':"In ebraico ogni lettera vale anche un numero.",'narra1':"Alef vale uno. Ghimel, tre. Iod, dieci.",
'narra2':"Iod e ghimel insieme fanno tredici.",'narra3':"Lo stesso numero si può scrivere in tanti modi.",
'narra4':"Nel 1275 un decreto ordina di rispettare gli accordi presi con gli ebrei di Ferrara.",
'narra5':"Nel 1492 la Spagna caccia i suoi ebrei. Ercole primo ne invita un gruppo in città.",
'narra6':"Dal 1627 devono vivere nel ghetto. Le porte si chiudono dal tramonto all'alba.",
'narra7':"Nel 1938 i ragazzi ebrei vengono cacciati dalle scuole di tutti.",
'narra8':"Questo museo era un carcere. Nel 1943 ci fu rinchiuso anche lo scrittore Giorgio Bassani.",
'narra9':"Molti ferraresi ebrei furono deportati e non tornarono. In via Mazzini una lapide porta i loro nomi.",
'borso1':"Nel 1275 era signore Obizzo secondo, un mio antenato. Vado da lui."}
F,V='fantasia','vero'
v=lambda k,p=.5,t=None:(k,F if k[0]=='b' else V,t or B[k],p)
QUADRI=[
('soglia',0,[v('borso0',1.2)]),
('lettere',0,[v('narra0',.8),v('narra1',.7)]),
('tredici',0,[v('narra2',.5),v('narra3',.9)]),
('decreto',0,[v('narra4',.7)]),
('spagna',0,[v('narra5',.6,"Nel 1492 la Spagna caccia i suoi ebrei. Ercole I ne invita un gruppo in città.")]),
('ghetto',0,[v('narra6',.6)]),
('scuola',0,[v('narra7',.6)]),
('carcere',0,[v('narra8',.6)]),
('nomi',0,[v('narra9',.9)]),
('esce',0,[v('borso1',1.0,"Nel 1275 era signore Obizzo II, un mio antenato. Vado da lui.")]),
('titolo',4.2,[])]
