"""Anno 3, film prima della tappa 3-9: Alessandro e l'ordinamento per fusione.
Vero: muore a Babilonia nel 323 a.C.; i generali si dividono l'impero; tre secoli dopo buona parte e' di Roma (l'Oriente no, e' dei Parti); per mille pezzi la fusione fa circa diecimila confronti, l'altro metodo circa mezzo milione.
Nostro: le battute e i numeri sui pezzi."""
B={'alfonso0':"Piano. Se Lucrezia dorme, parto.",
'lucrezia0':"Buongiorno, Alfonso.",
'lettore0':"Cassa numero diciassette.",
'alessandro0':"Io, Alessandro, ho preso un impero in dieci anni.",
'lettore1':"Divido a metà, finché resta un pezzo solo. Poi li rimetto insieme, in ordine.",
'lucrezia1':"E l'impero, chi l'ha rimesso insieme?",
'alessandro1':"La prossima volta non arriva nessuna cassa. Tocca ad Alfonso."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('piano',0,[v('alfonso0',.8),v('lucrezia0',.9),v('lettore0',1.5)]),
('cortile',0,[v('alessandro0',.9),(None,V,"Alessandro muore a Babilonia nel 323 avanti Cristo. I suoi generali si dividono tutto.",.4)]),
('fusione',0,[v('lettore1',.9),(None,V,"Si chiama ordinamento per fusione. Con mille pezzi, mezzo milione di confronti diventano circa diecimila.",.5)]),
('insieme',0,[v('lucrezia1',.5),(None,V,"Nessuno dei suoi generali. Tre secoli dopo, buona parte era di Roma.",.5)]),
('missione',0,[v('alessandro1',.5)]),
('titolo',4.4,[])]
