"""Anno 5, film prima della tappa 5-11: una foto fra quattordici milioni (minimi quadrati).
Vero: ImageNet, presentato nel 2009 da Fei-Fei Li e colleghi, arrivo' a circa quattordici milioni di immagini, etichettate da migliaia di persone pagate a compito su Internet. Il verso e' di Ariosto, Orlando furioso, canto VI, ottava 35.
Nostro: la foto che parla, i mattoni, i punti del grafico. Fei-Fei Li e' viva: la nomina il cartello."""
B={'paggio0':"Scossa forte, tanti mattoni a terra. Scossa piccola, pochi.",
'alfonsoii0':"Allora dimmi quanti ne cadono con una scossa da dieci.",
'lettore0':"«Siede sul mar, de la possente Alcina»",
'foto0':"Sono la foto di un gatto. Una su quattordici milioni.",
'foto1':"Qualcuno mi ha guardata e ha scritto: gatto. Il suo nome non c'è.",
'leonora0':"Tiro una riga. Ogni punto fa un quadrato. Cerco la riga con meno quadrato.",
'leonora1':"Quarantuno mattoni, più o meno sei. Firmo."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('mattoni',0,[v('paggio0',.6),v('alfonsoii0',.4)]),
('legge',0,[v('lettore0',.6),(None,V,"Sull'isola di Alcina sono tutti belli. Chi vede solo quella si fa un'idea sbagliata.",.6)]),
('foto',0,[v('foto0',.7),(None,V,"ImageNet, 2009: la guida Fei-Fei Li. Migliaia di persone, pagate a compito, scrivono le etichette.",.6)]),
('nome',0,[v('foto1',.6)]),
('riga',0,[v('leonora0',.6),v('leonora1',.6)]),
('titolo',4.4,[])]
