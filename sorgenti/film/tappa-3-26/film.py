"""Anno 3, film prima della tappa 3-26: William Caxton e la pagina che si adatta.
Vero: Caxton apre la prima stamperia inglese a Westminster nel 1476; nel prologo dell'Eneydos (1490) racconta del mercante che chiede delle uova e della donna che risponde di non parlare francese, perche' lei diceva eyren e lui egges; una pagina web puo' cambiare disposizione con la larghezza dello schermo.
Nostro: le battute."""
B={'alfonso0':"La carta non entra nella valigia.",
'lucrezia0':"Prova a piegarla.",
'lettore0':"Cassa numero due.",
'caxton0':"Io, William Caxton, stampo in inglese. Ma per dire uova, qui ci sono due parole.",
'lettore1':"Chi legge non è sempre uguale. Nemmeno lo schermo: uno è largo, uno sta in mano.",
'caxton1':"La prossima cassa viene da Parigi. Olympe trova una porta aperta, ma prima ci sono sei gradini."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('carta',0,[v('alfonso0',.8),v('lucrezia0',.6),v('lettore0',1.4)]),
('bottega',0,[v('caxton0',.8)]),
('uova',0,[(None,V,"Lo racconta lui. Un mercante chiede delle uova. La donna risponde: non parlo francese.",.6),(None,V,"Era inglese anche quello. Lei usava l'altra parola.",.4)]),
('schermi',0,[v('lettore1',.6),(None,V,"Una pagina fatta bene cambia forma per chi la legge.",.8)]),
('missione',0,[v('caxton1',.5)]),
('titolo',4.4,[])]
