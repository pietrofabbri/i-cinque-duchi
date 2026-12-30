"""Anno 5, film prima della tappa 5-17: una lettera e tre corrieri (reti diverse, un solo messaggio).
Vero: il 22 novembre 1977 un furgone grigio dello SRI, in California, mando' messaggi via radio mentre viaggiava; passarono per tre reti diverse, radio, satellite e linee telefoniche, con il metodo pensato da Vint Cerf e Bob Kahn. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: il furgone che parla, la baia semplificata, i tre corrieri, le battute. Cerf e Kahn sono vivi: li nomina il cartello."""
B={'alfonsoii0':"Scrivi a Modena, a Venezia, a Bologna. Subito!",
'leonora0':"A Venezia si va in barca, a Bologna a cavallo. La lettera è la stessa.",
'lettore0':"«Non è finto il destrier, ma naturale»",
'furgone0':"Correvo sull'autostrada, e intanto mandavo un messaggio.",
'furgone1':"Una busta dentro un'altra busta. Ogni rete legge solo la sua.",
'leonora1':"Tre corrieri, una lettera. Arriva domani, più o meno un giorno. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('ordine',0,[v('alfonsoii0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('strada',0,[(None,V,"California, 1977. Con il metodo di Vint Cerf e Bob Kahn, un messaggio passa per radio, satellite e telefono.",.6),v('furgone0',.4)]),
('buste',0,[v('furgone1',.6)]),
('firma',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
