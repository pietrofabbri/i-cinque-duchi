"""Anno 5, film prima della tappa 5-19: un indirizzo sulla schiena (messaggi a pezzi).
Vero: dal 1965 Donald Davies, al National Physical Laboratory di Teddington, vicino a Londra, penso' a messaggi tagliati in pezzi con un indirizzo ciascuno, e scelse la parola packet, pacchetto; negli stessi anni ci arrivo' anche Paul Baran negli Stati Uniti. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: il pacchetto che parla, il laboratorio disegnato come un ufficio postale, le tende numerate, le battute. Davies non compare: lo nomina il cartello."""
B={'paggio0':"La tenda dodici della fila tre? O la tre della dodici? Mi perdo sempre.",
'lettore0':"«Venne Rinaldo a Montalbano, e quivi»",
'pacchetto0':"Sono un pezzo di messaggio. Sulla schiena ho l'indirizzo.",
'pacchetto1':"Partiamo in ordine sparso, per strade diverse. All'arrivo ci rimettono in fila.",
'leonora0':"Il primo numero dice la fila. Il secondo dice la tenda.",
'leonora1':"Trenta consegne, al massimo due sbagli. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('perso',0,[v('paggio0',.8)]),
('legge',0,[v('lettore0',.6)]),
('corsie',0,[(None,V,"Vicino a Londra, 1965. Donald Davies taglia i messaggi a pezzi e li chiama pacchetti.",.6),v('pacchetto0',.4)]),
('strade',0,[v('pacchetto1',.6)]),
('indirizzo',0,[v('leonora0',.6),v('leonora1',.4)]),
('titolo',4.4,[])]
