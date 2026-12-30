"""Anno 5, film prima della tappa 5-18: tutti parlano insieme (turni e numero di controllo).
Vero: Ethernet nacque allo Xerox PARC nel 1973; la norma IEEE 802.3 del 1983 fu scritta da un gruppo di lavoro. Le prime reti usavano un grosso cavo, spesso giallo: ogni macchina ascoltava prima di parlare, e se due parlavano insieme tacevano e riprovavano dopo un tempo a caso. In fondo a ogni messaggio c'era un numero di controllo. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: il cavo che parla, l'ufficio, il gioco sale/sole (alfabeto italiano di 21 lettere: sale 17+1+10+5=33, sole 17+13+10+5=45), le battute. Sommare le lettere e' una versione semplice del controllo vero."""
B={'alfonsoii0':"Parlano tutti insieme, e non si capisce niente!",
'lettore0':"«Non si legge in Turpin che n'avvenisse»",
'cavo0':"Sono un cavo giallo. Dentro di me parlano tutti, uno per volta.",
'cavo1':"Se partono in due, zitti tutti e due. Poi ognuno aspetta un po', a caso.",
'leonora0':"Ho scritto sale, è arrivato sole. La somma in fondo non torna.",
'leonora1':"Si butta, e si chiede di nuovo. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('coro',0,[v('alfonsoii0',.8)]),
('legge',0,[v('lettore0',.6)]),
('cavo',0,[v('cavo0',.6),(None,V,"1983. Le regole di Ethernet diventano una norma: le ha scritte un gruppo, non una persona sola.",.5)]),
('turni',0,[v('cavo1',.6)]),
('somma',0,[v('leonora0',.6),v('leonora1',.4)]),
('titolo',4.4,[])]
