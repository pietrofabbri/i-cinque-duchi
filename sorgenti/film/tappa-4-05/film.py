"""Anno 4, film prima della tappa 4-5: Akbar, una porta sola e tante stanze (incapsulamento).
Vero: Akbar governa l'impero moghul dal 1556 al 1605; nel 1575 fa costruire a Fatehpur Sikri una casa dove discutono persone di religioni diverse; la grande porta e il padiglione a cinque piani esistono ancora.
Nostro: la visita, le battute. La porta e il padiglione nel film sono vicini, nella realta' no."""
B={'ercole0':"Quante stanze ha il tuo palazzo?",
'akbar0':"Tante. Tu però vedi una porta.",
'akbar1':"Io, Akbar, invito sapienti di ogni religione. Discutono fino a notte.",
'akbar2':"Chi sta fuori bussa e chiede. Come lavoriamo dentro, non gli serve saperlo.",
'renata0':"E se dentro qualcuno sbaglia?",
'akbar3':"Allora la porta serve a nascondere.",
'ercole1':"Noi ci mettiamo anche una finestra. Posto numero cinque.",
'lettore0':"Arrivano dei cavalli. Sono quattro fratelli."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('akbar0',.5)]),
('sikri',0,[v('akbar1',.8),(None,V,"Nel 1575 Akbar fa costruire a Fatehpur Sikri una casa per discutere di religioni.",.4)]),
('scatola',0,[v('akbar2',.8),(None,V,"Anche un programma mostra solo i comandi che servono. Si chiama incapsulamento.",.6)]),
('dubbio',0,[v('renata0',.6),v('akbar3',.7)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
