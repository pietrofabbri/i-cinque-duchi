"""Dal 27/12/2026 una sola voce narrante per tutti i film (Pietro): racconta i personaggi in prima persona. File voci/narratore.wav.
Le voci dei singoli personaggi restano qui sotto ma sono superate.
DESC serve solo a creare un riferimento nuovo; FATTORE lo sposta di altezza con ffmpeg (sotto 1 = piu' grave)."""
NARRATORE='narratore'  # chi legge tutte le battute; il nome davanti alla chiave dice solo quale personaggio parla
RIF={
'narratore':"Mi chiamo Salinguerra, e devo uscire a trattare. Borso mi chiede: e se è una trappola? Può darsi. Ma vado lo stesso. La mia gente ha una canzone, e nessuno la canta più giusta. La affido a lui.",
'borso':"Ma guarda un po' chi si vede! Questa piazza la conosco bene, ci passavo ogni mattina. E adesso, che cosa facciamo?",
'paggio':"Vieni, ti faccio vedere una cosa. L'ho scritta ieri sul registro, ma adesso non si legge più. Secondo te che cosa c'era?",
'maurelio':"Buongiorno a tutti. Io abitavo in un paese qui vicino, si chiama Voghenza. Se avete un momento, vi racconto com'era.",
'salinguerra':"Sono vecchio, e di battaglie ne ho viste tante. Questa città la conosco strada per strada. Tu, invece, da dove arrivi?",
'guido':"Buongiorno, accomodatevi pure. Stavo insegnando un canto ai ragazzi, ma sono andati tutti a mangiare. Voi sapete cantare?",
'chiozzi':"Che cosa volete? Sto finendo un conto, e non mi piace fermarmi a metà. Va bene, entrate. Ma non toccate niente, capito?",
}
DESC={
'chiozzi':"Uomo italiano di sessant'anni, voce media, secca e un po' nasale, brusco e sbrigativo, accento italiano nativo, parlato naturale da film",
'salinguerra':"Uomo italiano anziano, voce di basso profondo, molto grave, lenta e ruvida, calmo, accento italiano nativo, parlato naturale da film",
'guido':"Uomo italiano sui trentacinque anni, voce chiara da tenore, gentile, vivace, un insegnante appassionato, accento italiano nativo, parlato naturale da film",
}
NOMI={'narra':'','lettore':'Il Lettore','prisciani':'Prisciani','marfisa':'Marfisa','isabella':'Isabella','otzi':'Ötzi','pitagora':'Pitagora','romolo':'Romolo','cassiodoro':'Cassiodoro','appio':'Appio Claudio','parmenide':'Parmenide','cincinnato':'Cincinnato','leonardo':'Leonardo','cicerone':'Cicerone','cornelia':'Cornelia','zenone':'Zenone','annibale':'Annibale','catone':'Catone','dante':'Dante','federico':'Federico','archita':'Archita','gracco':'Tiberio Gracco','cesare':'Giulio Cesare','porsenna':'Porsenna','augusto':'Augusto','carlo':'Carlo Magno','polo':'Marco Polo','copista':'Il primo copista','monaco':'Il secondo copista','alberti':'Leon Battista Alberti','giustiniano':'Giustiniano','corriere':'Il corriere','vespucci':'Amerigo Vespucci','muratore':'Il muratore','contadino':'Il contadino','alfonsoii':'Alfonso II','tasso':'Tasso','napoleone':'Napoleone','boldini':'Boldini','rossetti':'Biagio Rossetti','ercoleprimo':'Ercole I','brasavola':'Brasavola','mosti':'Tancredi Mosti','ariosto':'Ludovico Ariosto','natta':'Giulio Natta','antonioni':'Michelangelo Antonioni','bonati':'Teodoro Bonati','borso':'Borso','paggio':'Il paggio','maurelio':'San Maurelio','salinguerra':'Salinguerra','guido':'Guido','chiozzi':'Chiozzi','obizzo':'Obizzo','alfonso':'Alfonso','foschini':'Foschini','guarino':'Guarino','ercole':'Ercole II','renata':'Renata','romei':'Romei','monaca':'Una monaca','lucrezia':'Lucrezia','beatrice':'Beatrice','cossa':'Francesco del Cossa','eratostene':'Eratostene','copernico':'Copernico'}
ALT={'narratore':140,'borso':116,'paggio':241,'maurelio':143,'salinguerra':94,'guido':184,'chiozzi':150}  # altezza mediana in Hz: la prova che se ne allontana perde punti
