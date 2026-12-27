"""Il film prima della tappa 1-14: le campane ci sono, ma senza la Regola nessuna sa quando suonarle. Pezzi e istruzioni: nasce l'idea del Lettore."""
B={'beatrice0':"Io, Beatrice, ho le campane a posto. Ma nessuna sa più quando suonarle.",
'beatrice1':"La Macchia ha cancellato la Regola.",
'borso0':"Suona benissimo!",'beatrice2':"Sì. Alle tre di notte.",
'paggio0':"Le pagine da leggere sono troppe. Costruiamo una macchina che legge per noi.",'borso1':"La chiamo il Lettore.",
'beatrice3':"Prima serve un disegno. A Schifanoia c'è un pittore.",'paggio1':"Ancora un pittore? Non ne basta uno?"}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('chiesa',0,[(None,V,"Beatrice d'Este restò vedova e si fece monaca nel 1254.",.6),v('beatrice0',.5)]),
('regola',0,[v('beatrice1',.4),(None,V,'La Regola di san Benedetto stabilisce gli orari della giornata.',.6)]),
('suona',0,[v('borso0',1.3),v('beatrice2',.6)]),
('idea',0,[v('paggio0',.5),v('borso1',.6)]),
('pezzi',0,[(None,V,'I pezzi di una macchina si chiamano hardware. Le istruzioni si chiamano software.',1.6)]),
('pittore',0,[v('beatrice3',.5),v('paggio1',.7)]),
('titolo',4.2,[])]
