"""Anno 3, film prima della tappa 3-16: Gutenberg, comprimere senza perdere.
Vero: la Bibbia a stampa e' finita verso il 1455, in circa 180 copie; la codifica a corse; David Huffman pubblica il suo codice nel 1952; nessun metodo accorcia tutti i testi.
Nostro: le battute, l'officina."""
B={'alfonso0':"Ho scavato una galleria sotto il muro.",
'lucrezia0':"Sì. Arriva in cucina.",
'lettore0':"Cassa numero cinque.",
'gutenberg0':"Io, Johannes Gutenberg, stampo la Bibbia. Compongo ogni pagina con lettere di metallo.",
'lettore1':"Qui la lettera A è ripetuta dieci volte. Scrivo: dieci volte A. È più corto, e non perdo niente.",
'lucrezia1':"E se le lettere sono tutte diverse?",
'lettore2':"Allora si allunga.",
'gutenberg1':"La prossima cassa contiene musica. Josquin ha scritto una messa sul nome del duca Ercole."}
F,V='fantasia','vero'
v=lambda k,p=.45,t=None:(k,F,t or B[k],p)
QUADRI=[
('galleria',0,[v('alfonso0',.8),v('lucrezia0',.7),v('lettore0',1.4)]),
('officina',0,[v('gutenberg0',.8),(None,V,"Verso il 1455 ha finito circa centottanta Bibbie.",.4)]),
('corse',0,[v('lettore1',.8)]),
('codici',0,[(None,V,"Un altro modo è dare codici corti alle lettere più usate. Lo ha inventato David Huffman nel 1952.",.6)]),
('diverse',0,[v('lucrezia1',.5)]),
('allunga',0,[v('lettore2',1.0)]),
('missione',0,[v('gutenberg1',.5)]),
('titolo',4.4,[])]
