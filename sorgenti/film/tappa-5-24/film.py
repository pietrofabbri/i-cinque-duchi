"""Anno 5, film prima della tappa 5-24: il lucchetto aperto (chiave pubblica).
Vero: nel 1970 James Ellis, che lavorava per i servizi inglesi a Cheltenham, scrisse che si puo' mandare un messaggio segreto senza essersi mai scambiati una chiave. Il lavoro era segreto: fu raccontato in pubblico nel dicembre 1997, poche settimane dopo la sua morte. Altri ci arrivarono per conto loro negli anni Settanta. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
I numeri sono giusti ma piccolissimi: 33 = 3 per 11, esponente pubblico 3, privato 7. 4 alla terza e' 64, resto 31 nella divisione per 33; 31 alla settima da' resto 4. Con numeri cosi' piccoli chiunque trova il 7: quelli veri hanno centinaia di cifre.
Nostro: il lucchetto che parla, l'ufficio, le battute. Ellis non compare: lo nomina il cartello."""
B={'alfonsoii0':"Come mando la chiave a Modena, se rubano la borsa al corriere?",
'leonora0':"Non la mandi.",
'lettore0':"«Arïodante ardea per tutto il core»",
'lucchetto0':"Sono un lucchetto aperto. Di me girano mille copie uguali.",
'lucchetto1':"Chiunque mi può chiudere. La chiave resta a casa, con chi mi ha fatto.",
'leonora1':"Trentatré e tre li dico a tutti. Il sette lo tengo per me.",
'leonora2':"Sicuro, finché nessuno trova un modo più svelto. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('chiave',0,[v('alfonsoii0',.6),v('leonora0',.4)]),
('legge',0,[v('lettore0',.6)]),
('ufficio',0,[(None,V,"Cheltenham, 1970. James Ellis ha un'idea per i messaggi segreti. Resta nascosta fino al 1997.",.6),v('lucchetto0',.4)]),
('scatto',0,[v('lucchetto1',.5)]),
('numeri',0,[v('leonora1',.6)]),
('firma',0,[v('leonora2',.6)]),
('titolo',4.4,[])]
