"""Anno 4, film prima della tappa 4-16: Ashoka e le pietre scritte (dato, informazione, archivio).
Vero: Ashoka regna nel III secolo a.C.; il tredicesimo editto su roccia racconta il rimorso per la guerra del Kalinga, fatta nell'anno ottavo del regno; nelle rocce del Kalinga (Dhauli e Jaugada) quell'editto manca.
Nostro: la visita, le battute."""
B={'ercole0':"Perché scrivi sulla pietra?",
'ashoka0':"Le foglie di palma marciscono. La pietra resta.",
'ashoka1':"Io, Ashoka, ho vinto una guerra. Poi ho contato i morti, e l'ho scritto.",
'ashoka2':"Otto. Da solo non dice niente. Otto anni di regno: adesso si capisce. Poi va messo al suo posto.",
'renata0':"L'hai scritto anche nella terra che hai conquistato?",
'ashoka3':"No. Lì non l'ho messo.",
'ercole1':"Posto numero sedici. Scrivo anche che cosa manca.",
'lettore0':"C'è un avvocato. Chiede un bicchiere d'acqua."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('ashoka0',.5)]),
('pietre',0,[v('ashoka1',.8),(None,V,"Le sue parole sono ancora sulle rocce, dopo più di duemila anni.",.4)]),
('dato',0,[v('ashoka2',.9),(None,V,"Dato, informazione, archivio. Un computer li tratta in tre modi diversi.",.7)]),
('manca',0,[v('renata0',.6),v('ashoka3',.8),(None,V,"Nelle rocce del Kalinga, la terra conquistata, quel testo manca.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
