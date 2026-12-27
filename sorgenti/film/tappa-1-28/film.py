"""Il film prima della tappa 1-28: Giorgio Bassani. Qui non c'e' fantasia: niente Macchia, il paggio aspetta fuori con il registro. Borso si ferma davanti alla tomba; il resto e' la vita di Bassani."""
B={'borso0':"Il registro resta fuori. Entro da solo.",
'narra0':"Giorgio Bassani è sepolto qui, nel cimitero ebraico. È uno scrittore, cresciuto a Ferrara.",
'narra1':"Da ragazzo gioca a tennis. Uno dei suoi avversari è Michelangelo Antonioni.",
'narra2':"Nel 1938 le leggi razziali cacciano gli ebrei dalle scuole pubbliche e da molti lavori.",
'narra3':"Bassani insegna ai ragazzi espulsi, nella scuola ebraica di via Vignatagliata.",
'narra4':"Nel 1943 lo chiudono in carcere, perché è antifascista.",
'narra5':"Nel 1962 pubblica «Il giardino dei Finzi-Contini». È la storia di una famiglia ebrea di Ferrara, che non torna dai campi.",
'narra6':"Nel 1970 diventa un film. A Bassani non piace come racconta la storia, e chiede di togliere il suo nome.",
'borso1':"Antonioni è diventato regista. Gli chiederò come si capisce se una storia è raccontata bene."}
F,V='fantasia','vero'
v=lambda k,p=.5,t=None:(k,F if k[0]=='b' else V,t or B[k],p)
QUADRI=[
('porta',0,[v('borso0',1.0)]),
('tomba',0,[v('narra0',.9)]),
('tennis',0,[v('narra1',.6)]),
('leggi',0,[v('narra2',.7)]),
('scuola',0,[v('narra3',.6)]),
('carcere',0,[v('narra4',.7)]),
('libro',0,[v('narra5',.8)]),
('cinema',0,[v('narra6',.7)]),
('esce',0,[v('borso1',.9)]),
('titolo',4.2,[])]
