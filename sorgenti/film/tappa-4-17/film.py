"""Anno 4, film prima della tappa 4-17: Ambedkar e la vasca di Mahad (entita', attributi, relazioni).
Vero: marzo 1927, Mahad: migliaia di persone vanno alla vasca pubblica Chavdar, che il comune aveva aperto a tutti, e bevono. Ambedkar guida poi il gruppo che scrive la Costituzione dell'India (1950), che vieta l'intoccabilita'.
Nostro: la visita, le battute."""
B={'ercole0':"È solo un bicchiere d'acqua.",
'ambedkar0':"Quand'ero bambino, a scuola, non potevo toccarla.",
'ambedkar1':"Io, Ambedkar, scendo questi gradini e bevo. Dietro di me ci sono migliaia di persone.",
'ambedkar2':"Una persona beve da una vasca. Qualcuno ha aggiunto: solo se è nata nella famiglia giusta. Questa riga la tolgo.",
'renata0':"E se la regola è già scritta?",
'ambedkar3':"Se ne scrive un'altra, più forte.",
'ercole1':"Posto numero diciassette. Un bicchiere.",
'lettore0':"C'è un sultano. Dice che il foglio è piccolo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('ambedkar0',.6)]),
('vasca',0,[(None,V,"India, 1927. Il comune ha aperto la vasca a tutti. A molti è vietata lo stesso.",.7),v('ambedkar1',.5)]),
('riga',0,[v('ambedkar2',.9),(None,V,"Persona e vasca sono entità. Beve è la relazione. Dov'è nata è un attributo.",.7)]),
('legge',0,[v('renata0',.6),v('ambedkar3',.6),(None,V,"Nel 1950 la Costituzione dell'India vieta di escludere così le persone. Lui ha guidato chi l'ha scritta.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
