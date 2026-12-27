"""Una voce per personaggio, sempre la stessa in tutti i film: file in sorgenti/film/voci/ e parole che dice.
DESC serve solo a creare un riferimento nuovo; FATTORE lo sposta di altezza con ffmpeg (sotto 1 = piu' grave)."""
RIF={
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
NOMI={'borso':'Borso','paggio':'Il paggio','maurelio':'San Maurelio','salinguerra':'Salinguerra','guido':'Guido','chiozzi':'Chiozzi'}
ALT={'borso':116,'paggio':241,'maurelio':143,'salinguerra':94,'guido':184,'chiozzi':150}  # altezza mediana in Hz: la prova che se ne allontana perde punti
