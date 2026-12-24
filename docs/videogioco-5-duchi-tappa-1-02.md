---
titolo: 'Videogioco "I cinque duchi": Tappa 1-2 (Loggia dei Merciai), bozza della specifica dei sette livelli con il modello di livello'
tipo: normativo
versione: 0.1
data: 2026-12-24
autore: Pietro Fabbri (con Claude)
implementazione: nessuna. È una bozza su carta. Nel prototipo la tappa 1-2 compare solo come "?" sulla mappa
documenti collegati: videogioco-5-duchi-modello-di-livello.md, videogioco-5-duchi-tappa-1-01.md, videogioco-5-duchi-metodo.md, videogioco-5-duchi-lingue.md, videogioco-5-duchi-premi.md, videogioco-5-duchi-gioco.md, videogioco-5-duchi-pedagogia.md, videogioco-5-duchi-quadro-trasversale.md, videogioco-5-duchi-anno1-mappa.md, videogioco-5-duchi-anno1-ferrara.md, videogioco-5-duchi-ritratti.md, videogioco-5-duchi-ripassi.md, videogioco-5-duchi-esercizi.md, videogioco-5-duchi-meccaniche.md, videogioco-5-duchi-curricolo.md
---

# Tappa 1-2. La Loggia dei Merciai: analogico e digitale

> **Stato: BOZZA 0.1, non approvata.** Serve a provare se il modello di livello regge su una seconda tappa. Niente di quello che è scritto qui è costruito. Anche la 1-1, che fa da esempio, è una bozza in attesa di approvazione: se cambia, cambia anche questa.

**Che cosa deve approvare Pietro** (i dettagli e le raccomandazioni sono nel §17):

1. chi parla: un «noi», i merciai, con un emblema al posto del volto;
2. lo staio di marmo come oggetto della tappa, accanto alla bilancia;
3. i tre dialoghi e il motto della carta;
4. lo spostamento del pin, che oggi cade dentro la Cattedrale;
5. i tre meccanismi nuovi: `bilancia`, `tacca`, `campiona`;
6. i due personaggi delle visioni: Guglielmo Adelardi e Crespino;
7. i testi autentici delle sei lingue;
8. i sette premi.

## Che cosa abbiamo imparato sul modello

Il modello regge: le quindici parti si riempiono tutte e nessuna è di troppo. In questi punti non basta o è ambiguo. **Il modello e la 1-1 non sono stati toccati.**

| # | Dove | Che cosa succede | Che cosa si potrebbe scrivere nel modello |
|---|---|---|---|
| 1 | Coerenza almeno 0,7 (parte 7) | Con 2 passaggi un errore dà 0,5; con 3 dà 0,67. Quindi 0,7 vuol dire «tutti giusti». Solo con 4 passaggi un errore passa (0,75) | dire «tutti i passaggi giusti», oppure chiedere almeno 4 passaggi |
| 2 | «4 giusti su 20» (parte 6) | Non dice se sono di seguito. Nel codice si sommano: al gradino 1 chi tocca a caso ci arriva dopo circa 9 esercizi (§7.6) | dire se contano di seguito, o aggiungere un tetto agli errori |
| 3 | Ripasso (parte 5) | È parte della soglia, ma la prima carta scade dopo un giorno. Chi gioca la 1-1 e la 1-2 lo stesso giorno non ha niente da ripassare | dire che cosa succede quando nessuna carta è in scadenza |
| 4 | Test di ingresso (parte 14) | Dopo una tappa sola la banca ha esattamente le dieci domande che servono: il test è sempre lo stesso | dire da quale tappa il test comincia, o quante domande servono in banca |
| 5 | Personaggio (parti 4 e 9) | Il modello pensa a una persona: prima persona, epoca, volto. P90 è un gruppo di tutte le epoche | una regola per i collettivi: «noi», emblema, un'epoca scelta e dichiarata |
| 6 | Aggancio (parte 2) | La tabella delle tappe dice che la bilancia misura in modo continuo. Ma con pesi campione la bilancia già conta. L'aggancio è classificato «forte» | un controllo dell'aggancio da chi conosce la materia, prima di scrivere la tappa |
| 7 | Luogo e zona (parte 2) | Il pin cade dentro un edificio; la scala è 1,25 m per tessera nella 1-1 e 2,0 m nei dati della 1-2; l'orientamento non è dichiarato | tre campi obbligatori: punto percorribile, scala, orientamento |
| 8 | Epoche | Borso muore nel 1471, la loggia comincia nel 1473, il rimando porta a Salinguerra, più di due secoli prima. Il modello non dice come si spiega il salto a chi gioca | una frase fissa della scheda di contesto, o un segno sulla linea del tempo |
| 9 | «Almeno un meccanismo nuovo» (§6 del modello) | Non dice quanto va specificato, né dove si registra | rimandare al catalogo di `esercizi.md`, con campi minimi |
| 10 | Arrotondamenti | Un peso a metà fra due tacche non ha una risposta sola. Il modello non chiede di dichiarare i casi vietati | una riga nella bottega: «casi esclusi dal generatore» |
| 11 | Dati collegati | `premi.json` porta ancora gli oggetti vecchi della 1-2 (per esempio «il delta blues»); le schede P90 e P05 indicano i livelli 1-4 e 1-3; nei file degli incontri Adelardi è un altro codice (§17.3) | un controllo che confronti questi file prima di aprire una tappa |
| 12 | Lunghezza | Sette livelli in un file solo: difficile da rileggere e da approvare a pezzi | un file per l'informatica e uno per le lingue, oppure un riassunto di una pagina per l'approvazione |
| 13 | A coppie o da soli (parte 1) | 5 livelli su 30 per ambito vanno fatti a coppie, ma nessuno assegna quali. Ogni tappa può solo dire «individuale» | una tabella per anno, decisa una volta |

---

## 0. Come si legge questo documento

Le sezioni sono le stesse della 1-1, con gli stessi numeri: la corrispondenza con le quindici parti del modello è nella tabella del suo §0. Anche i segni sono gli stessi:

| Segno | Che cosa vuol dire qui |
|---|---|
| **[proposta]** | scritto qui per la prima volta; si costruisce così se Pietro non dice altro |
| **[da approvare]** | è una scelta di Pietro: è nel §17 con una raccomandazione |
| **[da fare]** | manca, e il documento dice che cosa manca |
| **da verificare** | un fatto che non è stato riscontrato su una fonte aperta: nel gioco non entra finché non lo è |

Il segno [costruito] non compare: della 1-2 non è costruito niente.

**Limiti di testo dell'anno 1**: battute e righe «perché lo fai» di al massimo 18 parole, al massimo 4 battute per scena, consegne di al massimo 10 parole. Sono state contate con uno script.

---

## 1. Scheda

### 1.1 Il livello di informatica

| Voce | Valore |
|---|---|
| Livello | **1-2 · Analogico e digitale** (`dati/videogioco-5-duchi-livelli.json`, tipo `normale`) |
| Nodi della mappa dell'informatica (nucleo) | `B1.2` Segnale; grandezze analogiche e digitali · `B1.3` Discretizzazione: campionare nel tempo e quantizzare i valori (idea intuitiva) |
| Ripresa, prerequisiti integrati | nessuno nel file. Dalla 1-1 si riusa la parola *dato* |
| Prerequisiti di altre discipline | `A1.1.1`, `A1.1.2`, `A1.1.3` (come nel file) |
| Nota didattica | vuota nel file **[da fare]**: proposta nel §2.1 |
| Approfondimenti (visioni) | A1 `B1.7` Vantaggi e limiti del digitale · A2 `B1.8` Strumenti analogici e digitali a confronto |
| Luogo (pin) | Loggia dei Merciai, piazza Trento e Trieste, fianco sud della Cattedrale. Il pin va spostato (§3.1) **[da approvare]** |
| Personaggio obbligatorio | Mercanti, artigiani e cittadini (P90), personaggio collettivo. Qui: **i merciai della loggia, 1473** **[da approvare]** |
| Chi gioca | Borso |
| Aggancio | nella tabella delle tappe: «La bilancia a bracci misura in modo continuo (analogico); le monete si contano (digitale)». Proposta: aggiungere lo staio di marmo (§3.3) **[da approvare]** |
| Aggancio trasversale (chicca, non valutata) | Musica: «Suono continuo e note contate» (`quadro-trasversale.md` §2.3) |
| Processi di pensiero | *formulare un modello* · *controllare un risultato con un altro metodo* **[proposta]** |
| Modalità | individuale (§2.3) **[proposta]** |
| Motto (carta) | «Il mondo scorre; per scriverlo devi scegliere un passo.» **[da approvare]** |
| Figura | `emblema_P90.png`. Per i collettivi il progetto usa l'emblema, mai un volto (`gioco.md`) |
| Rimando | «Qui si parla di affari, ma in piazza si decide chi comanda: cerca Salinguerra.» → tappa 1-3 (`anno1-mappa.md` §2) |
| Premio | §10 e §17.1 **[da approvare]** |

### 1.2 I sette livelli della tappa in una tabella

| Ambito | Titolo del livello | Voce (oggetto, facoltativo) | Testo autentico | Processo | Premio proposto (categoria) |
|---|---|---|---|---|---|
| Informatica | Analogico e digitale | nessuna | lo staio di marmo e la bilancia degli speziali (§3.2) | formulare un modello; controllare con un altro metodo | la meridiana di Cassini in San Petronio (D) |
| `IT` | 2. Suoni e lettere | la zucca violina | Artusi 1891, ricetta n. 640 | scomporre | Trissino e le lettere nuove, 1524 (E) |
| `FE` | 2. Ferrara e il suo territorio linguistico | i detti sui mestieri e gli artigiani | Nannini 1805, prefazione | valutare un'affermazione | i Trepponti di Comacchio (D) |
| `LA` | 2. Quantità vocalica | l'acqua di Mercurio dei mercanti | Quintiliano, *Institutio oratoria* 1.7.2-3 | controllare un risultato con un altro metodo | un'iscrizione romana con gli apici (F) |
| `EN` | 2. Alphabet | la moresca sulla corda | *A Apple Pie*, Kate Greenaway, 1886 | scomporre | un *hornbook*, la tavoletta dell'alfabeto (E) |
| `SI` (LIS) | 2. Cultura sorda | il barbiere della piazza del Duomo | Convenzione ONU, articolo 30, paragrafo 4 | valutare un'affermazione | la seconda pagina del quaderno dei segni (K) |
| `EL` | 2. Pronuncia | lo sciroppo di more di gelso | Ateneo, *Deipnosofisti*, II 51b | formulare un modello | il vaso «della rondine» (B) |

I titoli sono di Pietro (`sorgenti/lingue/titoli_livelli.txt`). Quello del ferrarese nel file è scritto «Ferrara e il suo territorio linguistica»: qui è corretto in «linguistico», nel file no (§17.3).

---

## 2. Obiettivi, processi di pensiero, modalità, «perché lo fai»

### 2.1 Obiettivi del livello di informatica **[proposta]**

Alla fine lo studente sa:

1. riconoscere se una grandezza è **analogica** (scorre) o **digitale** (va a passi) (gradino 1);
2. trasformare una misura continua in numeri, con un **passo** scelto e a **momenti** scelti (gradino 2);
3. dire **quanto si sbaglia** e **che cosa si perde** fra due misure (gradino 3).

**Nota didattica proposta** per il campo vuoto: «Le parole *quantizzare* e *campionare* arrivano dopo il gesto: prima si mette il peso sul piatto, poi si dà il nome. *Digitale* non vuol dire *elettrico*: anche le monete si contano. I pareggi (un valore a metà fra due tacche) sono esclusi dagli esercizi.»

### 2.2 Processi di pensiero **[proposta]**

Ogni processo sta in due ambiti della tappa, e il passaggio si dice al giocatore.

| Processo | Dove | Il passaggio detto al giocatore |
|---|---|---|
| formulare un modello | informatica, `EL` | in `EL`: «Con i merciai hai scelto una regola per misurare. Ora scegli una regola per pronunciare.» |
| controllare un risultato con un altro metodo | informatica, `LA` | in `LA`: «Con i merciai hai pesato due volte. Ora controlli una vocale con il verso.» |
| scomporre | `IT`, `EN` | nel secondo dei due che apre: «Hai già diviso una parola in pezzi. Ora fallo in un'altra lingua.» |
| valutare un'affermazione | `FE`, `LIS` | nel secondo dei due che apre: «Hai già messo alla prova una frase. Eccone un'altra.» |

Rispetto alla 1-1 cambiano tutti i processi tranne *scomporre*, che torna in `EN` e passa da `EL` a `IT`.

**La domanda sul processo al gradino 3** è fissa e conta come un passaggio in più: «Come ci sei arrivato?», con tre risposte. Per *formulare un modello*: *ho scelto una regola e l'ho seguita* (giusta) · *ho ricordato il numero* · *ho tirato a indovinare*. Per *controllare con un altro metodo*: *ho rifatto il conto in un altro modo* (giusta) · *mi sono fidato del primo* · *ho tirato a indovinare*. Con questa domanda i passaggi diventano 3 o 4 (punto 1 della sezione iniziale).

### 2.3 Modalità **[proposta]**

Tutti e sette i livelli sono individuali. Il livello di informatica sarebbe però un buon candidato per il lavoro a coppie: due persone misurano la stessa cosa con due passi diversi e confrontano i numeri. La scelta dei cinque livelli su trenta non è ancora fatta (punto 13 della sezione iniziale) **[da approvare]**.

### 2.4 «Perché lo fai» **[proposta]**

| Ambito | La riga |
|---|---|
| Informatica | «Alleni a formulare un modello: dal mondo che scorre ai numeri. Serve a leggere ogni misura.» |
| `IT` | «Alleni a scomporre: suoni da una parte, lettere dall'altra. Serve a scrivere senza dubbi.» |
| `FE` | «Alleni a valutare un'affermazione: chi decide qual è il vero dialetto? Serve ad ascoltare chi parla.» |
| `LA` | «Alleni a controllare con un altro metodo: il verso dice se la vocale è lunga.» |
| `EN` | «Alleni a scomporre: l'alfabeto e i nomi delle lettere. Serve a dettare il tuo nome.» |
| `LIS` | «Alleni a valutare un'affermazione: una lingua porta con sé una cultura? Serve a incontrare le persone.» |
| `EL` | «Alleni a formulare un modello: una regola per leggere. Serve a pronunciare parole mai viste.» |

---

## 3. La tappa: luogo, racconto, zona percorribile

### 3.1 La zona **[da approvare]**

| Voce | Valore |
|---|---|
| Luogo | Loggia dei Merciai, lungo il fianco sud della Cattedrale. Nei dati aperti usati dal progetto è un edificio lungo circa 76,5 m e profondo circa 8 m (`dati/edifici_footprint.json`) |
| Pin di oggi | 44,835513 N, 11,619919 E (il civico 21). **Cade dentro la sagoma della Cattedrale**: non ci si può camminare |
| Pin proposto | in piazza, davanti alla loggia, circa 15 m a sud-sud-ovest del punto di oggi: è fuori da tutte le sagome. La 1-1 ha fatto lo stesso spostamento |
| Zona | cella di Voronoi del punto, entro 150 m. Va ricalcolata dopo lo spostamento |
| Scala | nei dati della 1-2 la griglia è 40 × 30 con 2,0 m per tessera; il modello e la 1-1 usano 1,25 m. Raccomandazione: 1,25 m |
| Orientamento | non dichiarato nei dati. Proposta: la loggia in alto, la piazza in basso, come la facciata nella 1-1 |
| Oggetti | i merciai davanti alla bottega centrale; lo staio di marmo e la Porta dei Mesi a metà del fianco; la torre dell'orologio come fondale. Le posizioni in metri si decidono con lo spostamento del pin **[da fare]** |
| Partenza | dal lato della facciata, dove finisce la 1-1 |
| Uscita | dopo la soglia, verso la tappa 1-3 |

Per scelta, qui non ci sono coordinate dentro la zona: non sono decise. Gli sprite sono tutti da disegnare; Borso esiste già.

### 3.2 Il racconto **[proposta]**

| # | Momento | Che cosa dicono le fonti | Grado |
|---|---|---|---|
| 1 | **Le botteghe contro il Duomo** | Prima della loggia c'erano già botteghe addossate alla Cattedrale; nel 1332 bruciarono (Cittadella, *Notizie*, pp. 94-95, che cita una cronaca) | documentato da una fonte che ne cita un'altra |
| 2 | **Lo staio di marmo** | A metà del fianco sud c'era la Porta dei Mesi, con scolpiti i simboli dei dodici mesi. Lì stava «uno stajo di marmo che serviva di pubblico esemplare», campione della misura ferrarese (Frizzi, II) | documentato (Frizzi cita un atto del 22 gennaio 1412) |
| 3 | **La misura del passo** | Alla stessa porta si teneva anche la misura del passo: una rubrica degli Statuti parla del «passo ferreo» (Frizzi, II) | documentato |
| 4 | **La bilancia degli speziali** | Lo statuto degli speziali del 1382 vuole bilance giuste e bollate. La prova: basta aggiungere una monetina (sotto la libbra «unius ferrarini parvi», da una libbra in su «unius aquilini grossi») perché il piatto scenda (Cittadella, *Notizie*, p. 363) | documentato |
| 5 | **La loggia** | Ideata nel 1468, cominciata nel marzo 1473 a spese degli «strazzaroli, o merciai»: colonne di marmo e sopra una terrazza (Frizzi, IV). Il Comune anticipò trecento ducati d'oro (Cittadella, p. 95) | documentato |
| 6 | **La terrazza** | Da lì principi e ricchi guardavano i tornei e le feste della piazza (Cittadella, p. 95) | documentato |

**Che cosa resta da verificare**: come è fatta oggi la loggia e quanto è rimasto del Quattrocento. Cittadella racconta che nel 1844 se ne cominciò una più ampia, poi sospesa. Nessuna pagina di oggi è stata aperta su questo punto: il gioco non dice «le colonne che vedi sono del 1473».

**Due salti di tempo da dichiarare.** Borso morì nel 1471: non vide mai la loggia. E Salinguerra, a cui manda il rimando, visse più di due secoli prima. Proposta: la scheda di contesto lo dice con una riga (§4). Il gioco è un viaggio di Borso nella città di tutti i tempi, e un viaggio così va detto.

### 3.3 L'aggancio, visto da vicino **[da approvare]**

L'aggancio della tabella va bene come partenza, ma ha una crepa: su una bilancia a due piatti l'**inclinazione** è continua, mentre il peso che si legge è una **somma di pesi campione**, quindi va già a passi. La proposta tiene la bilancia e rende esplicite le due facce:

- il **grano** che riempie lo staio sale senza salti: grandezza analogica;
- gli **stai** pieni si contano: uno, due, tre. È già un numero;
- la **bilancia** mostra il passaggio: la merce pesa quello che pesa, i pesi campione costringono a scegliere il numero più vicino;
- lo **statuto del 1382** aggiunge l'idea di errore ammesso: una monetina deve bastare a muovere il piatto.

### 3.4 I sette ingressi **[da fare]**

Informatica: i merciai. `IT`: il banco delle zucche. `FE`: la bottega con il detto. `LA`: il vaso dell'acqua di Mercurio. `EN`: la corda tesa. `LIS`: la bottega del barbiere. `EL`: il ramo di gelso. I colori delle frecce sono quelli da scegliere per tutte le tappe (1-1, §17.2, punto 11).

---

## 4. Scheda di contesto **[proposta]**

**1. Linea del tempo**, dal XII secolo a oggi, con la fascia dell'epoca **E2** della scheda P90. Segni: 1382 la bilancia degli speziali, 1412 lo staio, **1473 la loggia**. La carta di Maurelio è già sulla linea.

**2. Tre righe**:

| Riga | Testo |
|---|---|
| Dove siamo | «Sul fianco del Duomo, lungo la piazza dei mercati.» |
| Quando | «È il 1473. Borso non vide mai questa loggia: qui il viaggio salta il tempo.» |
| Che cosa succede intorno | «Si compra, si pesa, si misura. Le misure giuste stanno in piazza, uguali per tutti.» |

**3. Chi c'era prima e chi dopo.** Prima: San Maurelio (carta della 1-1). Dopo: vuoto. Dopo la visione A1 si aggiunge Guglielmo Adelardi.

**4. Etichetta di attendibilità**: **C**, collettivo (scheda P90). La frase: «C: nessuno di noi ha un nome qui. Le botteghe e le date sono documentate.»

---

## 5. Incontro **[da approvare]**

I merciai parlano al plurale. Non sono una persona inventata con un nome falso: sono un gruppo che le fonti ricordano come gruppo.

1. «Siamo i merciai. Vendiamo drappi e sete lungo il fianco del Duomo.» (*Cittadella, p. 95*)
2. «Nel 1473 cominciammo la loggia: colonne di marmo davanti alle botteghe.» (*Frizzi, IV*)
3. «Alla porta dei Mesi c'è uno staio di marmo: la misura uguale per tutti.» (*Frizzi, II*)
4. «Il grano scorre, le monete si contano. Vuoi capire la differenza?» → [Sì, proviamo] · [Non ancora]

Se Borso torna dopo «Non ancora»: «Il banco è aperto. Quando vuoi, pesiamo insieme.»

**Un dubbio**: lo staio è documentato nel 1412. Che fosse ancora lì nel 1473, quando la loggia coprì il fianco, è **da verificare**. Se Pietro preferisce non rischiare, la battuta 3 diventa: «Alla porta dei Mesi c'era uno staio di marmo: la misura uguale per tutti.»

---

## 6. Ripasso a distanza **[proposta]**

È la **prima tappa con un ripasso**. Regola: se la carta di Maurelio è in scadenza, 2 domande prima della bottega, pescate fra le quattro del §6 della 1-1. Se la 1-1 è stata giocata lo stesso giorno, la carta non è ancora in scadenza: la tappa parte senza ripasso e il gioco lo dice («Oggi niente ripasso: la carta di Maurelio torna domani.»). Il modello non prevede questo caso (punto 3 della sezione iniziale) **[da approvare]**.

**Le domande che la carta dei merciai porta alle tappe dopo**:

1. «L'ombra della meridiana: analogica o digitale?» · **analogica** · digitale · nessuna delle due.
2. «Pesi da 1, merce da 3,4: che cosa scrivi?» · **3** · 4 · 3,4.
3. «Misuri ogni ora. Che cosa succede fra due misure?» · **non lo sai** · niente · la media.
4. «Quale motto è sulla carta dei merciai?» · il motto vero e due falsi.

---

## 7. Bottega **[proposta]**

Per ogni gradino: 4 esercizi giusti su una pool di 20, diversa per ogni studente, senza domande ripetute. Il testo dopo un errore è «Non ancora», mai «Sbagliato».

### 7.1 I gradini

| Gradino | Nome | Meccanismi a rotazione | Passaggi |
|---|---|---|---|
| 0 | Esempio animato | 4 schermate: il grano sale nello staio · gli stai pieni si contano · la merce sta fra due pesi e si sceglie il più vicino · una linea curva diventa una fila di punti | nessuno |
| 1 | Riconosci | `smista` (due cesti: scorre, va a passi), `vf`, `intruso` | 1 |
| 2 | Trasforma | `bilancia`, `tacca`, `campiona`: **tutti e tre nuovi** | 1 |
| 3 | Collega | `errore` (peso, errore, errore massimo), `nascosto` (che cosa è caduto fra due misure), `conta` (quante misure, e se dimezzi l'intervallo) | 2 o 3, più la domanda sul processo |

Le parole difficili arrivano al gradino 0, dopo il gesto: *quantizzare* è scegliere il valore permesso più vicino; *campionare* è misurare solo in certi momenti.

### 7.2 I tre meccanismi nuovi **[da approvare]**

| Nome | Che cosa fa chi gioca | Interazione | Consegna |
|---|---|---|---|
| `bilancia` | mette pesi uguali finché il piatto è più vicino possibile all'equilibrio | trascina i pesi; il braccio si inclina senza scatti | «Metti i pesi: cerca il numero più vicino.» |
| `tacca` | legge un livello su un'asta graduata | tocca una tacca; il livello vero resta visibile | «Tocca la tacca più vicina al livello.» |
| `campiona` | sceglie quali misure tenere da una serie | tocca i punti sulla curva, a passo fisso | «Tieni solo le misure giuste.» |

La bilancia a pesi era già fra i meccanismi proposti in `esercizi.md`. Quando saranno costruiti, tutti e tre vanno aggiunti a quel catalogo.

### 7.3 Regole del generatore

- **I pareggi sono vietati**: un valore esattamente a metà fra due passi non esce mai, perché non avrebbe una risposta sola.
- Il valore vero non è mai già un multiplo del passo: ci sarebbe solo da copiarlo.
- Le due risposte sbagliate sono errori plausibili: il numero accanto, la distanza dall'altra parte, il passo intero al posto della metà.
- In `nascosto` il massimo è uno solo.
- Nei conti si usano interi (decimi), così non ci sono errori di virgola del computer.
- In `conta` la prima misura si fa dopo un intervallo intero: il testo lo dice, perché altrimenti le misure sarebbero una di più.

### 7.4 Il generatore

È codice vero, eseguito. Va riscritto in JavaScript quando si costruisce la tappa. Le tre banche del gradino 1 sono le liste in testa; in `VF`, 1 vuol dire vero.

```python
import random
NEED, POOL = 4, 20
AN = ["l'ombra di una meridiana", "la sabbia che scende in una clessidra", "il grano che riempie uno staio",
      "il liquido di un termometro", "il solco di un disco in vinile", "la voce che sale piano",
      "l'inclinazione dei bracci di una bilancia", "l'acqua che sale in una vasca"]
DI = ["le monete contate sul banco", "i rintocchi di una campana", "le tacche incise su un bastone",
      "il numero sul display di un orologio", "un brano salvato in un file", "le lettere di una parola scritta",
      "i pesi uguali messi su un piatto", "il punteggio di una partita"]
VF = [("Una grandezza analogica può valere anche 7,35.", 1), ("Digitale vuol dire elettrico.", 0),
      ("Le monete si contano: sono valori separati.", 1), ("L'ombra di una meridiana salta da un'ora all'altra.", 0),
      ("Arrotondare vuol dire scegliere il valore permesso più vicino.", 1), ("Con pesi più piccoli l'errore massimo cresce.", 0),
      ("Campionare vuol dire misurare solo in certi momenti.", 1), ("Fra due misure so sempre che cosa è successo.", 0),
      ("Un numero digitale può essere copiato uguale.", 1), ("Una misura digitale è sempre esatta.", 0)]

def it(d):                     # decimi interi -> scrittura italiana
    return f"{d//10},{d%10}" if d % 10 else str(d//10)
def vicino(w, p):              # multiplo di p più vicino a w (in decimi); i pareggi sono vietati
    assert 2*(w % p) != p
    return (w + p//2)//p*p
def scelte(r, giusta, altre):  # la giusta e due sbagliate, tutte diverse
    s = []
    for x in altre:
        if x != giusta and x not in s: s.append(x)
    o = [giusta] + s[:2]; assert len(o) == 3; r.shuffle(o); return o

def smista(r):
    a = r.random() < .5
    return dict(m="smista", q=r.choice(AN if a else DI), passi=[(["analogico", "digitale"], "analogico" if a else "digitale")])
def vf(r):
    t, v = r.choice(VF); return dict(m="vf", q=t, passi=[(["vero", "falso"], "vero" if v else "falso")])
def intruso(r):
    x, y = (AN, DI) if r.random() < .5 else (DI, AN)
    c = r.sample(x, 3); i = r.choice(y); o = c + [i]; r.shuffle(o)
    return dict(m="intruso", q=" / ".join(sorted(o)), passi=[(o, i)])
def peso(r, passi=(10, 20, 50)):
    p = r.choice(passi)
    while True:
        w = r.randint(p + 1, 199)
        if 2*(w % p) != p and w % p: return w, p
def bilancia(r):
    w, p = peso(r); n = vicino(w, p)//p
    return dict(m="bilancia", q=f"La merce pesa {it(w)}. Hai pesi da {it(p)}. Quanti ne metti?", w=w, p=p,
                passi=[(scelte(r, str(n), [str(n+1), str(n-1)]), str(n))])
def tacca(r):
    w, p = peso(r, (5, 10)); v = vicino(w, p); lo = w//p*p
    return dict(m="tacca", q=f"Il livello è {it(w)}. Le tacche sono ogni {it(p)}. Che cosa scrivi?", w=w, p=p,
                passi=[(scelte(r, it(v), [it(lo), it(lo+p), it(lo-p)]), it(v))])
def giornata(r):
    t = [r.randint(8, 14)]
    while len(t) < 8: t.append(t[-1] + r.choice([-2, -1, 1, 2]))
    return t
def campiona(r):
    while True:
        t = giornata(r); k = r.choice([2, 3]); f = lambda x: " ".join(map(str, x))
        g, a, b = f(t[::k]), f(t[1::k]), f(t[:len(t[::k])])
        if len({g, a, b}) == 3: break
    return dict(m="campiona", q=f"Temperature: {f(t)}. Parti dalla prima, tieni una misura ogni {k}.", t=t, k=k,
                passi=[(scelte(r, g, [a, b]), g)])
def errore(r):
    w, p = peso(r, (10, 20)); v = vicino(w, p); e = abs(w - v); lo = w//p*p
    return dict(m="errore", q=f"La merce pesa {it(w)}. Hai solo pesi da {it(p)}.", w=w, p=p, passi=[
        (scelte(r, it(v), [it(lo), it(lo+p), it(lo+2*p)]), it(v)),
        (scelte(r, it(e), [it(p - e), it(p), it(p + e)]), it(e)),
        (scelte(r, it(p//2), [it(p), it(2*p)]), it(p//2))])
def nascosto(r):
    while True:
        t = giornata(r); M = max(t); j = [i for i, x in enumerate(t) if x == M]
        visto = max(t[::2])
        if len(j) == 1: break
    c = j[0] % 2 == 1; assert c == (visto < M)
    si, no = "il massimo è caduto fra due misure", "il massimo è caduto su una misura"
    return dict(m="nascosto", q=f"Temperature vere: {' '.join(map(str, t))}. Tu ne misuri una sì e una no.", t=t, passi=[
        (scelte(r, str(visto), [str(M), str(M+1), str(M-1), str(M+2)]), str(visto)),
        ([si, no, "il termometro è rotto"], si if c else no)])
def conta(r):
    h, m = r.choice([1, 2, 3, 4]), r.choice([10, 20, 30]); n = h*60//m
    ore = "un'ora" if h == 1 else f"{h} ore"
    return dict(m="conta", q=f"Misuri ogni {m} minuti, per {ore}. La prima misura dopo {m} minuti.", h=h, min=m, passi=[
        (scelte(r, str(n), [str(n+1), str(n-1)]), str(n)),
        (scelte(r, str(2*n), [str(n), str(n//2)]), str(2*n)),
        (["più dettagli, più numeri da scrivere", "più dettagli, meno numeri", "niente"], "più dettagli, più numeri da scrivere")])

TIPI = {1: [smista, vf, intruso], 2: [bilancia, tacca, campiona], 3: [errore, nascosto, conta]}
def pool(g, seme):
    r = random.Random(f"{g}-{seme}"); out, visti, k = [], set(), 0
    while len(out) < POOL:
        e = TIPI[g][k % 3](r)
        if e["q"] not in visti: visti.add(e["q"]); out.append(e); k += 1
    return out
def controlla(semi=1000):
    n = 0
    for s in range(semi):
        for g in TIPI:
            P = pool(g, s); assert len(P) == POOL == len({e["q"] for e in P})
            for e in P:
                n += 1
                for o, ok in e["passi"]: assert o.count(ok) == 1 and len(set(o)) == len(o)
    return n
if __name__ == "__main__":
    print("esercizi controllati:", controlla())
```

### 7.5 Esercizi risolti

Un'estrazione completa dei gradini 2 e 3 (seme 102). In grassetto la risposta giusta, fra parentesi le due sbagliate; la freccia separa i passaggi. Le domande dei passaggi sono: per `errore` «Che peso scrivi? Di quanto sbagli? Con questi pesi, quanto puoi sbagliare al massimo?»; per `nascosto` «Qual è il massimo che vedi? Che cosa è successo?»; per `conta` «Quante misure fai? E se dimezzi l'intervallo? Che cosa cambia?».

**Gradino 2**

| Meccanismo | Domanda | Risposta |
|---|---|---|
| `bilancia` | La merce pesa 2,1. Hai pesi da 1. Quanti ne metti? | **2** (3 · 1) |
| `tacca` | Il livello è 19,4. Le tacche sono ogni 0,5. Che cosa scrivi? | **19,5** (19 · 18,5) |
| `campiona` | Temperature: 8 9 10 8 10 12 13 15. Parti dalla prima, tieni una misura ogni 3. | **8 8 13** (9 10 15 · 8 9 10) |
| `bilancia` | La merce pesa 7,7. Hai pesi da 1. Quanti ne metti? | **8** (9 · 7) |
| `tacca` | Il livello è 9,1. Le tacche sono ogni 0,5. Che cosa scrivi? | **9** (8,5 · 9,5) |
| `campiona` | Temperature: 11 9 10 9 11 9 8 9. Parti dalla prima, tieni una misura ogni 3. | **11 9 8** (11 9 10 · 9 11 9) |
| `bilancia` | La merce pesa 2,6. Hai pesi da 1. Quanti ne metti? | **3** (2 · 4) |
| `tacca` | Il livello è 18,3. Le tacche sono ogni 1. Che cosa scrivi? | **18** (19 · 17) |
| `campiona` | Temperature: 10 8 6 7 6 8 6 5. Parti dalla prima, tieni una misura ogni 3. | **10 7 6** (8 6 5 · 10 8 6) |
| `bilancia` | La merce pesa 17,8. Hai pesi da 2. Quanti ne metti? | **9** (8 · 10) |
| `tacca` | Il livello è 4,7. Le tacche sono ogni 0,5. Che cosa scrivi? | **4,5** (4 · 5) |
| `campiona` | Temperature: 9 7 6 7 9 8 7 8. Parti dalla prima, tieni una misura ogni 2. | **9 6 9 7** (7 7 8 8 · 9 7 6 7) |
| `bilancia` | La merce pesa 9,3. Hai pesi da 1. Quanti ne metti? | **9** (10 · 8) |
| `tacca` | Il livello è 4,3. Le tacche sono ogni 0,5. Che cosa scrivi? | **4,5** (3,5 · 4) |
| `campiona` | Temperature: 12 10 8 7 6 7 6 4. Parti dalla prima, tieni una misura ogni 2. | **12 8 6 6** (10 7 7 4 · 12 10 8 7) |
| `bilancia` | La merce pesa 10,2. Hai pesi da 1. Quanti ne metti? | **10** (11 · 9) |
| `tacca` | Il livello è 6,2. Le tacche sono ogni 1. Che cosa scrivi? | **6** (7 · 5) |
| `campiona` | Temperature: 14 15 17 16 14 12 10 11. Parti dalla prima, tieni una misura ogni 2. | **14 17 14 10** (15 16 12 11 · 14 15 17 16) |
| `bilancia` | La merce pesa 3,7. Hai pesi da 1. Quanti ne metti? | **4** (5 · 3) |
| `tacca` | Il livello è 1,3. Le tacche sono ogni 1. Che cosa scrivi? | **1** (2 · 0) |

**Gradino 3**

| Meccanismo | Domanda | Passaggi |
|---|---|---|
| `errore` | La merce pesa 11,4. Hai solo pesi da 1. | **11** (13 · 12) → **0,4** (0,6 · 1) → **0,5** (2 · 1) |
| `nascosto` | Temperature vere: 11 13 12 14 15 17 15 13. Tu ne misuri una sì e una no. | **15** (18 · 17) → **il massimo è caduto fra due misure** (il massimo è caduto su una misura · il termometro è rotto) |
| `conta` | Misuri ogni 10 minuti, per un'ora. La prima misura dopo 10 minuti. | **6** (7 · 5) → **12** (3 · 6) → **più dettagli, più numeri da scrivere** (più dettagli, meno numeri · niente) |
| `errore` | La merce pesa 17,1. Hai solo pesi da 1. | **17** (18 · 19) → **0,1** (0,9 · 1) → **0,5** (1 · 2) |
| `nascosto` | Temperature vere: 10 9 8 9 10 12 13 15. Tu ne misuri una sì e una no. | **13** (16 · 15) → **il massimo è caduto fra due misure** (il massimo è caduto su una misura · il termometro è rotto) |
| `conta` | Misuri ogni 20 minuti, per 2 ore. La prima misura dopo 20 minuti. | **6** (5 · 7) → **12** (6 · 3) → **più dettagli, più numeri da scrivere** (più dettagli, meno numeri · niente) |
| `errore` | La merce pesa 18,2. Hai solo pesi da 1. | **18** (19 · 20) → **0,2** (1 · 0,8) → **0,5** (2 · 1) |
| `nascosto` | Temperature vere: 11 9 7 6 5 6 7 8. Tu ne misuri una sì e una no. | **11** (10 · 12) → **il massimo è caduto su una misura** (il massimo è caduto fra due misure · il termometro è rotto) |
| `conta` | Misuri ogni 30 minuti, per 2 ore. La prima misura dopo 30 minuti. | **4** (3 · 5) → **8** (2 · 4) → **più dettagli, più numeri da scrivere** (più dettagli, meno numeri · niente) |
| `errore` | La merce pesa 13,6. Hai solo pesi da 1. | **14** (15 · 13) → **0,4** (1 · 0,6) → **0,5** (1 · 2) |
| `nascosto` | Temperature vere: 11 12 11 13 15 13 12 13. Tu ne misuri una sì e una no. | **15** (14 · 16) → **il massimo è caduto su una misura** (il massimo è caduto fra due misure · il termometro è rotto) |
| `conta` | Misuri ogni 10 minuti, per 3 ore. La prima misura dopo 10 minuti. | **18** (17 · 19) → **36** (9 · 18) → **più dettagli, più numeri da scrivere** (più dettagli, meno numeri · niente) |
| `errore` | La merce pesa 13,6. Hai solo pesi da 2. | **14** (12 · 16) → **0,4** (1,6 · 2) → **1** (4 · 2) |
| `nascosto` | Temperature vere: 8 7 8 10 8 6 4 2. Tu ne misuri una sì e una no. | **8** (11 · 10) → **il massimo è caduto fra due misure** (il massimo è caduto su una misura · il termometro è rotto) |
| `conta` | Misuri ogni 30 minuti, per un'ora. La prima misura dopo 30 minuti. | **2** (1 · 3) → **4** (1 · 2) → **più dettagli, più numeri da scrivere** (più dettagli, meno numeri · niente) |
| `errore` | La merce pesa 8,1. Hai solo pesi da 1. | **8** (9 · 10) → **0,1** (1 · 0,9) → **0,5** (2 · 1) |
| `nascosto` | Temperature vere: 9 11 9 8 10 8 6 8. Tu ne misuri una sì e una no. | **10** (11 · 12) → **il massimo è caduto fra due misure** (il massimo è caduto su una misura · il termometro è rotto) |
| `conta` | Misuri ogni 20 minuti, per 3 ore. La prima misura dopo 20 minuti. | **9** (8 · 10) → **18** (4 · 9) → **più dettagli, più numeri da scrivere** (più dettagli, meno numeri · niente) |
| `errore` | La merce pesa 7,4. Hai solo pesi da 1. | **7** (9 · 8) → **0,4** (1 · 0,6) → **0,5** (1 · 2) |
| `nascosto` | Temperature vere: 11 9 10 8 7 9 7 8. Tu ne misuri una sì e una no. | **11** (10 · 12) → **il massimo è caduto su una misura** (il massimo è caduto fra due misure · il termometro è rotto) |

**Tre soluzioni per esteso.**

- *Errore.* Merce da 11,4 con pesi da 1. I multipli vicini sono 11 e 12; 11 dista 0,4 e 12 dista 0,6. Si scrive 11, l'errore è 0,4. Nel caso peggiore il valore sta quasi a metà fra due pesi: l'errore non supera mai 0,5, la metà del passo.
- *Nascosto.* Temperature 11 13 12 14 15 17 15 13, una sì e una no: si tengono 11, 12, 15, 15. Il massimo visto è 15, quello vero è 17: è caduto fra due misure.
- *Conta.* Ogni 20 minuti per 2 ore: 120 : 20 = 6 misure. Ogni 10 minuti: 12. Più dettagli, ma il doppio dei numeri da scrivere.

### 7.6 Come sono stati controllati

- Il generatore è stato eseguito su mille semi: 60 000 esercizi, ognuno con una sola risposta giusta, tre scelte diverse al gradino 2 e nessuna domanda ripetuta nella stessa pool.
- Un secondo programma, scritto a parte, legge solo il testo delle domande e le risolve per forza bruta (prova tutti i pesi, conta i minuti uno a uno): su 300 semi, 18 000 esercizi, le risposte coincidono tutte. Per `vf` e per le liste analogico/digitale il controllo è una rilettura a mano, perché lì la risposta è un giudizio.
- Rispondendo a caso al gradino 1, i 4 giusti arrivano in media dopo circa 9 esercizi (simulazione). È il punto 2 della sezione iniziale.

**Due affermazioni da spiegare a chi sbaglia.** «Digitale vuol dire elettrico» è falso: digitale vuol dire a passi, e le monete erano già a passi. «Una misura digitale è sempre esatta» è falso: contare è esatto, ma misurare con un passo lascia un errore.

---

## 8. Soglia e pausa

**Soglia di informatica**: 4 esercizi validi al gradino 3, con esito giusto e coerenza almeno 0,7. Con 3 passaggi vuol dire tutti giusti; con 4 è ammesso un errore. Per non avere due misure diverse nello stesso gradino, la bozza propone: **tutti i passaggi giusti, tranne al massimo la domanda sul processo** **[da approvare]**. Il ripasso, quando c'è, fa parte della soglia.

**Pausa di autoregolazione**: come nella 1-1, dopo due errori di fila. Un'idea in più, facoltativa: il cerchio diventa il braccio della bilancia che oscilla e si ferma.

---

## 9. Carta del personaggio **[da approvare]**

| Campo | Valore |
|---|---|
| Figura | `emblema_P90.png` |
| Nome, epoca | I merciai della loggia · 1473 |
| Attendibilità | C |
| Concetto | Analogico, digitale, passo, errore |
| Motto | «Il mondo scorre; per scriverlo devi scegliere un passo.» |
| Padronanza | Bronzo · primo ripasso domani |

**Retro**: tre fatti: «Pagarono loro la loggia, dal 1473.» · «Accanto, uno staio di marmo faceva da misura per tutti.» · «Il Comune prestò trecento ducati d'oro.» Domanda critica (scheda P90): «Come cambia la vita quotidiana quando cambia il potere?»

---

## 10. Premio di informatica **[da approvare]**

`dati/premi.json` assegna la categoria **D** (architettura), con il premio ancora vuoto. La proposta è la **meridiana di Cassini** in San Petronio a Bologna: la 1-1 l'aveva lasciata a questa tappa. Le tre righe e le prove sono nel §17.1.

---

## 11. Rimando e uscita

«Qui si parla di affari, ma in piazza si decide chi comanda: cerca Salinguerra.» (`anno1-mappa.md` §2) → tappa 1-3. Poi la riga di sistema: «Sono comparse due visioni: puoi seguirle, se vuoi.»

Il rimando va bene per il luogo, ma i merciai del 1473 parlano al presente di un uomo morto da più di due secoli. Alternativa: «Qui si parla di affari. Prima di noi, in piazza, comandava Salinguerra: cercalo.» **[da approvare]**

---

## 12. Visioni e slot facoltativi **[da approvare]**

| Visione | Personaggio | Meccanismo | Che cosa si fa |
|---|---|---|---|
| A1 · Vantaggi e limiti del digitale (`B1.7`) | Guglielmo Adelardi (P05, il facoltativo della tabella delle tappe), morto nel 1196 | `copia` (nuovo): confronta due copie e tocca le parole cambiate | una frase copiata a mano cinque volte, e la stessa copiata come numeri: la prima cambia, la seconda no |
| A2 · Strumenti a confronto (`B1.8`) | Crespino, l'uomo che nel 1554 ribatteva le ore sulla torre | `coppie`: collega lo strumento analogico al suo parente digitale | meridiana e orologio a cifre · termometro a colonna e termometro a cifre · disco in vinile e musica in un file · bilancia a bracci e bilancia da cucina a cifre |

**Perché Adelardi.** Frizzi (II) racconta la storia della sua lapide: sepolta sotto il pavimento del Duomo, ritrovata nel 1712 «infranta e corrosa», trascritta «a grande stento» da Baruffaldi, incisa di nuovo su un'altra pietra nel 1721. È una copia di una copia. La lapide dice «hoc de marmore templum».

1. «Sono Guglielmo degli Adelardi. Il mio nome fu inciso su una pietra del Duomo.»
2. «La pietra si ruppe. Qualcuno lesse, copiò, incise di nuovo.»
3. «Una copia a mano può sbagliare. Una copia di numeri si può controllare.»

Le battute 2 e 3 parlano di fatti dopo la sua morte: è un'eccezione alla regola «solo della loro epoca». In alternativa le dice la riga di sistema. **La frase da copiare nell'esercizio è inventata e il gioco lo dice**: non si fanno passare per veri errori che Baruffaldi non ha fatto. L'altra faccia va mostrata subito: un file si legge solo se c'è ancora la macchina che lo legge, la pietra no.

**Perché Crespino.** Il 9 febbraio 1554 il Comune pagò un orologio nuovo per la torre del palazzo della Ragione, e l'orologio fu affidato a «Crespino che rebate le hore» (Cittadella, *Notizie*, p. 310). Il primo orologio pubblico di Ferrara è dell'agosto 1362 (Cittadella, p. 309 e seguenti; Frizzi, III).

1. «Sono Crespino. Sto sulla torre e ribatto le ore a mano.»
2. «Il sole gira piano. Io do colpi: uno, due, tre.»
3. consegna: «Collega ogni strumento al suo parente a cifre.»

Crespino non ha una scheda: serve un codice nuovo e un emblema **[da fare]**. Di lui si sa solo questo.

---

## 13. Chicche **[proposta]**

| Chicca | Che cosa dice o fa | Fonte |
|---|---|---|
| Lo staio di marmo | Versi il grano: il livello sale liscio. Poi conti gli stai: «Il grano scorre. Gli stai si contano.» | Frizzi, II |
| **Suono e note** (aggancio trasversale, Musica) | Tieni premuto: un suono sale senza salti. Tocchi i tasti: sale a gradini. «Le note sono i passi del suono.» | `quadro-trasversale.md` §2.3 |
| La terrazza | «Da quassù i principi guardavano i tornei.» | Cittadella, p. 95 |
| Mestieri vietati | «Nel 1574 la Chiesa vietò in queste botteghe i mestieri sporchi o rumorosi.» Tocchi quelli che secondo te disturbavano | Cittadella, p. 95. Fu una visita decretata dal papa Pio V; chi la fece è **da verificare** |
| La monetina | Aggiungi una monetina al piatto: «Se non si muove, la bilancia non era giusta.» | statuto degli speziali del 1382, in Cittadella, p. 363 |

---

## 14. I sei livelli linguistici

### 14.0 Regole comuni

Valgono quelle della 1-1 (§14.0): il testo autentico viene prima del nucleo; gradino 1 comprensione, gradino 2 trasformazione e produzione a tessere, gradino 3 piccola sfida, soglia di 4 validi; testo libero e osservazione fuori soglia; l'oggetto di interazione è facoltativo e non dà punti. **Le pool da venti sono [da fare]** per tutte e sei: qui ci sono i tipi di esercizio, con esempi risolti. In grassetto la risposta giusta.

**Il filo della tappa.** Le sei lingue girano intorno alla stessa idea dell'informatica: la voce scorre, la scrittura va a passi. L'italiano ha più suoni che lettere, il latino divide le vocali in due sole durate, il greco ha una regola per leggere, l'inglese recita l'alfabeto, il ferrarese cambia da un paese all'altro. **Non tutto entra nel filo**: la cultura sorda non è un esempio di digitale, e non va forzata.

**Il test di ingresso** della 1-2 pesca, per ogni lingua, fra le dieci domande portate dalla 1-1. Le dieci di questa tappa servono dalla 1-3 in poi.

**Immagini**: per tutte e sei le voci non c'è ancora un'immagine scelta. Vanno cercate con licenza libera o disegnate a mano, mai generate da un'IA **[da fare]**.

### 14.1 Italiano: «2. Suoni e lettere»

**Obiettivo.** Lo studente sa che i suoni e le lettere non sono la stessa cosa, e riconosce quando una lettera ha due suoni o un suono ha due lettere.

**Nucleo.** Le lettere si vedono, i suoni si sentono. In italiano quasi sempre coincidono, ma non sempre: la *c* cambia suono, e a volte servono due lettere per un suono solo.

**Testo autentico**: Pellegrino Artusi, *La scienza in cucina e l'arte di mangiar bene*, ricetta **n. 640, «Torta di zucca gialla»** (`fonti/italiano/artusi_la_scienza_in_cucina_etc.txt`, riscontrato):

> «Questa torta si fa d'autunno o d'inverno, quando la zucca gialla si trova in vendita dagli ortolani. […] Sbucciate la zucca, pulitela dai filamenti superficiali e grattatela sopra un canovaccio.»

*Azione*: «Tocca ogni *c* che suona come in *cena*.» Attese: *Sbucciate*, *superficiali*, la seconda di *canovaccio*.

**Esempi.** *che*: tre lettere, due suoni. *ortolani*: otto lettere, otto suoni. *canovaccio*: la *c* c'è due volte, con due suoni diversi. *gialla*: la *i* si scrive ma da sola non si sente.

**Comprensione** (gradino 1):

- `smista`: *zucca*, *dolci*, *canovaccio* (la prima *c*), *superficiali* in due cesti. **come in *casa***: zucca, canovaccio; **come in *cena***: dolci, superficiali.
- `vf`: «Ogni lettera ha un solo suono.» **falso**.
- `intruso`: *zucca*, *cena*, *canovaccio*, *casa*, guardando la prima *c*: **cena**.

**Produzione** (gradino 2, a tessere): `costruisci`: «Scrivi il verbo di *buccia*.» Tessere s, bu, cci, a, re, chi → **sbucciare**. In testo libero, fuori soglia: «Scrivi una frase con *che*, *chi* e *ciò*.»

**Trasformazione** (gradino 2): `vesti`: «*Zucca* al plurale: che cosa cambia?» **si aggiunge la *h*, il suono resta** (zucche) · cambia il suono · non cambia niente.

**Osservazione** (non valutata): «Perché scriviamo *zucche* con la *h*, se la *h* non si sente?»

**Piccola sfida** (gradino 3, `conclusione`): «Un libro del 1549 stampa nel titolo ZVCHE e sotto Zucche» e «la verdura è la stessa» → «Che cosa concludi?» **la grafia non era ancora fissa** · sono due verdure · il suono era un altro → «Perché?» **la stessa pagina usa due grafie** · lo dice il titolo · il libro è vecchio.

**Confronto filologico**: Cristoforo da Messisbugo, *Banchetti*, Ferrara 1549, la ricetta degli uccelli «in Zuche»: il titolo in maiuscolo ha ZVCHE, il testo comincia «Piglia le Zucche monde» (`fonti/italiano/bub_gb_9yA8AAAAcAAJ.txt`). Il giocatore tocca le due differenze: *V* per *u*, una *c* o due. La lettura viene dall'OCR: va guardata la scansione **[da fare]**.

**Oggetto: la zucca violina.** Curiosità della bozza: «La piazza era il mercato delle erbe.» Messisbugo parla di zucche in generale: la parola *violina* non c'è. Da quando si chiami così è **da verificare**.

**Test, le dieci domande**: 3 `smista` sulla *c*; 2 lettere e suoni da contare; 2 vero o falso; 2 plurali con la *h*; 1 dal confronto. Tre scritte:

1. «*Che*: quanti suoni?» **due** · tre · uno.
2. «Quale *c* suona come in *cena*?» **dolci** · zucca · casa.
3. «*ZVCHE*, oggi:» **zucche** · zecche · succhi.

### 14.2 Ferrarese: «2. Ferrara e il suo territorio linguistico»

**Obiettivo.** Lo studente sa che il ferrarese cambia nel territorio, e sa chiedersi chi ha deciso quale fosse «quello vero».

**Nucleo.** Ogni vocabolario sceglie: quali parole mettere, di quale posto. Chi scrive un vocabolario dice anche dove sta il centro. Un altro autore potrebbe metterlo altrove.

**Testo autentico**: Francesco Nannini, *Vocabolario portatile ferrarese-italiano*, 1805, prefazione (`fonti/dialetto/vocabolarioporta00nannuoft.txt`, riscontrato; sciolti gli errori dell'OCR):

> «Quando dico raccolta di voci ferraresi, intendo di parlare di quelle che formano il Dialetto della Città di Ferrara, perchè allontanandosi da questo punto centrale del Basso Po, sia verso la Traspadana, sia all'Ovest, o al Sud, o al Sud-Est del Dipartimento, si odono bentosto de' vocaboli eterogenei, ed immischiati di quelli de' popoli conterminanti»

*Azione*: «Tocca le parole che dicono un luogo.» Attese: *Città di Ferrara*, *Basso Po*, *Traspadana*, *Ovest*, *Sud*, *Sud-Est*.

**Esempi.** Azzi (1857) scrive «Marzàr, chi vend i telagg» e lo traduce *Merciaio*: è il nome di chi teneva bottega qui. Lo stesso libro ha «Marzarié», *Merceria*. Il traduttore del progetto elenca cinque varietà del ferrarese, dalla città al Po (`varieta.json`, già usate nella 1-1).

**Comprensione** (gradino 1):

- `vf`: «Nannini raccoglie le parole di tutta la provincia.» **falso**: solo della città.
- `vf`: «Per Nannini, fuori città le parole si mescolano con quelle dei vicini.» **vero**.
- `smista`: *vocaboli*, *Traspadana*, *Dialetto*, *Basso Po* in due cesti: **luoghi** (Traspadana, Basso Po), **lingua** (vocaboli, Dialetto).

**Produzione** (gradino 2): `costruisci`: ricomporre il detto dell'oggetto, qui sotto. In testo libero, fuori soglia: «Come si parla dove abiti? Scrivi una parola che usate.» Si scrive una parola, mai chi l'ha detta.

**Trasformazione** (gradino 2): `vesti`: «*Eterogenei*, qui, vuol dire…» **di origine diversa** · sbagliati · antichi.

**Osservazione** (non valutata): «Se Nannini fosse nato a Comacchio, dove avrebbe messo il centro?»

**Piccola sfida** (gradino 3, `conclusione`): «Nannini tiene solo le parole della città» e «il traduttore elenca cinque varietà» → «Che cosa concludi?» **il vocabolario di Nannini è una scelta, non tutto il ferrarese** · Nannini mente · le altre varietà sono nuove → «Perché?» **lo dice lui stesso nella prefazione** · è un libro vecchio · parla solo di Ferrara.

**Confronto filologico**: nessuno a questo livello. Il confronto tra varietà della stessa parola chiede dati che il progetto non ha ancora.

**Oggetto: i detti sui mestieri.** Ferri, 1889, voce *Camisa*: «Chi lavora à 'na camisa e chi an' lavora n'à dò». Ferri lo spiega così: «Chi fila ha una camicia, e chi non fila ne ha due» (il primo *fila* nella scansione è guasto e si ricava dalla seconda metà). Tre esercizi facoltativi: ricomponi, abbina, trova *camicia*. Il detto è amaro, e fa discutere: chi lavora ha meno di chi non lavora? **Da proporre al traduttore** **[da fare]**: il detto non è nel suo elenco di proverbi.

**Test, le dieci domande**: 3 vero o falso su Nannini; 2 luoghi o lingua; 2 significati; 1 *marzàr*; 1 ricomposizione; 1 abbinamento. Tre scritte:

1. «Per Nannini il centro è…» **la città di Ferrara** · Comacchio · il Po.
2. «*Marzàr* in italiano:» **merciaio** · marzo · marciare.
3. «Un vocabolario contiene tutta la lingua?» **no, sceglie** · sì · solo se è grande.

### 14.3 Latino: «2. Quantità vocalica»

**Obiettivo.** Lo studente sa che in latino la durata di una vocale può cambiare il significato, e controlla la durata con il verso.

**Nucleo.** Le vocali latine possono essere brevi o lunghe, e la durata può cambiare la parola. Di solito non si scriveva: si capiva dal contesto, o dal ritmo del verso. Nei libri di scuola la lunga ha una lineetta (*ā*) e la breve una mezza luna (*ă*).

**Testo autentico**: Quintiliano, *Institutio oratoria* **1.7.2-3** (`fonti/latino/quintiliano-institutio-oratoria-1.txt`, riscontrato):

> «ut longis syllabis omnibus adponere apicem ineptissimum est […] sed interim necessarium […] ut "malus" arborem significet an hominem non bonum apice distinguitur, "palus" aliud priore syllaba longa, aliud sequenti significat»

(Mettere l'apice su tutte le sillabe lunghe è sciocchissimo, ma a volte serve: è l'apice a distinguere se *malus* vuol dire un albero o un uomo non buono; *palus* vuol dire una cosa se è lunga la prima sillaba, un'altra se è lunga la seconda.)

*Azione*: «Metti l'apice dove serve per capire.»

**Esempi.** *mālus* il melo, *malus* cattivo. *pālus* il palo, *palūs* la palude. *rosa* con *a* breve è il soggetto, *rosā* con *a* lunga è l'ablativo: Quintiliano dice anche questo, subito dopo.

**Comprensione** (gradino 1):

- `vf`: «Quintiliano vuole l'apice su tutte le lunghe.» **falso**.
- `smista`: *pālus*, *palūs*, *mālus*, *malus* con le figure: **palo, palude, melo, cattivo**.

**Produzione** (gradino 2): `costruisci`: «Metti la lineetta: *la palude*.» **palūs**.

**Trasformazione** (gradino 2): `vesti`: «*venit* con la *e* lunga vuol dire *venne*, con la breve *viene*. Leggi il verso e scegli.»

- Ovidio, *Fasti* 5.675: «huc venit incinctus tunica mercator» → la *e* è **breve**: **viene**.
- Ovidio, *Fasti* 5.645: «venit et Alcides, turba comitatus Achiva» → la *e* è **lunga**: **venne**.

**Osservazione** (non valutata): «In italiano *pésca* e *pèsca*: che cosa cambia, la durata o il suono?»

**Piccola sfida** (gradino 3, `conclusione`): «Un verso come questi comincia sempre con una sillaba lunga» e «il verso comincia con *venit*» → «Com'è la *e*?» **lunga** · breve · non si può sapere → «Allora vuol dire…» **venne** · viene · vino. Poi la domanda sul processo: il significato è stato controllato con il ritmo, un altro metodo. *Soluzione*: vē-ni-t‿et, lunga-breve-breve, è il primo piede dell'esametro.

**Confronto filologico**: con il greco, §14.7.

**Oggetto: l'acqua di Mercurio dei mercanti.** Ovidio, *Fasti* 5.673-692 (`fonti/latino/ovidio-fasti.txt`, riscontrato): il mercante attinge l'acqua vicino a porta Capena, si bagna i capelli con l'alloro e chiede perdono per gli imbrogli passati, poi anche per quelli futuri. Mercurio, dall'alto, ride. Il rito è di Roma: con la loggia condivide il mestiere, non il luogo.

**Test, le dieci domande**: 3 coppie di parole; 2 vero o falso su Quintiliano; 2 *venit*; 1 sull'apice; 1 sull'ablativo; 1 sul mercante. Tre scritte:

1. «*pālus* o *palūs*: qual è la palude?» **palūs** · pālus · tutte e due.
2. «L'apice serve a…» **distinguere parole uguali** · fare più bello · separare le parole.
3. «Come sappiamo se una vocale era lunga?» **anche dal ritmo dei versi** · da registrazioni · non si sa.

### 14.4 Inglese: «2. Alphabet»

**Obiettivo.** Lo studente dice l'alfabeto inglese e sa dettare una parola lettera per lettera.

**Nucleo.** L'inglese ha 26 lettere, e ogni lettera ha un nome. Il nome non è il suono che fa nella parola: per dettare servono i nomi, per leggere servono i suoni.

**Testo autentico**: *A Apple Pie*, illustrato da Kate Greenaway, 1886 (Project Gutenberg n. 15809, pagina aperta). È una filastrocca: ogni lettera fa qualcosa alla torta.

> «A APPLE PIE» · «B BIT IT» · «T TOOK IT» · «U V W X Y Z ALL HAD A LARGE SLICE AND WENT OFF TO BED»

*Azione*: «Metti in ordine le lettere.» Le tessere sono le strofe.

**Esempi.** *B bit it*: *bit* è il passato di *bite*, mordere. *T took it*: *took* è il passato di *take*, prendere. Il nome della lettera *B* si sente all'inizio di *bee*, quello della *T* di *tea*.

**Comprensione** (gradino 1): `vf`: «B ha dato un morso alla torta.» **vero**. `intruso`: *bit*, *took*, *had*, *pie*: quale non è un verbo? **pie**.

**Produzione** (gradino 2): `costruisci`: ascolti sei lettere, L, O, G, G, I, A, e le metti in fila: **LOGGIA**. In testo libero, fuori soglia: «Write one line for the letter L.»

**Trasformazione** (gradino 2): `vesti`: «*B bit it* è successo ieri. Oggi?» **B bites it** · B bit it · B bited it.

**Osservazione** (non valutata): «Perché le ultime sei lettere stanno tutte in una riga?»

**Piccola sfida** (gradino 3, `tripla`): tre carte ascoltate, tre lettere. *A*, *E*, *I*: i nomi inglesi confondono chi parla italiano, perché il nome di *E* suona come la nostra *i*. Poi: «Quale lettera scrivi se senti la nostra *i*?» **E** · I · A.

**Confronto filologico**: nessuno. La filastrocca esisteva prima del libro del 1886, in versioni diverse: la storia è **da verificare**, e per ora non si racconta.

**Oggetto: la moresca sulla corda.** Nel 1502, per l'ingresso di Lucrezia Borgia, un funambolo ballò «su due corde alla moresca, tutt'armato come guerriero». Poi lui e un altro scesero dalle torri di Rigobello e della Ringhiera, e arrivarono nello stesso punto accanto alla Cattedrale (Cittadella, *Notizie*, capitolo su cerretani e saltimbanchi, riscontrato). Il ponte con l'inglese è *morris dance*, che secondo la bozza della voce viene da *moresco* (Encyclopaedia Britannica 1911, pagina non riaperta qui: **da verificare**).

**Test, le dieci domande**: 3 nomi delle lettere ascoltati; 2 dettati; 2 ordine alfabetico; 2 passati (*bit*, *took*); 1 sul testo. Tre scritte:

1. «Quante lettere ha l'alfabeto inglese?» **26** · 21 · 24.
2. «*Took* è il passato di…» **take** · talk · tea.
3. «Dopo la *Q* viene…» **R** · S · P.

### 14.5 LIS: «2. Cultura sorda» **[da approvare]**

**Obiettivo.** Lo studente sa che intorno a una lingua dei segni c'è una comunità con una sua cultura, e che un accordo internazionale lo riconosce.

**Nucleo.** Le persone che segnano condividono una lingua, e con la lingua storie, modi di salutarsi, di raccontare, di stare insieme. Si chiama cultura sorda. *Questo testo va riletto da persone sorde prima di entrare nel gioco* **[da fare]**.

**Testo autentico**: Convenzione ONU sui diritti delle persone con disabilità, **articolo 30**, «Partecipazione alla vita culturale, alla ricreazione, al tempo libero e allo sport», paragrafo 4 (traduzione italiana aperta il 24/12/2026 su justement.ch). Il paragrafo comincia:

> «Le persone con disabilità hanno diritto, su base di uguaglianza con gli altri, al riconoscimento e al sostegno»

e continua nominando la loro identità culturale e linguistica, comprese le lingue dei segni e la cultura dei sordi. Le ultime parole vanno copiate alla lettera dalla fonte prima di costruire **[da fare]**. Il video in LIS dell'articolo 30 dovrebbe essere nella stessa raccolta usata dalla 1-1: file e licenza **da verificare**.

*Azione*: «Guarda il video, poi tocca *cultura* nel testo.»

**Esempi.** Nella 1-1 l'articolo 2 diceva che cos'è una lingua; qui l'articolo 30 parla di cultura. La storia della comunità sorda in Italia ha date importanti, come il congresso di Milano del 1880: **da verificare**, nessuna pagina è stata aperta.

**Comprensione** (gradino 1): `vf`: «L'articolo parla solo di sport.» **falso**. `intruso`: *lingua*, *storie*, *arte*, *statura*: quale non è una parte della cultura? **statura**.

**Produzione**: la seconda pagina del quaderno dei segni: un segno visto nel video, descritto con mano, luogo e movimento. La valuta il docente.

**Trasformazione** (gradino 2): `costruisci`: il gesto del barbiere, «tagliare i capelli con le forbici e il pettine», diviso in forma della mano, luogo, movimento. Si descrive un gesto, non un segno della LIS.

**Osservazione** (non valutata): «Come chiami una persona che non ti sente? Trova tre modi.»

**Piccola sfida** (gradino 3, `conclusione`): la frase da valutare è «I sordi sono soltanto persone che non sentono». Indizi: «hanno una lingua» e «un accordo dell'ONU riconosce la loro cultura» → **la frase dice troppo poco: c'è anche una cultura** · la frase è esatta · non si può sapere → «Perché?» **una lingua si tramanda e fa comunità** · l'ONU non sbaglia mai · è gentile dirlo.

**Confronto filologico**: nessuno, come nella 1-1.

**Oggetto: il barbiere della piazza del Duomo.** Il 22 gennaio 1412 maestro Bonaventura, barbiere, compra una bottega fra la piazza e la Cattedrale, accanto a quella dell'«uffizio delle biade» che teneva lo staio del Comune (Frizzi, II, riscontrato). Porta il giocatore accanto alla misura pubblica, cioè all'oggetto dell'informatica. Non ha però nessun legame con la cultura sorda: è solo il mestiere di cui si descrive il gesto.

**Test, le dieci domande**: 3 sull'articolo; 2 gesto o segno; 2 sulla parola *cultura*; 2 sui parametri; 1 su come si chiama l'attenzione. Tre scritte:

1. «L'articolo 30 parla di…» **cultura** · strade · scuola.
2. «Una lingua dei segni ha una cultura?» **sì, quella di chi la usa** · no · solo in Italia.
3. «Il gesto del barbiere è un segno della LIS?» **no, imita un mestiere** · sì · solo se è veloce.

### 14.6 Greco: «2. Pronuncia»

**Obiettivo.** Lo studente legge ad alta voce una frase greca con una regola scelta e dichiarata.

**Nucleo.** Nessuno ha registrato il greco antico. Per leggerlo si sceglie una pronuncia, cioè un modello: a scuola si usa quella detta erasmiana, in Grecia si legge come il greco di oggi. L'importante è dire quale si usa e seguirla.

**Testo autentico**: Ateneo, *Deipnosofisti* (I sapienti a banchetto), **II 51b**, ed. Meineke 1858; parla il medico Difilo di Sifno (`fonti/greco/ateneo-deipnosophistae-meineke-1858.txt`; il numero è riscontrato sull'apparato e sull'indice del file):

> «τὰ δὲ συκάμινα, ἃ καὶ μόρα λέγεται»

(«I *sykámina*, che si chiamano anche *móra*»: sono le more di gelso.) *Azione*: «Trova la parola che riconosci.» **μόρα**.

**Esempi** (pronuncia scolastica): μόρα si legge *móra*. συκάμινα: la υ è una *u* stretta, come in francese, e la κ è sempre dura. καὶ si legge *kái*. λέγεται: la γ è dura anche davanti a *e*. Le regole vanno ricontrollate su una grammatica **[da fare]**.

**Comprensione** (gradino 1): `vf`: «La γ di λέγεται suona come in *gelo*.» **falso**: è dura, come in *gatto*. `smista`: μόρα, συκάμινα, καὶ in due cesti, «si legge come si scrive» e «c'è una regola»: **μόρα** nel primo, **συκάμινα, καὶ** nel secondo.

**Produzione** (gradino 2): `costruisci`: «Scrivi *mora* in greco.» **μόρα**.

**Trasformazione** (gradino 2): `vesti`: «λέγεται in lettere italiane:» **léghetai** · légetai con la *g* di gelo · lécetai.

**Osservazione** (non valutata): «Due persone leggono la stessa frase in modo diverso. Possono avere ragione tutte e due?»

**Piccola sfida** (gradino 3, `scala`): metti in ordine: **guardo le lettere → scelgo la regola → leggo → controllo su una parola che conosco**. Poi si applica a διάμορον: **diámoron** · diámoroi · diámopov. *Soluzione*: la ρ è una *r* e la ν una *n*, come nella 1-1.

**Confronto filologico**: con il latino, §14.7.

**Oggetto: lo sciroppo di more di gelso.** Antonio Musa Brasavola, medico ferrarese, nel libro sugli sciroppi del 1540 descrive il *diamoron* e scrive che «apud nos», da noi, i bachi da seta mangiano le foglie del gelso (`fonti/greco/hin-wel-all-00000027-001.txt`). La seta porta alla loggia, dove si vendevano le sete. È una ricetta storica: **il gioco non la presenta come un rimedio**.

**Test, le dieci domande**: 4 lettere e suoni; 2 traslitterazioni; 2 sulla regola scelta; 1 su μόρα; 1 su διάμορον. Tre scritte:

1. «μόρα si legge…» **móra** · mópa · nóra.
2. «La γ davanti a *e* è…» **dura** · dolce · muta.
3. «Come leggevano gli antichi? Noi…» **scegliamo un modello** · abbiamo le registrazioni · non leggiamo.

### 14.7 Il confronto fra latino e greco: una lettera o due

| | Latino | Greco |
|---|---|---|
| *e* breve e lunga | una lettera sola: *venit* può essere *viene* o *venne* | due lettere: ε breve, η lunga |
| *o* breve e lunga | una lettera sola | due lettere: ο breve, ω lunga |
| *a* breve e lunga | una lettera sola; a volte l'apice | una lettera sola, α |

*Che cosa fa il giocatore*: riceve cinque suoni e li scrive nei due alfabeti. Poi risponde: «Quale scrittura perde meno informazioni sulla durata?» **quella greca, ma solo per *e* e *o***. È la lezione dell'informatica: una scrittura quantizza la voce, cioè la riduce a pochi segni, e ogni scrittura decide che cosa tenere e che cosa lasciar cadere. Sono nozioni di grammatica corrente: vanno riscontrate su un manuale **[da fare]**.

---

## 15. Registrazione, misure contro la copia, report

Come nella 1-1 (§15). In più, per questa tappa:

- il passo usato e l'errore commesso negli esercizi `bilancia`, `tacca` ed `errore`, per vedere se lo sbaglio è di conto o di idea;
- l'esito del ripasso, o la nota «nessuna carta in scadenza»;
- le risposte libere: la frase con *che, chi, ciò* (`IT`), la parola del posto (`FE`), il verso per la lettera L (`EN`), la pagina del quaderno (`LIS`).

La parola che lo studente scrive in `FE` può dire da dove viene: resta nel suo file di consegna e non va da nessun'altra parte.

---

## 16. Lista di controllo

| # | Punto del modello | Stato | Che cosa manca |
|---|---|---|---|
| 1 | Scheda completa e coerente | da fare | `nota_didattica` vuota nel file; processi e modalità non hanno ancora un campo |
| 2 | Luogo, personaggio, aggancio come nella tabella | da approvare | combaciano; il pin va spostato e l'aggancio va precisato (§3) |
| 3 | Fatti verificati, dubbi scritti | da approvare | fonti nel §18; i «da verificare» sono segnati uno per uno |
| 4 | Dialogo nei limiti e solo di sé | da approvare | contato; fanno eccezione il rimando e due battute di Adelardi |
| 5 | Obiettivi, al massimo tre | fatto | uno per gradino |
| 6 | Specifica con le sezioni della 1-1 | fatto | questo documento |
| 7 | Premio, quattro prove, tre righe | da approvare | sette proposte; le pagine dei file non sono state aperte |
| 8 | Generatori, pool di 20 | solo informatica, su carta | il codice va riscritto in JavaScript; sei pool linguistiche da scrivere |
| 9 | Meccanismi vari, almeno uno nuovo | fatto su carta | `bilancia`, `tacca`, `campiona`, e `copia` nella visione A1 |
| 10 | Due visioni come gli approfondimenti | da approvare | Adelardi e Crespino |
| 11 | Immagini con licenza | da fare | nessuna immagine scelta per le voci; sprite da disegnare |
| 12 | Prototipo e test automatico | da fare | niente è costruito |
| 13 | Verificatori verdi | fatto per quelli che guardano i documenti | gli altri non sono toccati da questa bozza |

---

## 17. Da approvare da Pietro

### 17.1 I sette premi

**La prova 1 (il file esiste e la licenza è libera) è aperta per tutti tranne `LIS`**: Wikimedia Commons non si è potuto aprire in questa sessione. I dati sulle opere che non vengono da una fonte letta sono segnati «da verificare». Le prove 2 (parla del livello), 3 (non è già nella storia della tappa) e 4 (non è un doppione: in `dati/premi.json` non c'è ancora nessun premio deciso) sono riuscite, salvo dove è scritto altro.

| Ambito | Proposta | `chi` | `cosa` | `riflessione` | Resta aperto |
|---|---|---|---|---|---|
| Informatica (D) | La meridiana di Cassini, San Petronio, Bologna | «Gian Domenico Cassini, astronomo: una linea lunga sul pavimento di una chiesa.» | «Il sole entra da un foro e scivola piano; sulla linea ci sono le tacche.» | «Il sole scorre, le tacche contano: qui l'analogico e il digitale si toccano.» | data e misure da verificare; prova 3 da ripensare se la meridiana entra anche nella visione A2 |
| `IT` (E) | Gian Giorgio Trissino, lettera sulle lettere nuove, 1524 | «Gian Giorgio Trissino, letterato: propose lettere nuove per l'italiano.» | «Aggiunse segni greci per distinguere le *e* e le *o* aperte e chiuse.» | «Due suoni, una lettera sola: Trissino voleva che la scrittura perdesse meno.» | tutto da verificare sull'edizione |
| `FE` (D) | I Trepponti di Comacchio | «Un ponte solo per più canali, a Comacchio, nel territorio ferrarese.» | «Cinque scale che si incontrano in alto: ognuna viene da una parte diversa.» | «Più strade, un solo ponte: così un dialetto unisce paesi che parlano diverso.» | numero delle scale, autore e data da verificare. Candidato: `File:I Trepponti di Comacchio.jpg`, Federico Palestrina, CC BY-SA 4.0 (licenza letta in `dati/lingue/immagini_2.json`) |
| `LA` (F) | Un'iscrizione romana con gli apici | «Uno scalpellino romano: incise anche il segno delle vocali lunghe.» | «Sopra alcune lettere c'è un piccolo tratto: è l'apice.» | «Quintiliano diceva: solo dove serve. Questa pietra ti fa vedere dove.» | scegliere quale; la voce *Apex* di Wikipedia, aperta, ne mostra quattro. Serve la trascrizione da un'edizione |
| `EN` (E) | Un *hornbook* | «Un maestro inglese di qualche secolo fa: una tavoletta con il manico.» | «Un foglio con l'alfabeto, protetto da una lamina trasparente.» | «Un libro di una pagina sola: ventisei segni bastano per scrivere tutto.» | esemplare, data e materiale da verificare |
| `LIS` (K) | La seconda pagina del quaderno dei segni | «Tu, il giorno in cui hai incontrato la cultura sorda.» | «Un segno che hai visto nel video, descritto con parole tue.» | «Una lingua si impara dalle persone: da chi impareresti questo segno?» | niente: è la pagina dello studente |
| `EL` (B) | Il vaso detto «della rondine» | «Un pittore di vasi greco, circa 2500 anni fa.» | «Tre persone vedono una rondine; le parole escono dalle loro bocche.» | «Una voce disegnata: qualcuno ha provato a fermare un suono che scorre.» | museo, data e testo delle parole da verificare |

**Raccomandazione**: approvare i soggetti, e scegliere i file solo dopo averne aperto le pagine.

### 17.2 Le altre decisioni

| # | Che cosa decidere | Raccomandazione |
|---|---|---|
| 1 | Un «noi» come personaggio, con l'emblema (§1, §5) | sì, e la stessa regola per tutti i collettivi |
| 2 | L'epoca dei merciai: 1473 | sì: è la data meglio documentata |
| 3 | Lo staio di marmo accanto alla bilancia (§3.3) | sì: è un oggetto ferrarese, documentato, e mostra bene l'idea |
| 4 | «C'è» o «c'era» uno staio, nella battuta 3 (§5) | «c'era», finché non si trova una fonte del 1473 |
| 5 | Pin, scala, orientamento (§3.1) | pin 15 m verso la piazza, 1,25 m per tessera, loggia in alto |
| 6 | I tre meccanismi nuovi (§7.2) | sì; `bilancia` per primo |
| 7 | La soglia: tutti i passaggi giusti, salvo la domanda sul processo (§8) | sì, dopo averlo scritto nel modello per tutte le tappe |
| 8 | Il ripasso quando nessuna carta è in scadenza (§6) | si salta, e il gioco lo dice |
| 9 | Il rimando con il tempo corretto (§11) | la versione alternativa |
| 10 | Adelardi che racconta la sua lapide (§12) | far dire le battute 2 e 3 alla riga di sistema |
| 11 | Crespino, personaggio nuovo (§12) | sì, solo con quello che dicono i conti del 1554 |
| 12 | La cultura sorda scritta da chi non è sordo (§14.5) | la struttura sì; il testo aspetta la rilettura di persone sorde |
| 13 | La 1-2 a coppie per l'informatica (§2.3) | deciderlo insieme agli altri quattro livelli |

### 17.3 Errori trovati nei dati, non corretti

- `dati/lingue/bozze_150/LA.json`, voce della 1-2: per la loggia scrive «Frizzi IV (1506…)». In Frizzi la loggia è del marzo **1473**, e Cittadella lo conferma.
- `dati/lingue/bozze_150/FE.json`, stessa voce: il significato del detto comincia «Chi ha una camicia»; in Ferri manca una parola per un guasto della scansione, e la seconda metà («chi non fila») dice che è *fila*.
- `dati/premi.json`: gli oggetti della 1-2 sono quelli di prima dello spostamento delle voci.
- `dati/incontri_livelli.json`: gli Adelardi hanno un codice nuovo, ma nel catalogo sono già P05.
- Schede P90 e P05: il campo del livello dice 1-4 e 1-3; la tabella delle tappe li mette tutti e due nella 1-2.
- `sorgenti/lingue/titoli_livelli.txt`: «territorio linguistica», da correggere in «linguistico» se Pietro conferma.

---

## 18. Fonti usate in questo documento

**Fonti locali** (riaperte per questa bozza):

| Opera | File | Per che cosa |
|---|---|---|
| Antonio Frizzi, *Memorie per la storia di Ferrara*, vol. II | `fonti/inglese/bub_gb_6IoKAAAAIAAJ.txt` | Porta dei Mesi, staio, passo, atto del 1412; lapide di Adelardi |
| lo stesso, vol. III | `fonti/inglese/bub_gb_mTIIuxgOJ4EC.txt` | l'orologio del 1362 |
| lo stesso, vol. IV | `fonti/inglese/bub_gb_SQ2_UNEH_DcC.txt` | la loggia, 1468 e 1473 |
| Luigi Napoleone Cittadella, *Notizie… relative a Ferrara* | `fonti/inglese/notizieamminist00cittgoog.txt` | loggia, terrazza, visita del 1574; statuto degli speziali; orologi e Crespino; il funambolo del 1502 |
| Pellegrino Artusi, *La scienza in cucina* | `fonti/italiano/artusi_la_scienza_in_cucina_etc.txt` | ricetta n. 640 |
| Cristoforo da Messisbugo, *Banchetti*, 1549 | `fonti/italiano/bub_gb_9yA8AAAAcAAJ.txt` | le grafie di *zucche* |
| Francesco Nannini, *Vocabolario portatile*, 1805 | `fonti/dialetto/vocabolarioporta00nannuoft.txt` | la prefazione |
| Carlo Azzi, *Vocabolario domestico*, 1857 | `fonti/dialetto/vocabolariodome00azzigoog.txt` | *marzàr*, *marzarié* |
| Luigi Ferri, *Vocabolario ferrarese-italiano*, 1889 | `fonti/dialetto/vocabolarioferr00ferrgoog.txt` | il detto della camicia |
| Quintiliano, *Institutio oratoria*, 1 | `fonti/latino/quintiliano-institutio-oratoria-1.txt` | 1.7.2-3 |
| Ovidio, *Fasti*, 5 | `fonti/latino/ovidio-fasti.txt` | 5.645, 5.673-692 |
| Ateneo, *Deipnosofisti*, ed. Meineke 1858 | `fonti/greco/ateneo-deipnosophistae-meineke-1858.txt` | II 51b |
| Antonio Musa Brasavola, sugli sciroppi, 1540 | `fonti/greco/hin-wel-all-00000027-001.txt` | il *diamoron*, il gelso |

**Dati del progetto**: i file dei livelli, dei personaggi, dei premi, delle voci e dei cibi già nominati nel testo; del traduttore: `varieta.json`, `glossario.jsonl`, `proverbi.jsonl`.

**Pagine web aperte**: Project Gutenberg n. 15809 (*A Apple Pie*); Wikipedia, voce *Apex (diacritic)*; justement.ch, Convenzione ONU, articolo 30 (https://justement.ch/it/doc/act/ch/0_109/art_30). **Non aperte**: Wikimedia Commons, le pagine di oggi sulla loggia, la storia della comunità sorda, la storia di *A Apple Pie*.

---

## 19. Registro modifiche

- **v0.1 (24/12/2026)**: Prima bozza della tappa 1-2, scritta con la struttura della 1-1 per provare il modello di livello su una seconda tappa. Copre i sette livelli. In testa ci sono lo stato, che cosa approva Pietro e che cosa si è imparato sul modello. Gli esercizi di informatica hanno un generatore eseguito e ricontrollato da un secondo programma. Niente è costruito; il modello, la 1-1 e il prototipo non cambiano.
