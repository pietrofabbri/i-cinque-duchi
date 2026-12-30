"""Anno 4, film prima della tappa 4-25: Frederick Douglass (domandare a una tabella).
Vero: nel 1838 fugge da Baltimora in treno, vestito da marinaio, e poi cambia cognome; nel censimento del 1850 le persone schiave sono registrate con eta', sesso e colore, senza nome; nel 1845 esce la sua autobiografia, «scritta da lui stesso».
Nostro: la visita, le battute, le righe della tabella."""
B={'ercole0':"Nome e cognome?",
'douglass0':"Frederick Douglass. Il cognome l'ho cambiato quando sono scappato.",
'douglass1':"Io, Frederick Douglass, sono salito su quel treno vestito da marinaio.",
'douglass2':"Chiedo al registro: chi ha trent'anni? Mi rispondono due righe. Chiedo i nomi. Non ci sono.",
'renata0':"Allora dove ti trovo?",
'douglass3':"Nel libro che ho scritto. Il nome è in copertina.",
'ercole1':"Posto numero venticinque. Nome e cognome.",
'lettore0':"Sono in due. Ma traduce solo lei."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('porta',0,[v('ercole0',.8),v('douglass0',.5)]),
('baltimora',0,[v('douglass1',.8),(None,V,"Baltimora, 1838. Negli Stati Uniti più di due milioni di persone sono schiave.",.5)]),
('domanda',0,[v('douglass2',.9),(None,V,"Censimento del 1850. Per chi è schiavo ci sono età, sesso e colore. Niente nome.",.6)]),
('libro',0,[v('renata0',.6),v('douglass3',.7),(None,V,"Una tabella risponde solo con quello che qualcuno ci ha scritto.",.5)]),
('posto',0,[v('ercole1',.7),v('lettore0',1.0)]),
('titolo',4.4,[])]
