"""Anno 5, film prima della tappa 5-28: il foglietto delle istruzioni (IA generativa).
Vero: nel 2018 Timnit Gebru e altri studiosi proposero di accompagnare ogni raccolta di dati con un foglio: chi l'ha fatta, da dove viene, per che cosa va usata. Un modello di linguaggio sceglie la parola che di solito viene dopo; non controlla se la frase e' vera. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: il foglietto che parla, la farmacia dei dati, le percentuali del foglio (inventate), le battute. Timnit Gebru e' viva: la nomina il cartello."""
B={'paggio0':"Ho raccolto tutte le parole che ho trovato. Bastano per un poema?",
'alfonsoii0':"Dipende. Di chi erano?",
'lettore0':"«ma quel c'ha detto, non può far non detto»",
'foglietto0':"Dico chi ha raccolto i dati, dove, e per farne che cosa.",
'foglietto1':"Se manco io, la macchina parla lo stesso. E sembra sicura.",
'leonora0':"Sceglie la parola che viene più spesso. Non sa se è vera.",
'leonora1':"Dove ho tirato a indovinare, lo scrivo. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('parole',0,[v('paggio0',.6),v('alfonsoii0',.4)]),
('legge',0,[v('lettore0',.6)]),
('farmacia',0,[(None,V,"2018. Timnit Gebru e altri studiosi propongono un foglietto delle istruzioni per ogni raccolta di dati.",.6),v('foglietto0',.4)]),
('manca',0,[v('foglietto1',.5)]),
('dopo',0,[v('leonora0',.6)]),
('firma',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
