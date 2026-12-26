import json,re
P='Il paggio'
AP=[('vero','Ti chiami Borso d’Este e la tua famiglia governa Ferrara.'),('vero','La città però è del papa, che la affida a voi.'),('vero','Nell’aprile del 1471 il papa ti fa duca di Ferrara. Prima di te non lo era stato nessuno.'),('vero','Muori quattro mesi dopo, a cinquantasette anni.'),
('fantasia','Ti svegli in piazza. Qualcuno l’ha disegnata a penna.'),('fantasia','Questo è il Libro di Ferrara.'),('fantasia','Ogni pagina è un luogo della città in un certo anno.'),
('fantasia','Buongiorno, duca. Sono un paggio, lavoro a corte. Tengo io il registro del Libro.',P),('fantasia','C’è una macchia d’inchiostro che gira per le pagine.',P),('fantasia','Dove passa lei non si legge più niente, e va via anche il colore.',P),('fantasia','La chiamiamo la Macchia.',P),('fantasia','Se qualcuno capisce che cosa c’era scritto, il colore torna.',P),
('vero','Questa è la Cattedrale, dedicata a san Giorgio.'),('vero','Ferrara ha anche un secondo patrono, cioè un santo che la protegge: Maurelio.'),('racconta','Dicono che fosse vescovo nel VII secolo, quando la Cattedrale non c’era ancora.'),('vero','Il più antico documento sicuro che lo chiama patrono è del 1366.'),
('fantasia','Di Maurelio sappiamo il nome, il giorno della festa e poche date.',P),('fantasia','La Macchia sta cancellando anche quelle.',P),('fantasia','Aiutami a ritrovarle e a capire che cosa dicono.',P),('fantasia','Prima però ti faccio vedere come ci si muove qui dentro.',P)]
PO=[('fantasia','Adesso quello che sappiamo di Maurelio si legge di nuovo.',P),('fantasia','Eccola là, sta scappando!',P),('fantasia','È entrata nella nebbia.',P),('fantasia','Vieni, di là c’è un’altra pagina.',P),
('vero','Sei nel 1473, due anni dopo la tua morte.'),('vero','Accanto alla Cattedrale stanno costruendo una loggia, cioè un portico aperto.'),('vero','La pagano i merciai, che vendono stoffe.'),('vero','Passano la giornata a misurare merci e a contare soldi.'),
('vero','Per il grano si riempie un recipiente, lo staio. La misura non viene mai identica.'),('vero','Con le monete è più facile: sai sempre quante ne hai.'),
('fantasia','La Macchia è passata sui conti. La parte sfumata non si capisce più.',P),('fantasia','Le tacche invece si leggono: sono tredici.',P),('fantasia','Allora i conti scriviamoli con i numeri, così li ritroviamo.',P),('fantasia','I merciai ti insegnano come si fa.',P)]
s=open('film3.html').read();i=s.index("const TESTI = [",s.index("function titolo2"));j=s.index("]];",i)+3
TT=[[0,0,1,*x] for x in AP+PO];open('film3t.html','w').write(s[:i]+'const TESTI = '+json.dumps(TT,ensure_ascii=False)+';'+s[j:])
a=json.load(open('/home/user/film/testi.json'));b=json.load(open('testi.json'));assert len(a)==len(AP) and len(b)==len(PO)
json.dump([[x[0],x[1],*n] for x,n in zip(a,AP)],open('testiA.json','w'));json.dump([[x[0],x[1],*n] for x,n in zip(b,PO)],open('testi2.json','w'))
