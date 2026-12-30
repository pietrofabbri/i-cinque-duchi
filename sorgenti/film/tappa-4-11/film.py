"""Anno 4, film prima della tappa 4-11: Al-Khwarizmi, una regola per chi non lo conosce (interprete).
Vero: lavora a Baghdad nella prima meta' del IX secolo; scrive un libro di algebra per eredita', commerci e terreni; dal suo nome latinizzato viene «algoritmo». I numeri della regola (10 e 39) sono quelli di un suo esempio famoso.
Nostro: la visita, le battute."""
B={'ercole0':"Che cosa scrivi?",
'khwarizmi0':"Una regola. Chi la legge fa il conto senza di me.",
'khwarizmi1':"Io, Al-Khwarizmi, lavoro a Baghdad. Scrivo per chi divide eredità e terreni.",
'khwarizmi2':"Leggi una riga, e la esegui. Poi passi a quella dopo.",
'renata0':"E se una riga è sbagliata?",
'khwarizmi3':"La esegui lo stesso.",
'ercole1':"Allora si rilegge due volte. Posto numero undici.",
'lettore0':"C'è un maestro. Dietro ha gli allievi."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('khwarizmi0',.5)]),
('baghdad',0,[v('khwarizmi1',.8),(None,V,"Il suo nome, scritto in latino, è diventato una parola: algoritmo.",.4)]),
('regola',0,[v('khwarizmi2',.8),(None,V,"Un programma che legge una riga e la esegue subito si chiama interprete.",1.9)]),
('errore',0,[v('renata0',.6),v('khwarizmi3',.9)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
