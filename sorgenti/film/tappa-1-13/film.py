"""Il film prima della tappa 1-13: del ritratto di Lucrezia Borgia restano pochi quadrati grossi. Ognuno ci vede quello che ha sentito dire."""
B={'lucrezia0':"Io, Lucrezia, avevo una faccia. Guardate che cosa resta.",
'borso0':"Un'avvelenatrice.",'paggio0':"A me sembra una signora stanca.",
'lucrezia1':"E voi due, da chi l'avete saputo?",
'borso1':"Quella macchia mi guarda come se mi conoscesse.",
'lucrezia2':"A Sant'Antonio non suonano più le campane. Andate da Beatrice.",'paggio1':"Ma almeno lei ha un letto?"}
F,V,R='fantasia','vero','racconta'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('coro',0,[(None,V,'Lucrezia Borgia è sepolta qui, nel monastero del Corpus Domini.',.6),v('lucrezia0',.5)]),
('quadrati',0,[v('borso0',.9),v('paggio0',.7)]),
('chiede',0,[v('lucrezia1',.6),(None,R,'Si racconta che avvelenasse i nemici. Non ci sono prove.',.6)]),
('piu',0,[(None,V,'I quadratini si chiamano pixel. Con più pixel si vedono più particolari.',1.4),(None,V,'Gli studiosi discutono ancora su quale sia il suo vero ritratto.',.3)]),
('occhi',0,[v('borso1',1.5)]),
('saluto',0,[v('lucrezia2',.5),v('paggio1',.5)]),
('titolo',4.2,[])]
