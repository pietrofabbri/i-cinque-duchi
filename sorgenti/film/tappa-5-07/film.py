"""Anno 5, film prima della tappa 5-7: il pianeta delle margherite (simulare a passi).
Vero: nel 1983 James Lovelock e Andrew Watson pubblicarono un modello con un pianeta di sole margherite, nere e bianche; le nere assorbono il calore, le bianche lo riflettono. Il verso e' di Ariosto, Orlando furioso, canto XIV, ottava 133.
Nostro: la margherita che parla, le tende al freddo, i grafici (disegnati per far vedere l'idea, non presi dall'articolo). Lovelock e' morto nel 2022: non e' in scena, lo nomina il cartello."""
B={'leonora0':"Di notte la tenda si raffredda. Quanto sarà fredda all'alba?",
'lettore0':"«Tornò la fiamma sparsa, tutta in una»",
'margherita0':"Io sono una margherita che non esiste. Vivo dentro un conto.",
'margherita1':"Noi nere teniamo il caldo. Le bianche lo rimandano via.",
'margherita2':"Un passo alla volta: conto i fiori, poi il caldo, poi di nuovo i fiori.",
'margherita3':"Se fai il passo troppo lungo, il conto impazzisce.",
'leonora1':"Allora un'ora per volta, non tutta la notte insieme. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('freddo',0,[v('leonora0',.6)]),
('legge',0,[v('lettore0',.6),(None,V,"Un incendio nel fosso: le fiamme piccole si uniscono in una grande.",.6)]),
('pianeta',0,[v('margherita0',.6),(None,V,"L'hanno inventato James Lovelock e Andrew Watson, nel 1983, per ragionare sul clima.",.6)]),
('colori',0,[v('margherita1',.6)]),
('passi',0,[v('margherita2',.6),v('margherita3',.7)]),
('firma',0,[v('leonora1',.6)]),
('titolo',4.4,[])]
