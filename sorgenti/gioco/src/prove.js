// ===== PROVE: un solo concetto per disciplina, agganciato all'oggetto definito per la tappa 1-1 =====
// Schema: prova senza penalità, spiegazione, uso della regola, caso nuovo. Un errore fa tornare la domanda alla fine.
// All'arco si richiama tutto a memoria. o: [icona, testo, giusta?, perché no]   Fonti: scheda della tappa 1-1.
// che = che cos'è l'elemento, detto prima di usarlo. [[voce|testo]] = parola spiegata nel glossario GLO.
const GLO = {
  patrono: 'Patrono: il santo che una città considera suo protettore.',
  cattedrale: 'Cattedrale: la chiesa del vescovo. Quella di Ferrara fu iniziata nel 1135.',
  verbo: 'Verbo: la parola che dice l’azione o lo stato, come «pela», «cresce», «è».',
  dialetto: 'Ferrarese: il dialetto di Ferrara. Ha parole e regole sue.',
  soggetto: 'Soggetto: chi fa l’azione. In «Tuti i tira» la parola «i» lo ripete.',
  comacchio: 'Comacchio: città sulle valli, a est di Ferrara, vicino al mare.',
  bondeno: 'Bondeno: città a ovest di Ferrara.',
  varieta: 'Varietà: il modo di parlare di un luogo o di un gruppo.',
  classica: 'Pronuncia classica: quella ricostruita per il latino di duemila anni fa. In chiesa si usa una pronuncia più vicina all’italiano.',
  cicerone: 'Cicerone: politico e avvocato romano, vissuto nel I secolo a.C.',
  sarti: 'Ercole Sarti (1593-1636), sordo dalla nascita, dipinse a Ferrara. Gli insegnavano a gesti, non sappiamo quali: qui fa segni LIS di oggi. Il suo aspetto è inventato.',
  lis: 'LIS: lingua dei segni italiana. La usano molte persone sorde in Italia.',
  grammatica: 'Grammatica: le regole con cui una lingua unisce i suoi elementi.',
  convenzione: 'Convenzione: un accordo fra persone. «Cane» non somiglia a un cane: ci siamo accordati.',
  strabone: 'Strabone: geografo greco, vissuto circa duemila anni fa. Descrisse le terre conosciute.',
  arazzo: 'Arazzo: un grande tessuto con figure, da appendere al muro.'
};
const PRV = {
  INF: { chi: 'San Maurelio', ruolo: 'Informatica', ico: ['dato', 'calendario', 'lega'], che: 'Secondo la tradizione fu vescovo nel VII secolo. È [[patrono|patrono]] di Ferrara insieme a San Giorgio.', passi: [
    { t: 'scegli', prima: 1, d: 'Che cosa indica questo numero?', v: '7', o: [['pani', '7 pani'], ['calendario', '7 maggio'], ['metro', '7 metri']], si: 'Non si può sapere. Un numero da solo è un <b>dato</b>.', tutte: 1 },
    { t: 'coppie', d: 'I numeri hanno perso le loro parole. Rimettili insieme.', p: [['7', 'maggio, festa di San Maurelio'], ['1135', 'anno in cui inizia la Cattedrale'], ['38', 'gradi di febbre']], no: 'Insieme non hanno senso. Prova un’altra coppia.', si: 'Un dato con il suo contesto è un’<b>informazione</b>.' },
    { t: 'scegli', d: '1135: inizia la [[cattedrale|Cattedrale]]. 1366: un documento nomina San Maurelio protettore della città. Che cosa ricavi dalle due date insieme?', o: [['lega', 'passano 231 anni', 1], ['cattedrale', 'la Cattedrale è del 1135', 0, 'È vero, ma usa una data sola.'], ['dato', '1366', 0, 'Questo è un dato, senza legami.']], si: 'Hai collegato due informazioni: questa è <b>conoscenza</b>.' },
    { t: 'smista', d: 'Caso nuovo. Che cos’è?', c: ['dato', 'informazione', 'conoscenza'], q: [['38', 0, 'È un numero senza contesto: dato.'], ['Luca ha 38 di febbre', 1, 'Il numero ha un contesto: informazione.'], ['Ieri 37, oggi 38: la febbre sale', 2, 'Collega due informazioni: conoscenza.']] }] },
  IT: { chi: 'L’aglio di Voghiera', ruolo: 'Italiano: cibi', ico: ['aglio', 'cuoco', 'pienoAglio'], che: 'Voghiera è un paese vicino a Ferrara. Il suo aglio ha il marchio DOP: con quel nome si produce solo in quella zona.', passi: [
    { t: 'scena', libera: 1, d: 'Clicca le parole per cambiarle. La figura fa quello che scrivi.', si: 'Chi agisce sta prima del [[verbo|verbo]]. Chi riceve l’azione sta dopo.' },
    { t: 'scena', d: 'Il gatto deve scappare dal topo. Scrivi la frase.', giusta: [1, 0, 0], no: 'Guarda la figura: chi scappa, e chi insegue?', si: 'Stesse parole, altro ordine, altra storia.' },
    { t: 'scegli', d: 'A questa frase manca una parola. Quale?', v: 'Borso … la piazza', o: [[null, 'guarda', 1], [null, 'grande', 0, '«Borso grande la piazza» non dice che cosa fa Borso.'], [null, 'Ferrara', 0, '«Borso Ferrara la piazza» non dice che cosa fa Borso.']], si: 'Mancava il [[verbo|verbo]]: dice che cosa fa Borso.' },
    { t: 'scegli', d: 'Caso nuovo. Completa l’indovinello.', v: 'Ha gli spicchi, ma … sotto terra', o: [[null, 'cresce', 1], [null, 'bianco', 0, '«Bianco» dice com’è, non che cosa fa.'], [null, 'la testa', 0, 'Manca ancora il verbo.']], si: 'Ora la frase è completa. La risposta è sotto il telo.' }] },
  FE: { chi: 'I detti sull’acqua', ruolo: 'Ferrarese: detti popolari', ico: ['mulino', 'voce', 'mappa'], che: 'Un detto è una frase che si tramanda a voce. Questo è nel vocabolario [[dialetto|ferrarese]] di Luigi Ferri, stampato nel 1889.', passi: [
    { t: 'componi', canale: 1, d: 'Porta l’acqua alla ruota. In ferrarese: «Tutti tirano l’acqua al loro mulino».', p: ['Tuti', 'i tira', 'l’aqua', 'al so', 'mulin'], x: [], no: 'Segui l’ordine della frase italiana.', si: 'Il ferrarese ripete il [[soggetto|soggetto]]: «Tuti <b>i</b> tira».' },
    { t: 'scegli', d: 'Quando si dice «Tuti i tira l’aqua al so mulin»?', o: [['ognuno', 'ognuno pensa a sé', 1], ['rotto', 'il mulino è rotto', 0, 'Non si parla di un mulino vero.'], ['insieme', 'si lavora insieme', 0, 'È il contrario: ciascuno tira l’acqua dalla sua parte.']], si: 'L’acqua è il guadagno, il mulino è il proprio interesse.' },
    { t: 'scegli', d: 'A [[comacchio|Comacchio]] e a [[bondeno|Bondeno]] il ferrarese è diverso. Chi sbaglia?', o: [['mappa', 'nessuno', 1], [null, 'Comacchio', 0, 'Lì si parla la varietà orientale: non è un errore.'], [null, 'Bondeno', 0, 'Lì si parla la varietà occidentale: non è un errore.']], si: 'Sono due <b>varietà</b>: modi di parlare legati a un luogo.' },
    { t: 'scegli', d: 'Caso nuovo. A Napoli «ragazzo» si dice «guaglione». Che cos’è?', o: [[null, 'una parola di un’altra varietà', 1], [null, 'italiano sbagliato', 0, 'Non è italiano sbagliato: è napoletano.'], [null, 'una parola inventata', 0, 'È una parola napoletana di uso comune.']], si: 'Il napoletano è un’altra [[varieta|varietà]], con parole sue.' }] },
  LA: { chi: 'L’ambra contro il mal di gola', ruolo: 'Latino: superstizioni', ico: ['ambra', 'gola', 'vv'], che: 'L’ambra è resina fossile. Plinio il Vecchio, scrittore romano del I secolo, racconta che le contadine del Po la portavano al collo contro il mal di gola.', passi: [
    { t: 'tocca', d: 'Un romano scolpisce «luna». Quale lettera scriveva in un altro modo?', v: 'LUNA', i: 1, in: 'V', no: 'Questa si scriveva già così.', si: 'Sulle pietre la U si scriveva V.' },
    { t: 'scegli', sporco: 1, d: 'Pulisci la pietra e leggi. Che cosa c’era nella coppa?', v: 'VINVM', o: [[null, 'vino', 1], [null, 'luce', 0, 'Luce si scrive LVX.'], [null, 'acqua', 0, 'Acqua si scrive AQVA.']], poi: 'vino', si: 'VIN<b>V</b>M si legge vin<b>u</b>m: vino.' },
    { t: 'scegli', d: 'La C latina era sempre dura, come in «cane». Come si leggeva il nome di [[cicerone|Cicerone]]?', v: 'CICERO', o: [[null, 'kìkero', 1], [null, 'cìcero', 0, 'È la pronuncia di chiesa. In quella classica C è dura.'], [null, 'sìsero', 0, 'La C latina non si legge S.']], si: 'Le due C sono dure: <b>kìkero</b>. È la [[classica|pronuncia classica]].' },
    { t: 'scegli', sporco: 1, d: 'Caso nuovo. Pulisci e leggi.', v: 'SVCINVM', o: [[null, 'sùkinum', 1], [null, 'svcìnvm', 0, 'Qui le V valgono U.'], [null, 'sùcinum', 0, 'C è dura, come in «cane».']], si: 'Si legge sùkinum. Che cosa vuol dire è sotto il telo.' }] },
  EN: { chi: 'La musica estiva di Belriguardo', ruolo: 'Inglese: musiche', ico: ['liuto', 'sole', 'voce'], che: 'Belriguardo era una villa degli Este, i signori di Ferrara. La corte ci passava l’estate, anche con musica e balli.', passi: [
    { t: 'scegli', prima: 1, d: '<i>sun</i> (sole) e <i>son</i> (figlio) si pronunciano…', vi: ['sole', 'figlio'], o: [[null, 'nello stesso modo', 1], [null, 'in modo diverso']], si: 'Nello stesso modo, anche se si scrivono con lettere diverse.' },
    { t: 'coppie', note: 1, d: 'Ogni parola ha una gemella che suona uguale. Trovale.', p: [['sun', 'son'], ['sea', 'see'], ['two', 'too']], sotto: { sun: 'sole', son: 'figlio', sea: 'mare', see: 'vedere', two: 'due', too: 'anche' }, no: 'Queste due hanno suoni diversi.', si: 'Lettere diverse, stesso suono. Il significato si capisce dalla frase.' },
    { t: 'scegli', d: 'Quale ha un suono diverso dalle altre?', o: [[null, 'sun (sole)', 0, '«Sun» e «son» si pronunciano allo stesso modo.'], [null, 'son (figlio)', 0, '«Sun» e «son» si pronunciano allo stesso modo.'], [null, 'soon (presto)', 1]], si: '«Soon» ha una U lunga, come «suun».' },
    { t: 'smista', d: 'Caso nuovo. La vocale suona come in…', c: ['sun', 'soon'], q: [['moon (luna)', 1, '«Moon» ha la U lunga di «soon».'], ['summer (estate)', 0, '«Summer» ha il suono breve di «sun».']] }] },
  LIS: { chi: 'Le fornaci romane di Voghenza', ruolo: 'LIS: artigianato tipico', ico: ['fornace', 'mani', 'viso'], che: 'Voghenza è un paese vicino a Ferrara. In età romana aveva fornaci, cioè forni per cuocere vasi e mattoni di argilla.', passi: [
    { t: 'scegli', prima: 1, segno: 'casa', d: 'Questo è un segno della [[lis|LIS]]. Che cosa vuol dire?', o: [['albero', 'albero'], ['casetta', 'casa', 1], ['ponte', 'ponte']], si: 'CASA. Le mani fanno le due parti del tetto.' },
    { t: 'fallo', segno: 'casa', d: 'Ora fallo tu. Mani piatte: unisci le punte delle dita, come un tetto.', b: 'L’ho fatto', si: 'Hai fatto il tuo primo segno: CASA.' },
    { t: 'scegli', segno: 'libro', d: 'Le mani si uniscono, poi si aprono. Che parola è?', o: [['casetta', 'casa', 0, 'In CASA si toccano le punte delle dita.'], ['libro', 'libro', 1], ['albero', 'albero', 0, 'Guarda le due mani: si aprono come due pagine.']], si: 'LIBRO. Le mani sono due pagine.' },
    { t: 'scegli', d: 'Che cosa cambia fra CASA e LIBRO?', segno: 'due', o: [[null, 'la forma della mano', 0, 'La mano è piatta in tutti e due.'], [null, 'il movimento e il verso delle mani', 1], [null, 'la voce', 0, 'La LIS non usa la voce.']], si: 'In CASA si toccano le punte delle dita. In LIBRO le mani si girano e si aprono.' },
    { t: 'scegli', d: 'Caso nuovo. Fai finta di impastare l’argilla. È un segno della LIS?', o: [[null, 'no, è un’imitazione', 1], [null, 'sì, perché uso le mani', 0, 'Usare le mani non basta.'], [null, 'sì, perché si capisce', 0, 'Si capisce perché imita l’azione. Un segno va imparato.']], si: 'Un segno è una [[convenzione|convenzione]], come una parola: si impara.' }] },
  EL: { chi: 'L’acqua del Po', ruolo: 'Greco: bevande', ico: ['brocca', 'fiume', 'pi'], che: 'Il Po è il fiume di Ferrara. [[strabone|Strabone]], geografo greco, lo chiama Pados. Scriveva circa duemila anni fa.', passi: [
    { t: 'scopri', d: 'È una parola greca. Clicca le lettere per sapere come si leggono.', v: 'ΠΑΔΟΣ', in: ['P', 'A', 'D', 'O', 'S'], si: 'Si legge <b>Pados</b>. È il nome di un fiume: quale, lo scopri alla fine.' },
    { t: 'componi', d: 'Ora scrivila tu, in lettere greche.', sotto: ['P', 'A', 'D', 'O', 'S'], p: ['Π', 'Α', 'Δ', 'Ο', 'Σ'], x: ['Ρ', 'Λ'], per: { 'Ρ': 'Ρ somiglia a una P, ma si legge R.', 'Λ': 'Λ si legge L.' }, no: 'Guarda la lettera sotto la casella.', si: '<b>ΠΑΔΟΣ</b>: corretto.' },
    { t: 'scegli', d: 'Ρ si legge R. Allora questa parola come si legge?', v: 'ΔΡΑΜΑ', o: [[null, 'drama', 1], [null, 'dpama', 0, 'Ρ si legge R.'], [null, 'lrama', 0, 'Δ si legge D.']], poi: 'teatro', si: 'Si legge <b>drama</b>. Da qui viene l’italiano «dramma».' },
    { t: 'scegli', d: 'Caso nuovo. Si legge hýdor. Da qui vengono «idrante» e «idratare». Che cosa vuol dire?', v: 'ΥΔΩΡ', o: [[null, 'acqua', 1], [null, 'fuoco', 0, 'Pensa a che cosa esce da un idrante.'], [null, 'terra', 0, 'Pensa a che cosa esce da un idrante.']], poi: 'fiume', si: '<b>Hýdor</b> vuol dire acqua.' }] }
};
// frasi della prova «scena»: chi agisce, verbo, chi riceve
const CHIF = [['Il gatto', 'il gatto', 'gatto'], ['Il topo', 'il topo', 'topo'], ['Il cuoco', 'il cuoco', 'cuoco']], VERBI = ['insegue', 'solleva', 'saluta'];
// Costituzione: due domande per tappa, senza risposta giusta e mai valutate (quadro-trasversale.md 2.2).
// Ogni scelta ha una conseguenza da considerare. L'articolo si cita solo alla lettera.
PRV.COST = { chi: 'Costituzione, articolo 9', ruolo: 'Due domande senza risposta giusta', ico: [], che: '', passi: [
  { t: 'leggi', ic: 'libro', d: '«La Repubblica promuove lo sviluppo della cultura e la ricerca scientifica e tecnica.»' },
  { t: 'leggi', ic: 'cattedrale', d: '«Tutela il paesaggio e il patrimonio storico e artistico della Nazione.»' },
  { t: 'leggi', ic: 'albero', d: '«Tutela l’ambiente, la biodiversità e gli ecosistemi, anche nell’interesse delle future generazioni.»' },
  { t: 'rifletti', d: 'Riparare la Cattedrale dopo il terremoto del 2012 costa 15 milioni di euro pubblici. Chi dovrebbe pagarli?', o: [
    ['tutti, con le tasse', 'È la strada scelta. Però paga anche chi non entrerà mai in Cattedrale. Ti sembra giusto?'],
    ['chi la visita', 'Paga chi la usa. Ma un monumento con pochi visitatori, allora, chi lo ripara?'],
    ['chi ne è proprietario', 'Per una casa funziona così. Ma se il proprietario non ha i soldi, chi perde il monumento?']] },
  { t: 'rifletti', d: 'Un concerto in piazza porta lavoro ai negozi. Le vibrazioni possono rovinare i marmi. Che cosa decidi?', o: [
    ['si fa', 'Ci guadagna chi lavora oggi. Se tra vent’anni i marmi si staccano, chi risponde?'],
    ['si fa, con dei limiti', 'È un compromesso. Chi misura le vibrazioni, e chi può fermare il concerto?'],
    ['si fa altrove', 'I marmi sono al sicuro. Una piazza che si può solo guardare è ancora una piazza?']] }] };
// la prova di esempio del tutorial: ripassa i tre segni
GLO.registro = 'Registro: il quaderno dove si annotano nomi, date e spese.';
PRV.PAG = { chi: 'Il registro del paggio', ruolo: 'Prova di esempio', ico: [], che: 'Il paggio è un ragazzo che serve a corte. Nel suo [[registro|registro]] ogni frase porta un segno.', passi: [
  ['Nel 1471 Borso diventa duca di Ferrara.', 0, 'È successo: ci sono documenti dell’epoca.'], ['Una macchia d’inchiostro cancella i colori della città.', 2, 'È inventato per il gioco.'], ['Nel VII secolo Maurelio fu vescovo di Voghenza.', 1, 'Si racconta: mancano prove sicure.']].map(q => ({ t: 'smista', d: 'Che segno metti?', c: ['è successo', 'si racconta', 'è inventato'], ci: ['vero', 'racconta', 'fantasia'], q: [q] })) };
// la facciata: [x, y, z del particolare, distanza della cinepresa, titolo, testo]. Fonti in fondo al file.
const FACCIATA = [
  [13.05, 12.6, 1, 17, 'Due epoche', 'In basso gli archi sono tondi: è lo stile romanico, dal 1135. In alto sono a punta: è il gotico, del Duecento.'],
  [0, 5.7, 1.2, 7.5, 'San Giorgio e il drago', 'Lo scolpì Nicholaus nel 1135. San Giorgio è patrono di Ferrara insieme a San Maurelio.'],
  [0, 14.8, 2.4, 11, 'Il Giudizio universale', 'Cristo giudica i morti: da una parte gli eletti, dall’altra i dannati. Il nome dello scultore non si conosce.'],
  [-3.35, 1.7, 4.6, 8, 'I leoni', 'Sono copie del 1829. I leoni originali sono nell’atrio, subito dopo la porta.'],
  [3.35, 3.1, 4.2, 6.5, 'Gli uomini che reggono le colonne', 'A Ferrara si chiede per scherzo quale metà del Duomo pesi di più. La risposta si cerca nelle loro facce.'],
  [13.05, 5.2, 1.4, 7, 'Alberto d’Este', 'È vestito da pellegrino. Nel 1391 ottenne dal papa il permesso di aprire l’università di Ferrara. La statua è qui dal 1393.'],
  [9.28, 6.9, 1.6, 6.5, 'Madonna Ferrara', 'È una testa scolpita in età romana. Secondo la leggenda è la donna che fondò la città. Nessun documento lo conferma.'],
  [18.2, 1.4, 4.8, 8, 'I grifi', 'Il grifo ha testa d’aquila e corpo di leone. Questi stavano alla Porta dei Mesi, un ingresso sul fianco demolito nel Settecento.'],
  [-13.05, 4.4, 1.4, 8.5, 'Papa Clemente VIII', 'Il busto è di bronzo. Nel 1598 gli Este persero Ferrara e la città passò al papa. La lapide lo ricorda.'],
  [-13.05, 23.4, .8, 13, 'Il terremoto', 'Nel maggio 2012 dalla facciata caddero pezzi di marmo. Pochi anni dopo colonne e lastre sono state fissate.']];
// ---- carte da collezione (gioco.md 3.1): fronte con figura, epoca, attendibilità, concetto e motto; retro con tre fatti,
// la domanda critica e la linea del tempo. San Maurelio viene dalla specifica della tappa (9); le altre sono una proposta nello stesso formato.
const CARTE = [
  { k: 'PAG', n: 'Borso d’Este', ep: '1413-1471', att: 'documento', conc: 'Come lo sappiamo?', motto: 'Primo duca di Ferrara.', anni: [1413, 1471], fatti: ['Diventa signore di Ferrara nel 1450.', 'Nel 1452 l’imperatore lo fa duca di Modena e Reggio.', 'La Bibbia di Borso è un libro famoso per le sue miniature, cioè le figure dipinte a mano.'], dom: 'Una storia inventata può aiutare a capire una storia vera?' },
  { k: 'INF', n: 'San Maurelio', ep: 'VII secolo', att: 'documento e tradizione', conc: 'Dato, informazione, conoscenza', motto: 'Un numero, il suo contesto, un legame.', anni: [600, 700], fatti: ['Un documento del 1366 lo nomina protettore di Ferrara.', 'Le monete di Ferrara portarono il suo nome.', 'Secondo la tradizione fu vescovo di Voghenza, un paese vicino.'], dom: 'Quando una storia fa parte dell’identità di una comunità, possiamo studiarla anche se non tutto è verificabile?' },
  { k: 'IT', n: 'L’aglio di Voghiera', ep: 'oggi', att: 'documento', conc: 'La frase', motto: 'Il topo insegue il gatto.', anni: [1891, 2026], fatti: ['Voghiera è un paese vicino a Ferrara.', 'Il nome è protetto dal marchio DOP.', 'Nel 1891 Artusi scrisse che alcuni bandivano l’aglio dalla cucina.'], dom: 'Perché proteggere per legge il nome di un cibo?' },
  { k: 'FE', n: 'I detti sull’acqua', ep: '1889', att: 'documento', conc: 'Le varietà di una lingua', motto: 'mulin: mulino. aqua: acqua.', anni: [1889, 1889], fatti: ['Il detto è nel vocabolario ferrarese di Luigi Ferri.', 'Il ferrarese ripete il soggetto: «tuti i tira».', 'A Comacchio e a Bondeno si parla in modo diverso.'], dom: 'Che cosa si perde quando nessuno parla più un dialetto?' },
  { k: 'LA', n: 'L’ambra contro il mal di gola', ep: 'I secolo', att: 'documento', conc: 'Alfabeto e pronuncia', motto: 'sucinum: ambra. vinum: vino.', anni: [70, 80], fatti: ['L’ambra è resina fossile.', 'Le contadine del Po la portavano al collo.', 'Lo racconta Plinio il Vecchio.'], dom: 'Come si controlla se un rimedio funziona davvero?' },
  { k: 'EN', n: 'La musica di Belriguardo', ep: 'XV secolo', att: 'documento', conc: 'Suoni e lettere', motto: 'sun: sole. son: figlio. sea: mare.', anni: [1435, 1475], fatti: ['Belriguardo era una villa degli Este a Voghiera.', 'La corte ci passava l’estate.', 'Domenico da Piacenza chiamò «Belreguardo» un suo ballo.'], dom: 'Perché scriviamo ancora lettere che non si pronunciano più?' },
  { k: 'LIS', n: 'Le fornaci di Voghenza', ep: 'età romana', att: 'documento', conc: 'Forma, verso e movimento delle mani', motto: 'CASA e LIBRO, i tuoi primi segni.', anni: [1, 300], fatti: ['Le fornaci cuocevano argilla modellata a mano.', 'La LIS ha una sua grammatica.', 'Lo Stato italiano l’ha riconosciuta nel 2021.'], dom: 'Che cosa cambia, per una persona sorda, se a scuola c’è un interprete?' },
  { k: 'EL', n: 'L’acqua del Po', ep: 'I secolo', att: 'documento', conc: 'L’alfabeto greco', motto: 'hýdor: acqua. drama: dramma.', anni: [-20, 25], fatti: ['In greco il Po si scrive ΠΑΔΟΣ.', 'Lo nomina Strabone, geografo.', 'Molte lettere greche somigliano alle nostre.'], dom: 'Perché un geografo greco si interessava a un fiume così lontano?' },
  { k: 'COST', n: 'Articolo 9', ep: 'dal 1948', att: 'documento', conc: 'Tutelare ciò che è di tutti', motto: 'Tutela il paesaggio e il patrimonio storico e artistico della Nazione.', anni: [1948, 2026], fatti: ['La Costituzione è in vigore dal 1° gennaio 1948.', 'Nel 2022 si sono aggiunti ambiente, biodiversità ed ecosistemi.', 'I lavori della Cattedrale costano 15 milioni di euro pubblici.'], dom: 'Quale luogo vicino a te proteggeresti, e da che cosa?' },
  { k: 'CAT', n: 'La Cattedrale', ep: 'dal 1135', att: 'documento e leggenda', conc: 'Un edificio da leggere', motto: 'Iniziata nel 1135.', anni: [1135, 1300], fatti: ['Nicholaus scolpì il portale nel 1135.', 'I leoni del portale sono copie del 1829.', 'Madonna Ferrara è una leggenda.'], dom: 'Se una scultura è una copia, vale meno?' }];
// domande dell'arco: a memoria, senza immagini
const RIC = {
  INF: { d: '«L’[[arazzo|arazzo]] ha 12 mesi» è…', o: [[null, 'un’informazione', 1], [null, 'un dato', 0, 'Il numero ha già un contesto: i mesi dell’arazzo.'], [null, 'conoscenza', 0, 'Manca il legame con un’altra informazione.']], si: 'Un numero con il suo contesto: informazione.' },
  IT: { d: 'Quale è una frase completa?', o: [[null, 'Il gatto dorme', 1], [null, 'Il gatto grigio', 0, 'Manca il verbo.'], [null, 'Sui gradini', 0, 'Manca il verbo, e non si sa di chi si parla.']], si: 'C’è chi, il gatto, e c’è il verbo, «dorme».' },
  FE: { d: 'Il ferrarese di Comacchio, rispetto a quello di Bondeno, è…', o: [[null, 'un’altra varietà', 1], [null, 'più sbagliato', 0, 'Nessuna varietà è un errore.'], [null, 'identico', 0, 'Cambia da un luogo all’altro.']], si: 'Una varietà legata a un altro luogo.' },
  LA: { d: 'LVPVS, «lupo» in latino, si leggeva…', o: [[null, 'lupus', 1], [null, 'lvpvs', 0, 'Qui le V valgono U.'], [null, 'lopos', 0, 'V vale U, non O.']], si: 'Lupus: qui V vale U.' },
  EN: { d: 'Quale parola si pronuncia come «sun»?', o: [[null, 'son', 1], [null, 'soon', 0, '«Soon» ha la U lunga.'], [null, 'moon', 0, '«Moon» ha la U lunga.']], si: '«Son»: lettere diverse, stesso suono.' },
  LIS: { d: 'CASA e LIBRO, in LIS, hanno uguale…', o: [[null, 'la forma della mano', 1], [null, 'il movimento delle mani', 0, 'In CASA si toccano le punte, in LIBRO le mani si aprono.'], [null, 'il suono', 0, 'La LIS non usa suoni.']], si: 'La mano è piatta in tutti e due i segni.' },
  EL: { d: 'La lettera greca Ρ si legge…', o: [[null, 'R', 1], [null, 'P', 0, 'La P greca è Π.'], [null, 'D', 0, 'La D greca è Δ.']], si: 'Si legge R.' }
};
// Fonti della facciata: Emilia-Romagna Turismo e TCI (leoni e telamoni copie del 1829, grifi, dannati ed eletti, abito da pellegrino);
// tesi UniPd «Cattedrale di Ferrara» (Barotti: statua di Alberto, 25 marzo 1393); ilturista.info (domanda sulle due metà);
// mondimedievali.net (testa romana, Madonna Ferrara); Wikipedia (busto e lapide di Clemente VIII);
// forme e colori da fotografie di A. Mosti ed E. Sammarini su Pexels. Segni CASA e LIBRO: filmati della Grammatica della LIS, Edizioni Ca' Foscari 2022 (CC BY-NC-SA 4.0), confronto in segni/FONTI.md; SABAP Bologna, rapporto 2025 (terremoto, 15 milioni di euro).
