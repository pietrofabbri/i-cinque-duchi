"""Anno 4, film prima della tappa 4-28: George Orwell (un testo che diventa un ordine).
Vero: 1984 esce nel 1949; nel romanzo il protagonista riscrive i vecchi giornali in un ministero. L'SQL injection e' un attacco vero ai programmi.
Nostro: la visita, le battute; la richiesta alla macchina e' semplificata in italiano."""
B={'ercole0':"Scrivi un nome, e la macchina lo cerca.",
'orwell0':"Un nome qualsiasi? Pericoloso.",
'orwell1':"Nel mio romanzo un ministero riscrive i giornali di ieri.",
'orwell2':"Al posto del nome scrivo: Anna, poi cancella tutto.",
'orwell3':"La macchina non vede la differenza. Obbedisce.",
'renata0':"Come si ferma?",
'orwell4':"Quello che scrivo resta in una scatola chiusa. È un testo da cercare, e basta.",
'ercole1':"Posto numero ventotto. Il registro è ancora intero.",
'lettore0':"C'è una scienziata. Non toccate il suo quaderno."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('orwell0',.4)]),
('ministero',0,[v('orwell1',.8),(None,V,"Londra. George Orwell pubblica il romanzo 1984 nel 1949.",.5)]),
('frase',0,[v('orwell2',.9),v('orwell3',.6),(None,V,"Questo attacco si chiama SQL injection: un testo diventa un comando.",.8)]),
('riparo',0,[v('renata0',.5),v('orwell4',.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
