"""Anno 5, film prima della tappa 5-22: mi senti? (TCP e fiducia).
Vero: nell'ottobre 2008 un documento di nove pagine, firmato Satoshi Nakamoto, propose un registro di pagamenti copiato da molti computer; nessuno ha dimostrato chi l'abbia scritto. In TCP due macchine si scambiano tre messaggi prima di cominciare, e numerano i pezzi per sapere quale manca. Il verso e' di Ariosto, Orlando furioso (dati/furioso/citazioni.json).
Nostro: la stanza, la sedia vuota, i fogli che parlano, le battute. Il film non dice che il registro sia un buon affare: racconta solo l'idea della copia."""
B={'alfonsoii0':"Modena, mi senti?",
'leonora0':"Ti sento. E tu, senti me?",
'alfonsoii1':"Ti sento anch'io. Allora comincio.",
'lettore0':"«in premio promettendola a quel d'essi»",
'pagine0':"Siamo nove pagine. Chi ci ha scritte non si è mai fatto vedere.",
'pagine1':"Diciamo: copiate tutti lo stesso registro. Se uno bara, si vede.",
'leonora1':"Numero i pezzi. Mi arrivano uno, due e quattro: chiedo solo il tre.",
'leonora2':"Di chi scrive non so niente. Del messaggio so che è intero. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('senti',0,[v('alfonsoii0',.6),v('leonora0',.4),v('alfonsoii1',.4)]),
('legge',0,[v('lettore0',.6)]),
('sedia',0,[(None,V,"2008. In rete compaiono nove pagine firmate Satoshi Nakamoto. Chi sia, non si sa.",.6),v('pagine0',.4)]),
('nove',0,[v('pagine1',.5)]),
('pezzi',0,[v('leonora1',.6)]),
('firma',0,[v('leonora2',.6)]),
('titolo',4.4,[])]
