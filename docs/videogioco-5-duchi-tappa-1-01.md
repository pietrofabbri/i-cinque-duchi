---
titolo: 'Videogioco "I cinque duchi" — Tappa 1-1 (San Maurelio: il Po, Voghenza, la Cattedrale): specifica completa dei sette livelli con il modello di livello'
tipo: normativo
versione: 1.0
data: 2026-12-17
autore: Pietro Fabbri (con Claude)
implementazione: prototipo/index.html (sorgenti esercizi1.js, zona1.js, zona1_dati.js, incorporati dallo script build_mappa_html.py); costruito solo il livello di informatica, i sei livelli linguistici sono specificati qui e non ancora costruiti
documenti collegati: videogioco-5-duchi-modello-di-livello.md, videogioco-5-duchi-lingue.md, videogioco-5-duchi-premi.md, videogioco-5-duchi-gioco.md, videogioco-5-duchi-pedagogia.md, videogioco-5-duchi-quadro-trasversale.md, videogioco-5-duchi-anno1-mappa.md, videogioco-5-duchi-anno1-ferrara.md, videogioco-5-duchi-ritratti.md, videogioco-5-duchi-ripassi.md, videogioco-5-duchi-esercizi.md, videogioco-5-duchi-meccaniche.md, videogioco-5-duchi-motore-e-grafica.md, videogioco-5-duchi-inventario.md
---

# Tappa 1-1 — San Maurelio: il Po, Voghenza, la Cattedrale

## 0. Come si legge questo documento

**Che cos'è.** È la specifica completa della tappa 1-1, scritta con il modello di livello (`modello-di-livello.md`, v0.6). È la **prima tappa riscritta** con quel modello e fa da esempio per le altre 149: chi scrive la tappa 1-2 copia questa struttura, sezione per sezione, e sostituisce i contenuti.

**Che cosa copre.** Tutta la tappa: i **sette livelli** (informatica, italiano `IT`, ferrarese `FE`, latino `LA`, inglese `EN`, lingua dei segni italiana `SI`/`LIS`, greco `EL`). Il livello di informatica porta il personaggio, l'incontro, la bottega e la soglia che apre la tappa 1-2; i sei livelli linguistici sono sparsi nell'ambiente, ciascuno con la sua soglia e la sua freccia (decisioni di Pietro del 07/10/2026, `lingue.md` Q1, Q10, Q11).

**Quattro stati, scritti accanto a ogni cosa.** Ogni elemento porta uno di questi segni, e il §16 li riassume:

| Segno | Che cosa vuol dire |
|---|---|
| **[costruito]** | esiste nel prototipo (`prototipo/index.html`) e questo documento lo descrive com'è |
| **[proposta]** | scritto qui per la prima volta; si costruisce così se Pietro non dice altro |
| **[da approvare]** | è una scelta che spetta a Pietro: è nel §17 con una raccomandazione |
| **[da fare]** | manca, e il documento dice che cosa manca |

**Le sezioni e le parti del modello.** Il modello ha quindici parti (`modello-di-livello.md` §1). Le sezioni seguono il flusso della tappa (`modello-di-livello.md` §2); il numero della sezione non è il numero della parte, e la tabella dà la corrispondenza. Il §3 resta la sezione della zona percorribile perché due controlli la rileggono per numero (§3, nota finale).

| Sezione | Parte del modello |
|---|---|
| §1 Scheda | 1 · Scheda del livello |
| §2 Obiettivi, processi, modalità, «perché lo fai» | 1 · Scheda del livello (campi nuovi, decisione del 07/10/2026, `modello-di-livello.md` §9 Q6) |
| §3 La tappa: luogo, racconto, zona | 2 · Tappa |
| §4 Scheda di contesto | 3 · Scheda di contesto |
| §5 Incontro | 4 · Incontro |
| §6 Ripasso a distanza | 5 · Ripasso a distanza |
| §7 Bottega | 6 · Bottega |
| §8 Soglia e pausa | 7 · Soglia; 8 · Pausa di autoregolazione |
| §9 Carta | 9 · Carta del personaggio |
| §10 Premio di informatica | 10 · Premio |
| §11 Rimando e uscita | 11 · Rimando |
| §12 Visioni e slot facoltativi | 12 · Visioni |
| §13 Chicche | 13 · Chicche |
| §14 I sei livelli linguistici | 14 · Livelli linguistici, oggetto di interazione e test di ingresso |
| §15 Registrazione, misure contro la copia, report | 15 · Registrazione |
| §16 Lista di controllo | `modello-di-livello.md` §7 |
| §17 Da approvare da Pietro | — |
| §18 Fonti usate | — |

**Regole che valgono in tutto il documento.**

- **Limiti di testo dell'anno 1** (`modello-di-livello.md` §5): battute di al massimo 18 parole, al massimo 4 per scena, consegne di al massimo 10 parole. Le righe «perché lo fai» stanno nello stesso limite delle battute. Tutte le battute e le consegne di questo documento sono state contate.
- **I personaggi parlano solo di sé e della loro epoca**, mai di Borso.
- **Ogni fatto storico ha la sua fonte**, ed è una fonte letta: le fonti locali sono in `fonti/` e si citano con autore, anno e voce o capitolo, perché l'OCR non ha numeri di pagina affidabili (`fonti/inglese/README.md`, «Come si cita»). Quello che non si è potuto riscontrare è scritto come **dubbio**, con la parola «da riscontrare».
- **Un testo autentico esiste fuori dal gioco, con la sua fonte**, e si usa con un'azione (`lingue.md` Q3).
- **Il prototipo non è cambiato** con questa versione: dove la specifica cambia qualcosa di costruito, lo dice e la modifica è **[da approvare]**.

---

## 1. Scheda

### 1.1 Il livello di informatica

| Voce | Valore |
|---|---|
| Livello | **1-1 · Informazione, dato, messaggio** (`dati/videogioco-5-duchi-livelli.json`, tipo `normale`) |
| Nodo della mappa dell'informatica (nucleo) | `B1.1` Dato, informazione, conoscenza: differenze |
| Ripresa, prerequisiti integrati, prerequisiti di altre discipline | nessuno: è il primo livello (i campi sono vuoti nel file dei livelli) |
| Nota didattica | vuota nel file (`nota_didattica: null`) **[da fare]**: proposta nel §2 |
| Approfondimenti (visioni) | A1 `B11.6` Metadati · A2 `L1.5` Piramide DIKW |
| Luogo (pin) | Cattedrale di San Giorgio, piazza della Cattedrale: punto della tappa 10 m davanti al portale (44,835832 N, 11,61958 E). Fino alla v0.2 era il civico 9, che sta davanti all'Arcivescovado |
| Racconto della tappa | **il Po, Voghenza, la Cattedrale**: l'origine di Ferrara (§3.2). Il pin resta uno solo, la Cattedrale; il Po e Voghenza entrano nel racconto e nella scheda di contesto, non come pin (`luoghi.md`, «un solo pin per tappa») |
| Personaggio obbligatorio (la voce) | San Maurelio (P01), VII secolo secondo la tradizione; attendibilità **D + M** (§4) |
| Chi gioca | **Borso**, che si muove nella zona e parla con i personaggi |
| Aggancio | Una traccia (un'iscrizione, una reliquia, una leggenda) è un dato; diventa informazione solo quando qualcuno la interpreta (`anno1-mappa.md` §2, forza «forte») |
| Aggancio trasversale (chicca, non valutata) | Costituzione, art. 9 (`quadro-trasversale.md` §2.3) **[costruito]** |
| Processi di pensiero | *astrarre* · *distinguere un fatto da una fonte* (§2.2) **[proposta]** |
| Modalità | individuale (§2.3) **[proposta]** |
| Motto (carta) | «Il numero da solo tace; con un contesto parla; collegato ad altro, ragiona.» **[costruito]** |
| Figura (carta e dialoghi) | figura di Maurelio disegnata a mano (`ritratto_maurelio.png`): è l'eccezione dichiarata in `ritratti.md` §0, perché Maurelio è una figura della tradizione e non ha un volto. Per la collezione esiste anche `emblema_P01.png` (mitra stilizzata) |
| Rimando | «Le tracce passano di mano in mano. Lungo il fianco della chiesa si commercia da secoli. Vai a destra, verso la Loggia.» → tappa 1-2, Loggia dei Merciai (`anno1-mappa.md` §2) **[costruito]** |
| Premio | proposta nel §10 e nel §17.1 **[da approvare]** |
| Freccia | colore da scegliere (§3.3) **[da fare]** |

### 1.2 I sette livelli della tappa in una tabella

I titoli dei sei livelli linguistici sono tutti di Pietro (`sorgenti/lingue/titoli_livelli.txt`, fonte `titolo`). Le voci sono quelle delle bozze del 10/10/2026 e dei cibi per tappa, legate al luogo.

| Ambito | Titolo del livello | Voce (oggetto di interazione, facoltativo) | Testo autentico | Processo | Premio proposto (categoria) |
|---|---|---|---|---|---|
| Informatica | Informazione, dato, messaggio | — (l'informatica non ha oggetto: AGENTS.md, decisione del 09/12/2026) | le tracce di Maurelio (§5, §7) | astrarre; distinguere un fatto da una fonte | Holbein, *Gli ambasciatori* (B) |
| `IT` | 1. La parola e il significato | l'aglio di Voghiera | Artusi 1891, ricetta n. 104 | astrarre | un erbario a stampa del Cinquecento, la tavola dell'aglio (E) |
| `FE` | 1. Cos'è una varietà linguistica | i detti sull'acqua | due detti da Ferri 1889 | riconoscere un pregiudizio | un mulino natante del Po (D) |
| `LA` | 1. Alfabeto e pronuncia | l'ambra contro il male di gola | Plinio, *Naturalis historia* 37.44 | distinguere un fatto da una fonte | l'iscrizione di Duenos (F) |
| `EN` | 1. Suoni dell'inglese | la musica estiva di Belriguardo | *Sumer is icumen in* (British Library, Harley MS 978) | scomporre | Bell, *Visible Speech* (E) |
| `SI` (LIS) | 1. Cos'è una lingua visivo-gestuale | le fornaci romane di Voghenza | video della Convenzione ONU, articolo 2, in LIS | riconoscere un pregiudizio | la pagina del quaderno dei segni (K) |
| `EL` | 1. Alfabeto | l'acqua del Po | Strabone, *Geografia* V 1, 5 | scomporre | la coppa della scuola di Duride (B) |

---

## 2. Obiettivi, processi di pensiero, modalità, «perché lo fai»

### 2.1 Obiettivi di apprendimento del livello di informatica **[costruito]**

Alla fine lo studente sa:

1. riconoscere se una traccia è un **dato**, un'**informazione** o una **conoscenza** (gradino 1);
2. dare a un dato il contesto giusto, e scartare quelli falsi o inutili (gradino 2);
3. spiegare perché due informazioni collegate producono una conoscenza (gradino 3).

Gli obiettivi dei sei livelli linguistici sono nel §14, uno per livello, e ciascuno è verificato dalla piccola sfida.

**Nota didattica proposta** (per il campo vuoto `nota_didattica`) **[proposta]**: «Primo livello: nessun prerequisito. La parola *dato* si costruisce con un numero vero della città (1135) prima di nominarla; il nome arriva al gradino 0.»

### 2.2 Processi di pensiero (catalogo chiuso di `pedagogia.md` §2) **[proposta]**

Ogni livello ne dichiara uno o due, li nomina al giocatore prima della bottega e li verifica al gradino 3 con una domanda «come ci sei arrivato?» a scelta, che entra nella coerenza dei passaggi (`modello-di-livello.md` §9 Q6). Ogni processo compare in almeno due domini della tappa, e il passaggio è detto esplicitamente:

| Processo | Dove nella tappa | Il passaggio detto al giocatore (≤ 18 parole) |
|---|---|---|
| astrarre | informatica, `IT` | in `IT`: «Con Maurelio hai astratto: un numero diventava un dato. Ora una parola diventa un significato.» |
| distinguere un fatto da una fonte | informatica, `LA` | in `LA`: «Con Maurelio hai distinto un fatto da una fonte. Ora lo fai con i suoni del latino.» |
| riconoscere un pregiudizio | `FE`, `LIS` | nel secondo dei due che il giocatore apre: «Hai già visto un pregiudizio su una lingua. Eccone un altro.» |
| scomporre | `EN`, `EL` | nel secondo dei due che il giocatore apre: «Hai già scomposto una parola in suoni. Ora la scomponi in lettere.» |

**La domanda del gradino 3** per l'informatica (da aggiungere alla pool) **[da fare]**: dopo un esercizio `conclusione`, «Come ci sei arrivato?» con tre risposte: *«ho messo insieme due informazioni»* (giusta), *«ho ricordato la data»*, *«ho tirato a indovinare»*. Per *distinguere un fatto da una fonte*: «Chi dice che Maurelio fu vescovo?» — *una tradizione antica* (giusta) · *un documento del suo tempo* · *nessuno*.

### 2.3 Modalità **[proposta]**

**Tutti e sette i livelli della 1-1 sono individuali.** Le ragioni: è il primo contatto con i comandi e con la bottega, e un compagno a distanza aggiungerebbe un passaggio (lo scambio del codice) prima che il giocatore sappia che cosa sia una soglia. La regola dei **5 livelli su 30 a coppie o in piccolo gruppo per ciascun ambito** (`modello-di-livello.md` §9 Q6) si applica scegliendo quali, in fase 4: per l'anno 1 la 1-1 non è fra le candidate.

### 2.4 «Perché lo fai» **[proposta]**

Una riga per livello, prima della bottega o della prima consegna, accanto al processo (`modello-di-livello.md` §3, `pedagogia.md` §1.1):

| Ambito | La riga |
|---|---|
| Informatica | «Alleni ad astrarre e a distinguere un fatto da una fonte: serve a leggere ogni notizia.» |
| `IT` | «Alleni ad astrarre: dalla parola al significato. Serve a capire parole che non conosci.» |
| `FE` | «Alleni a riconoscere un pregiudizio: un dialetto non è italiano sbagliato. Serve ad ascoltare chiunque.» |
| `LA` | «Alleni a distinguere un fatto da una fonte: come sappiamo che suono aveva il latino?» |
| `EN` | «Alleni a scomporre: una parola in suoni. Serve a pronunciare parole mai sentite.» |
| `LIS` | «Alleni a riconoscere un pregiudizio: una lingua può non avere voce. Serve a incontrare chi segna.» |
| `EL` | «Alleni a scomporre: una parola greca in lettere. Serve a riconoscerla dentro l'italiano.» |

---

## 3. La tappa: luogo, racconto, zona percorribile

Borso entra nella piazza con il pulsante «Entra nella piazza». La piazza è **quella vera**: sagome e altezze degli edifici vengono dagli open data del Comune di Ferrara. Il sistema è orientato in modo che la facciata della Cattedrale guardi verso chi gioca: in alto c'è la Cattedrale, a destra la Loggia dei Merciai, in basso il Palazzo Municipale. Come è costruita: `videogioco-5-duchi-motore-e-grafica.md`.

Le coordinate sono `(u, v)`, in metri dal centro della facciata: `u` verso destra, `v` verso il basso.

| Voce | Valore |
|---|---|
| Zona | Cella di Voronoi del punto della tappa, entro 150 m: la piazza davanti alla facciata (circa 40 × 33 m percorribili) e il tratto verso corso Martiri della Libertà. Non si sovrappone alle zone 2, 3 e 7 |
| Scala | 1 tessera = 1,25 m = 16 px; facciata larga 39,8 m (509 px) |
| Comandi | Computer: frecce o WASD, Maiusc per correre, spazio, Invio o E per parlare. Telefono: levetta e pulsante A |
| Partenza | (4, 15), al centro della piazza, rivolto verso la Cattedrale |
| Maurelio | (−3,4; 2,4), a sinistra del protiro |
| San Giorgio (visione A1) | (3,6; 2,6), a destra del protiro. Compare solo dopo la soglia, trasparente e color pietra |
| Lapide (visione A2) | (−13; 1,6), ai piedi della facciata, vicino alla porta sinistra. Si attiva solo dopo la A1 |
| Cartello dell'art. 9 | (−12,5; 17) |
| Arredo | 10 biciclette, 4 lampioni, 7 piccioni che volano via quando Borso si avvicina |
| Indicatori | Riquadro giallo sopra il personaggio da cercare; «A» sopra ciò con cui si può parlare (entro 2,3 m) |
| Confine | Tratteggio dorato. Oltre c'è la nebbia con i nomi delle tappe vicine (🔒) |
| Uscita | Dopo la soglia, freccia rossa sul confine destro, verso la Loggia dei Merciai (tappa 2). Attraversandola si torna alla mappa della città |
| Ingressi dei sei livelli linguistici | sei elementi interattivi con la freccia del loro colore, posizione da scegliere nella piazza (§3.3) **[da fare]** |

Tutte le righe della tabella, tranne l'ultima, sono **[costruito]**.

### 3.1 Gli sprite: i file che questa piazza aveva già **[costruito]**

La tabella qui sopra descrive **le cose**: Maurelio, San Giorgio, la lapide, il cartello, la facciata. Non dice **quali file** le disegnano. I disegni sono in `sorgenti/art/out/` dal primo commit — la facciata (509 × 312 px), il cartello dell'art. 9, la lapide, due statue, il protagonista in quattro fotogrammi e i tre ritratti disegnati a mano — e sono dichiarati dove il motore li cerca, la tabella `SPRITE` di `sorgenti/ambienti_livelli.py`:

| Sprite | Che cos'è | Posto | Misura |
|---|---|---|---|
| `borso.png` | il protagonista, quattro fotogrammi di camminata | Partenza (4, 15) | 48 × 96 |
| `maurelio.png` | il vescovo che apre la bottega | (−3,4; 2,4) | 32 × 24 |
| `giorgio.png` | la statua, trasparente e color pietra dopo la soglia | (3,6; 2,6) | 32 × 32 |
| `lapide.png` | la lapide che si attiva dopo la A1 | (−13; 1,6) | 16 × 16 |
| `cartello.png` | il cartello con il testo dell'articolo 9 | (−12,5; 17) | 16 × 16 |
| `facciata.png` | la facciata della Cattedrale, fondo della piazza | dietro tutta la zona | 509 × 312 |
| `statua_borso.png`, `statua_niccolo.png` | due figure su piedistallo: **il nome dice il posto e il disegno non lo conferma** | i leoni del protiro, da mettere | 16 × 42, 32 × 38 |
| `ritratto_borso.png`, `ritratto_giorgio.png`, `ritratto_maurelio.png` | i tre ritratti disegnati a mano | dialoghi e bottega | 48 × 54 |

I **posti** sono letti dalla tabella del §3 e il controllo **B9** di `sorgenti/verifica_ambienti.py` li riapre e li confronta a ogni verifica; le **misure** sono misurate sull'intestazione dei PNG; il vuoto `sprite_nessun_codice_li_produce` dice che **nessun codice produce questi file**. I **12,8 px per metro** della riga «Scala» danno 509 px per una facciata di 39,8 m, e il controllo 10 di `sorgenti/art/verifica_immagini.py` lo pretende.

**Nota per chi modifica questo documento.** `sorgenti/ambienti_livelli.py` cerca la sezione che comincia con «## 3.» e ne legge le righe di tabella che hanno coordinate nella forma «(u; v)» e la riga che comincia con «| Scala |». Il §3 deve restare la sezione della zona, le righe «Maurelio», «San Giorgio (visione A1)», «Lapide (visione A2)», «Cartello dell'art. 9» devono conservare nome e coordinate, e un oggetto senza coordinate decise non va scritto nella forma «(u; v)».

### 3.2 Il racconto: il Po, Voghenza, la Cattedrale **[proposta]**

Il luogo della tappa nelle bozze delle voci è «Po, Voghenza, Cattedrale» (`dati/lingue/bozze_150/tappe.json`), ripreso dalla tabella dei livelli di `anno1-ferrara.md` §6.2 (epoca E1, personaggi «Territorio del Po, Maurelio», domanda critica «Il passato ci arriva direttamente?»). La tabella delle tappe che vale per il percorso, `anno1-mappa.md` §2, dice «Cattedrale di San Giorgio (Piazza della Cattedrale)». **Le due cose stanno insieme così:** la Cattedrale è il **pin** e la zona percorribile; il Po e Voghenza sono il **racconto** dell'origine, che la tappa porta nella scheda di contesto (§4), nell'incontro (§5), in due chicche (§13) e nelle voci di quattro lingue (§14). Nessuno dei due diventa un punto sulla mappa.

Il racconto ha quattro momenti. Ognuno porta la sua fonte e il suo grado di certezza.

| # | Momento | Che cosa dicono le fonti | Grado |
|---|---|---|---|
| 1 | **Il Po** | La pianura padana orientale è modellata dall'acqua e dai mutamenti dei corsi del Po; il tema dell'epoca è il confine, fra mondo bizantino e longobardo, fra acqua e terra (`anno1-ferrara.md` §2, E1; il territorio è il personaggio collettivo P92). Guarini (1621) colloca la Ferrara più antica «nell'angolo dove il Pò in due rami si soleva dividere» (Guarini, *Compendio historico*, 1621, libro VI, «S. Giorgio traspadano») | sintesi di Pietro (E1); Guarini è tradizione erudita |
| 2 | **Voghenza** | Una cronaca dell'inizio del Trecento, la *Chronica parva Ferrariensis*, scrive che la sede del vescovo fu prima «in Vico Aventino qui nunc dicitur Vicoventia» (Voghenza) e poi «apud Ecclesiam s. Georgii» (Frizzi, *Memorie per la storia di Ferrara*, ed. 1847, I, dissertazione su san Maurelio). Guarini attribuisce a Voghenza una serie di vescovi, fra cui «San Maurelio martire il cui corpo in San Giorgio Traspadana giace», e scrive che la città fu distrutta dal re longobardo Rotari, «come riferisce Paolo Diacono», o dall'arcivescovo Mauro di Ravenna (Guarini 1621, libro VI, la voce di Voghenza, il cui titolo nell'OCR è illeggibile). Scalabrini (1773) riferisce di una tabella con il nome di «Vittore Vescovo di Voghenza» e di due marmi dell'ambone «della Cattedral di Voghenza», del tempo del vescovo «Giorgio Vicobentino» (Scalabrini, *Memorie istoriche delle chiese di Ferrara*, 1773, chiesa di Santa Maria di Bocche e «Aggiunte, alla pag. 6»). Guarini registra a Voghenza un'iscrizione romana di Lucio Cassio Celere e Cassia Grata (libro VI, la voce di Voghenza, il cui titolo nell'OCR è illeggibile) | **dubbio dichiarato**: Frizzi giudica la sede vescovile «distinta e particolare di Voghenza» un «punto veramente difficile a rischiararsi», senza negarla (Frizzi, I); l'editore del 1847 riferisce in nota la tesi contraria di Manini, con un vescovo «Vicohabentinae» fra i firmatari di una lettera di papa Agatone al VI concilio di Costantinopoli (l'OCR legge l'anno «OSO»: **da riscontrare** sulla scansione) |
| 3 | **San Giorgio, oltre il Po** | La chiesa di San Giorgio «fuori della città» era stata «l'antica cattedrale»; lì il popolo sapeva sepolti «i corpi di s. Maurilio Vesc. di Ferrara» e del beato Alberto Pandoni; il 25 aprile 1419 il vescovo Boiardi, presente Niccolò III, li trasferì sotto gli altari delle cappelle laterali (Frizzi, I). Guarini dà la stessa traslazione e la festa del 7 maggio, «festività di San Maurelio Martire già Vescovo di Voghenza» (Guarini 1621, chiesa di San Giorgio) | documentato il culto e la traslazione; la vita resta tradizione |
| 4 | **La Cattedrale** | Le case sulla sinistra del «Po antico» crescono dal X secolo; «vennero i Ferraresi ad innalzare l'A. 1135 alla sinistra del Po la cattedrale presente» (Frizzi, II, «Edificazione della nuova chiesa cattedrale») | documentato |

**Che cosa si sa di Maurelio, e come lo si sa** (è il contenuto storico dell'incontro e della scheda di contesto):

- **La vita è leggenda.** Le vite a stampa (1489, 1544, 1570; il dialogo di Michelangelo Bonaveri del 1635; Fanzi 1667) lo fanno principe di Edessa in Mesopotamia, eletto vescovo di Ferrara e martirizzato in patria; Frizzi le giudica scritte «al solo fine di eccitar divozione», ricorda che i Bollandisti le dissero «enormibus implicata figmentis» e che Marco Savonarola, cappellano di Alfonso II, non trovò «mai di S. Maurelio scrittura autentica del suo tempo» (Frizzi, I). Gli anni della leggenda nell'OCR sono illeggibili in un punto («6S9») e non si usano.
- **Il culto è documentato.** La memoria più antica che Frizzi accetta «senza dubbiezza» sono le Costituzioni dell'Arciconfraternita della Morte del **1366**, che nominano «miss. san Giorgio miss. san Morelio» come avvocati della città; seguono le monete con «S. MAVRELIVS» (Trecento o primo Quattrocento), il grossello di Leonello con «S. M. E. FERR.», il quattrino di Alfonso I con «S. MAVRELIVS PROTECT.», e una legge del **13 gennaio 1463** che mette fra i giorni festivi quelli «de' SS. Giorgio e Maurilio Protettori» (Frizzi, I). Una campana del 1137 con il nome «Maurelia», nota solo da una memoria del 1518, è per Frizzi un indizio incerto (Frizzi, I).
- **Gli Statuti lo nominano patrono.** Gli *Statuta urbis Ferrariae* del 1567 contano fra le feste «festum sanctorum Georgii & Maurelii huius almae civitatis Ferrariae patronorum» (`fonti/latino/statuta-urbis-ferrariae-1567.txt`; l'OCR rende «almae» e «Ferrariae» con «alm?» e «Ferrari?»).
- **Dove fu vescovo non è sicuro.** Guarini (1621) lo dice vescovo di Voghenza; Frizzi osserva che Guarini lo fa «senza pigliarsi la briga di addurne o accennarne la minima prova», e lo tiene per vescovo di Ferrara (Frizzi, I).

Questo è esattamente il nucleo del livello: **il nome, la festa, le monete sono dati; diventano informazione solo quando qualcuno li legge e dice da dove vengono.**

**Il legame fra Maurelio e la Cattedrale** **[da approvare]**. La scheda P01 dichiara il tipo **C**, «luogo della memoria» (`anno1-ferrara.md` §3.1): la frase «Maurelio è legato alla Cattedrale» è vera senza metafore perché vi è venerato come patrono con San Giorgio almeno dal Trecento (Frizzi, I: venerato «nella Chiesa maggiore con S. Giorgio»). **Un dubbio da scrivere**: secondo Frizzi e Guarini le reliquie stanno nella chiesa di San Giorgio fuori le mura, che per il criterio di eliminazione di `luoghi.md` sarebbe un luogo più forte; ma l'anno 1 si svolge dentro le mura (`AGENTS.md` §3.1, anno 1), e la Cattedrale resta la scelta.

**Una divergenza fra due file, trovata scrivendo questa tappa** **[da approvare]**. `dati/lingue/bozze_150/tappe.json` riprende per l'anno 1 i luoghi della tabella di `anno1-ferrara.md` §6.2, che quel documento dichiara superata dalla catena di `anno1-mappa.md` §2. Per la 1-1 i due luoghi sono compatibili (la Cattedrale è in tutti e due); per le altre tappe dell'anno 1, a una lettura affiancata delle due colonne, i luoghi sono diversi (per esempio 1-2: «Pomposa» nelle bozze, «Loggia dei Merciai» nella mappa). Le voci delle cinque lingue e i cibi delle tappe 1-2 – 1-30 sono quindi legati ai luoghi del racconto storico, non ai luoghi della passeggiata. Va deciso quale dei due valga per le voci (§17, punto 9).

### 3.3 I sette ingressi e le frecce **[da fare]**

La tappa è un ambiente con sette ingressi, ciascuno segnato da una **freccia del suo colore** sopra un elemento interattivo; il giocatore li fa nell'ordine che vuole (`modello-di-livello.md` §2).

| Ingresso | Elemento | Freccia | Stato |
|---|---|---|---|
| Informatica | Maurelio, a sinistra del protiro | colore da scegliere | Maurelio **[costruito]**, freccia **[da fare]** |
| `IT` | il riquadro dell'aglio di Voghiera | colore da scegliere | **[da fare]** |
| `FE` | il riquadro del Po di Volano | colore da scegliere | **[da fare]** |
| `LA` | il riquadro dell'ambra | colore da scegliere | **[da fare]** |
| `EN` | il riquadro di Belriguardo | colore da scegliere | **[da fare]** |
| `LIS` | il riquadro delle fornaci di Voghenza | colore da scegliere | **[da fare]** |
| `EL` | il riquadro dell'acqua del Po | colore da scegliere | **[da fare]** |

**I sette colori non sono ancora scelti.** Si prendono dalla tavolozza (`dati/fonti_visive/tavolozza.json`) e devono restare distinguibili anche per chi ha una discromia (controllo A6 di `sorgenti/verifica_tavolozza.py`); la scelta e l'aggiunta alla tavolozza sono un lavoro a parte, che vale per tutte le 150 tappe e non solo per questa. Il riquadro di ogni lingua mostra l'immagine della voce, 96 × 72 px (`lingue-immagini.md`), con l'etichetta della disciplina visibile prima del tocco (`ripassi.md` R7). Le posizioni nella piazza si scelgono quando si costruisce la zona: vanno tenute lontane dal protiro, dove stanno già Maurelio, San Giorgio e i leoni.

---

## 4. Scheda di contesto **[proposta]**

Si apre quando Borso si avvicina a Maurelio, prima delle battute (`gioco.md` §5). Quattro elementi.

**1. Linea del tempo**, dal VII secolo a oggi, con la fascia dell'epoca **E1 — Ferrara delle origini (fino al X secolo)** (`anno1-ferrara.md` §2). Il segno di Maurelio è un tratto sfumato sul VII secolo, non un punto: la data è della tradizione. Sulla stessa linea, in grigio, i quattro momenti del racconto (§3.2): Voghenza (età tardoantica, grado incerto), San Giorgio oltre il Po, il **1366** (prima memoria del culto), il **1135** (la Cattedrale). Le carte già raccolte: nessuna, è la prima.

**2. Tre righe** (ognuna ≤ 18 parole):

| Riga | Testo |
|---|---|
| Dove siamo | «Sul Po, fra Voghenza e San Giorgio, dove nascerà Ferrara: acqua, paludi, terre basse.» |
| Quando | «Il VII secolo, secondo la tradizione. Nessuno scritto di quel tempo nomina Maurelio.» |
| Che cosa succede intorno | «Longobardi da una parte, Ravenna e Bisanzio dall'altra: questa è terra di confine.» |

Fonti: `anno1-ferrara.md` §2 (E1) per il territorio e il confine; Frizzi, I, per l'assenza di scritti del tempo (§3.2).

**3. Chi c'era prima e chi dopo.** Alla prima apertura i due posti sono vuoti, e la scheda lo dice: «Sei all'inizio: le prossime carte verranno qui.» Dopo la visione A1 il posto «prima» si riempie con San Giorgio (P02, tarda antichità, culto).

**4. Etichetta di attendibilità con la sua frase**: **D + M** (scheda P01). La frase: «D + M: il culto è documentato dal Trecento; la vita è memoria e racconto.» **Un chiarimento da scrivere nella scheda** **[da approvare]**: la D di Maurelio vale per il **culto** e per il nome, non per la biografia; `note_verifica` di P01 dice oggi «Grado di documentazione della biografia da precisare con fonti diocesane». Testo proposto per `note_verifica`: «Biografia leggendaria (vite a stampa dal 1489; Bollandisti: "enormibus implicata figmentis"). Culto documentato dal 1366 (Frizzi, I). Vescovo di Voghenza per Guarini 1621, di Ferrara per Frizzi: non decidibile con le fonti lette. Data della festa: 7 maggio (Guarini 1621).»

**Il territorio del Po (P92).** La scheda P92 è segnata `obbligatorio` per il livello 1-1 nel file dei personaggi, ma la catena di `anno1-mappa.md` ha una sola voce per tappa. Proposta **[da approvare]**: P92 entra come **sfondo della scheda di contesto** — una piccola carta del territorio con il Po, Voghenza, San Giorgio e la Cattedrale, senza coordinate precise e con la scritta «schema, non carta» — e non come personaggio che parla. Un territorio che parla in prima persona sarebbe una metafora, e il gioco qui insegna proprio a distinguere.

---

## 5. Incontro

### 5.1 Il dialogo costruito **[costruito]**

1. «La tradizione dice che fui vescovo qui, più di mille anni fa.»
2. «Allora questa era terra di confine, tra acque e paludi.»
3. «Di me restano poche tracce: un nome, qualche data, dei racconti.»
4. «Una traccia, da sola, non parla. Vuoi imparare a farla parlare?» → [Sì, proviamo] apre la bottega · [Non ancora]

### 5.2 Il dialogo proposto **[da approvare]**

Il «qui» della prima battuta costruita mette Maurelio nella Cattedrale, che le fonti datano 1135 (§3.2): Maurelio vescovo «qui» non è sostenuto da nessuna fonte letta. La proposta porta nel dialogo il racconto del Po e di Voghenza e resta dentro i limiti (≤ 18 parole, 4 battute), con Maurelio che parla solo di sé:

1. «Sono Maurelio. Di me si racconta molto, ma si sa poco.» (11 parole)
2. «Si dice che fui vescovo della Chiesa nata a Voghenza, poi passata sul Po.» (14) — *fonti: Guarini 1621; Chronica parva via Frizzi, I*
3. «Nessuno scritto del mio tempo parla di me. Restano un nome e una festa.» (14) — *fonti: Frizzi, I (Marco Savonarola); Statuti 1567*
4. «Una traccia, da sola, non parla. Vuoi imparare a farla parlare?» (11) → [Sì, proviamo] · [Non ancora]

Il rimando dopo la soglia resta quello di `anno1-mappa.md` (§11).

---

## 6. Ripasso a distanza

**Alla tappa 1-1 non c'è ripasso**: nessuna carta è ancora in scadenza. La carta di Maurelio entra nel sistema di Leitner al livello bronzo (§9); il suo primo ripasso è all'inizio della prima tappa giocata dopo l'intervallo di un giorno (`gioco.md` §4.2: intervalli di 1, 3, 7, 14 e 30 giorni, al massimo sei carte per sessione). **[costruito]** per la carta («Bronzo · primo ripasso domani»); il ripasso stesso è **[da fare]** nel prototipo.

**Le domande di ripasso che questa carta porterà** **[proposta]**, da cui il gioco ne pesca da 2 a 4 alle tappe successive (ciascuna una scelta, consegna ≤ 10 parole):

1. «1135, da solo: dato o informazione?» — dato · informazione · conoscenza.
2. «"La Cattedrale fu fondata nel 1135": che cos'è?» — informazione · dato · saggezza.
3. «Chi dice che Maurelio fu vescovo?» — una tradizione antica · un documento del suo tempo · nessuno.
4. «Quale motto è sulla carta di Maurelio?» — il motto vero e due falsi.

---

## 7. Bottega **[costruito]**

Regole generali in `videogioco-5-duchi-esercizi.md` §1 e `modello-di-livello.md` §3. Per ogni gradino: **4 esercizi giusti** su una **pool di 20** esercizi equivalenti, estratti a caso, generati con un seme diverso per ogni studente; nessun contenuto ripetuto nella pool (controllo di unicità in `buildPool`, `sorgenti/esercizi1.js`).

| Gradino | Nome | Meccanismi (a rotazione nella pool) | Passaggi |
|---|---|---|---|
| 0 | Esempio animato | 4 schermate: numero da solo → numero con contesto → due informazioni collegate → le tre parole con i loro colori | — |
| 1 | Riconosci | `smista` (tre cesti), `vf` (vero o falso lampo), `intruso` (griglia 2 × 2) | 1 |
| 2 | Trasforma | `vesti` (che cosa può essere questo valore?), `icona` (quale strumento dà senso al dato?), `costruisci` (metti in ordine i pezzi della frase) | 1 |
| 3 | Collega | `conclusione` (due informazioni → conclusione → perché), `scala` (dal più semplice al più ricco), `tripla` (tre etichette su tre carte) | 2–3 |

**Banche dati del generatore:**

- **9 fatti verificati**: Cattedrale 1135, Castello 1385, Università 1391, Borso duca 1471, Addizione Erculea 1492, Copernico laureato 1503, *Orlando furioso* 1516, Devoluzione 1598, UNESCO 1995;
- **10 valori** con tipo e frase in tre pezzi: 1135, 1492, 15:40, 08:05, 37,8 °C, 21 °C, 44121 (CAP), 9 km, 0532 (prefisso), 12;
- **12 affermazioni** vero/falso sulle tre parole.

**Che cosa manca rispetto al modello** **[da fare]**:

- la riga «perché lo fai» e il nome del processo all'ingresso della bottega (§2.4);
- la domanda «come ci sei arrivato?» nel gradino 3, che entra nella coerenza (§2.2);
- **tre fatti del racconto** nella banca, perché la bottega parli della tappa e non solo di Ferrara in generale **[proposta]**: «1366: prima memoria del culto di Maurelio» (Frizzi, I); «1419: le reliquie di Maurelio portate sotto un altare di San Giorgio» (Frizzi, I; Guarini 1621); «1463: la festa di Giorgio e Maurelio è giorno festivo per legge» (Frizzi, I). Con questi tre il gradino 3 può chiedere, per esempio, «1366 e 1419: che cosa concludi sul culto di Maurelio?» — *che era già vivo prima del 1419* (giusta) · *che nacque nel 1419* · *niente*.

---

## 8. Soglia e pausa

**Soglia del livello di informatica** **[costruito]**:

- **gradini 1 e 2**: un esercizio conta se è giusto;
- **gradino 3**: conta se l'esito è giusto (E = 1) **e** la coerenza dei passaggi è almeno 0,7;
- **soglia**: **4 esercizi validi al gradino 3**. Superata la soglia si aprono l'uscita verso la 1-2 e le visioni;
- **da guardare nel report**: risposte al gradino 3 date in meno di 6 secondi, segnalate senza penalità.

La soglia di informatica è la sola che apre la tappa successiva; il ripasso Leitner ne fa parte dalla tappa 1-2 (`modello-di-livello.md` §9 Q2). Le soglie dei sei livelli linguistici sono nel §14.0.

**Pausa di autoregolazione** **[costruito]**: dopo due errori consecutivi compare un cerchio che si allarga e si stringe («Inspira mentre il cerchio cresce, espira mentre si stringe. Che cosa provi adesso? Puoi sentirlo, e poi scegliere come ripartire.»). Il pulsante «Riparto» si attiva dopo 4 secondi. Nei gradini 2 e 3, dopo la pausa si torna al gradino precedente con un'istanza nuova. Vale identica nei sei livelli linguistici.

---

## 9. Carta del personaggio **[costruito]**

| Campo | Valore |
|---|---|
| Figura | `ritratto_maurelio.png`, «San Maurelio (disegno)», 96 × 108 px a schermo (il file è 48 × 54) |
| Nome, epoca | San Maurelio · VII secolo · tradizione |
| Attendibilità | D + M |
| Concetto | Dato, informazione, conoscenza |
| Motto | «Il numero da solo tace; con un contesto parla; collegato ad altro, ragiona.» |
| Padronanza | Bronzo · primo ripasso domani |

**Retro della carta** (`gioco.md` §3.1: tre fatti, la domanda critica, la posizione sulla linea del tempo) **[proposta]**:

- tre fatti: «Il suo culto è scritto dal 1366.» · «Le monete di Ferrara portarono il suo nome.» · «Dove fu vescovo, le fonti non concordano.» (Frizzi, I; Guarini 1621);
- domanda critica (scheda P01): «Quando una storia fa parte dell'identità di una comunità, possiamo studiarla anche se non tutto è verificabile?»;
- linea del tempo: il tratto sfumato sul VII secolo, fascia E1.

---

## 10. Premio di informatica **[da approvare]**

Un premio per livello, nella salvadanaio, con tre righe (`premi.md` §3–§4). Per l'informatica dell'anno 1 le categorie sono **architettura (D)** e **pittura (B)** (`premi.md` §3, ultima riga); `dati/premi.json` assegna al record `1-1-INFO` la categoria **D** e lascia `premio` a `null`. La proposta, la sua alternativa in D e le quattro prove sono nel **§17.1**. Il file dei premi è generato e **non si modifica a mano**: quando Pietro approva, il premio passa nel generatore (`sorgenti/premi_catalogo.py`).

---

## 11. Rimando e uscita **[costruito]**

Dopo la soglia, Maurelio dice il rimando di `anno1-mappa.md` §2:

1. «Le tracce passano di mano in mano.»
2. «Lungo il fianco della chiesa si commercia da secoli. Vai a destra, verso la Loggia.»
3. (riga di sistema, non di Maurelio) «(Sono comparse due visioni: puoi seguirle, se vuoi.)»

Sul confine destro compare la freccia rossa verso la Loggia dei Merciai (tappa 1-2); attraversandola si torna alla mappa, dove la tappa 1-2 compare come «?». **Un dubbio** **[da approvare]**: la seconda battuta parla del commercio «da secoli» lungo il fianco della Cattedrale, cioè di un tempo successivo a Maurelio. È il rimando scritto nella tabella delle tappe e si tiene, ma è il solo punto in cui Maurelio esce dalla sua epoca.

---

## 12. Visioni e slot facoltativi

Le visioni sono consecutive (A2 solo dopo A1), in tono seppia, non servono per proseguire e restano disponibili anche dopo (`gioco.md` §3.4). Corrispondono ai due approfondimenti della scheda (`B11.6`, `L1.5`).

| Visione | Dove | Meccanismo | Contenuto | Stato |
|---|---|---|---|---|
| A1 · Metadati | San Giorgio, (3,6; 2,6) | `coppie`: collega campo e valore | Autore → Nicholaus, scultore · Data → 1135 · Luogo → Portale della Cattedrale · Soggetto → San Giorgio e il drago | **[costruito]** |
| A2 · Piramide DIKW | Lapide, (−13; 1,6) | `piramide`: impila dal basso | Dati (arancio) → Informazioni (blu) → Conoscenza (verde) → Saggezza (viola) | **[costruito]** |

**I due slot facoltativi** (`modello-di-livello.md` §5: un personaggio citato e non ancora incontrato diventa una scheda interattiva, meglio se si incontra di nuovo dopo):

| Slot | Candidato | Da dove viene | Proposta | Stato |
|---|---|---|---|---|
| 1 (A1) | **San Giorgio** (P02, «tarda antichità (culto)», attendibilità M + L) | è l'unico facoltativo della 1-1 nel catalogo (`dati/videogioco-5-duchi-facoltativi.json`, `anno1-mappa.md` §2) | resta com'è; ha già il ritratto `ritratto_P02.png` («immagine tradizionale») | **[costruito]** |
| 2 (A2) | **Plinio il Vecchio** | è il primo dei personaggi citati non ancora incontrati che questa tappa nomina: il testo autentico del latino è suo (`dati/lingue/personaggi_citati.json`, «candidato facoltativo dove il latino incontra la scienza») | Plinio compare alla lapide e introduce la piramide: ha raccolto fatti da cento autori e ne ha scritto i nomi. Si incontra di nuovo dove il latino lo cita ancora (la voce «gli starnuti») | **[da approvare]** |

**Le battute proposte per Plinio** (A2, ≤ 18 parole, solo di sé):

1. «Sono Plinio. Ho raccolto ventimila fatti da cento autori, in trentasei libri.» (12) — *fonte: Plinio, Naturalis historia, praefatio 17, «XX rerum dignarum… ex exquisitis auctoribus centum inclusimus XXXVI voluminibus» (`fonti/latino/plinio-il-vecchio-naturalis-historia-praef-1-5.txt`)*
2. «Ho scritto i nomi dei miei autori: è onesto dire da chi impari.» (12) — *praefatio 21, «auctorum nomina praetexui… fateri per quos profeceris»*
3. «Raccogliere fatti non basta: bisogna ordinarli, e poi giudicarli.» (8)
4. consegna: «Metti in ordine i quattro piani della piramide.» (8)

Plinio non ha un ritratto autentico: si usa un **emblema** (`ritratti.md` §1), da produrre con le regole degli emblemi. La lapide resta il luogo della visione; le battute costruite («Una pietra consumata. Si leggono solo alcune lettere.») restano come apertura.

---

## 13. Chicche

Facoltative, mai valutate, molto brevi, interattive (`modello-di-livello.md` §1, parte 13). Al massimo una porta l'aggancio trasversale, ed è l'art. 9.

| Chicca | Dove | Che cosa dice o fa | Fonte | Stato |
|---|---|---|---|---|
| I leoni del protiro | davanti ai gradini, a 1,3 m dall'asse di un leone | «Due leoni di marmo rosso reggono le colonne del portale.» · «Sono lì da quasi novecento anni.» | Cattedrale 1135 (Frizzi, II) | **[costruito]** |
| La facciata | ai piedi dei gradini, lontano dai leoni | «La facciata ha tre parti e tre punte.» · «Sotto è romanica, sopra è gotica: due epoche in un solo muro.» · «Anche un edificio è un messaggio, se sai leggerlo.» | — | **[costruito]** |
| Il cartello dell'art. 9 | (−12,5; 17) | «Costituzione, articolo 9.» · «La Repubblica tutela il paesaggio e il patrimonio storico e artistico della Nazione.» (alla lettera) · «Questa piazza è una traccia: la legge la protegge.» | Costituzione, art. 9 | **[costruito]** |
| La sede che cammina | accanto alla scheda di contesto, su richiesta | Tre tessere da mettere in ordine: Voghenza → San Giorgio → Cattedrale. Poi: «Così racconta una cronaca del Trecento. Non tutti gli storici sono d'accordo.» | Chronica parva, in Frizzi, I; Frizzi, II | **[proposta]** |
| Le monete di Maurelio | vicino a Maurelio, dopo la soglia | Una moneta con «S. MAVRELIVS»: «Un nome su una moneta: che cosa ti dice?» Tocchi tre risposte, tutte accettate, poi: «Che la città lo voleva come protettore.» | Frizzi, I | **[proposta]**; immagine di una moneta **[da fare]** (da cercare con licenza libera; nessun disegno inventato di una moneta reale) |
| I marmi di Voghenza | ai piedi della facciata | «Due marmi con pavoni e croci vennero dalla chiesa di Voghenza fin qui, racconta Scalabrini.» | Scalabrini 1773, «Aggiunte, alla pag. 6» | **[da approvare]**: Scalabrini li dice portati davanti alla facciata e poi nella cappella del Battistero; **dove siano oggi non è riscontrato**, e la chicca non entra finché non lo è |

---

## 14. I sei livelli linguistici

### 14.0 Regole comuni ai sei livelli

**Le nove componenti** (`lingue.md` §2): nucleo teorico, esempi, testo autentico, esercizi di comprensione, di produzione, di trasformazione, osservazione linguistica («occhio del linguista»), piccola sfida, confronto filologico (facoltativo, mai vuoto quando c'è). Il testo autentico viene **prima** del nucleo e non si spiega tutto.

**Come le componenti diventano bottega** **[proposta]**. I livelli linguistici usano gli stessi meccanismi dell'informatica (`lingue.md` §5.3). Per avere una soglia corretta dal gioco, la proposta è:

| Gradino | Componenti | Che cosa conta |
|---|---|---|
| 0 | testo autentico (con la sua azione) e nucleo | niente: è l'ingresso |
| 1 Riconosci | esempi ed esercizi di comprensione (4) | 4 giusti su una pool di 20 |
| 2 Trasforma | esercizi di trasformazione (6) e di produzione a tessere (5) | 4 giusti su una pool di 20 |
| 3 Collega | piccola sfida (8), con la domanda sul processo | **soglia del livello: 4 validi** (esito giusto e coerenza ≥ 0,7) |
| fuori soglia | produzione in testo libero (5), osservazione (7), confronto (9) | non valutati dal gioco; il testo libero va nel file di consegna e lo valuta il docente |

La soglia linguistica non apre la tappa successiva; apre il livello 1-2 della stessa lingua (`lingue.md` Q10). **I numeri (4 su 20, 0,7) sono presi dall'informatica e sono provvisori** per le lingue: `lingue.md` li fissa per gli esercizi dell'oggetto, non per i livelli (§17, punto 6). **Le pool da venti** di ogni gradino sono **[da fare]** per tutte e sei le lingue: qui ci sono i tipi di esercizio e gli esempi, non le venti istanze.

**L'oggetto di interazione** è facoltativo, non dà punti e non sblocca niente (`lingue.md` §5.2).

**Il test di ingresso** (`ripassi.md`): dieci domande, due minuti nell'anno 1, pescate fra le voci **superate**, con accanto l'origine di ciascuna. **Alla tappa 1-1 nessuna voce è ancora superata**: il test di una lingua si apre solo dopo la soglia di quel livello, e allora pesca solo fra le dieci domande che quel livello porta nella banca (R1, R3). Le dieci domande scritte qui sono **il contributo di questo livello alla banca**, e servono soprattutto ai test delle tappe successive.

**Le immagini delle voci** sono le scelte di Pietro del 14–17/12/2026 (`dati/lingue/scelte_immagini_anno1.json`), provvisorie fino alla revisione del livello: per `IT` e `FE` c'è un file; per `LA`, `EN`, `LIS`, `EL` la scelta è «nessuna», cioè **la voce va disegnata o ricercata**. Un disegno non può essere generato da un'IA (`lingue-immagini.md` §1).

### 14.1 Italiano — «1. La parola e il significato»

**Obiettivo.** Lo studente sa dire che cosa vuol dire una parola che non conosce usando il contesto, e sa che la stessa forma può cambiare significato nel tempo.

**Nucleo.** Una parola lega una forma (i suoni, le lettere) a un significato. Il legame è una convenzione: si impara, e nel tempo può spostarsi.

**Testo autentico** — Pellegrino Artusi, *La scienza in cucina e l'arte di mangiar bene*, 1891, ricetta **n. 104, «Spaghetti alla rustica»** (pubblico dominio; trascrizione Liber Liber, `fonti/italiano/artusi_la_scienza_in_cucina_etc.txt`). Il passo usato:

> «Gli antichi Romani lasciavano mangiare l'aglio all'infima gente, e Alfonso re di Castiglia tanto l'odiava da infliggere una punizione a chi fosse comparso a Corte col puzzo dell'aglio in bocca. […] Ci sono molte persone, le quali, ignare della preparazione dei cibi, hanno in orrore l'aglio per la sola ragione che lo sentono puzzare nel fiato di chi lo ha mangiato crudo o mal preparato; quindi, quale condimento plebeo, lo bandiscono affatto dalla loro cucina; ma questa fisima li priva di vivande igieniche e gustose […]»

*Azione* (consegna ≤ 10 parole): «Tocca le parole che oggi diresti in un altro modo.» Le parole attese: *infima*, *plebeo*, *affatto*, *fisima*. Per ciascuna il giocatore sceglie il significato fra tre, usando la frase intorno.

**Esempi.**

- *affatto* in Artusi vuol dire «del tutto» («lo bandiscono affatto»); oggi si usa quasi solo con *non* («non mi piace affatto»). Stessa forma, uso spostato.
- *aglio* → *agliata*: Messisbugo, *Banchetti*, 1549, elenca «Agliata biancha, e de diversi colori» (`fonti/italiano/bub_gb_9yA8AAAAcAAJ.txt`): una parola nuova costruita sulla vecchia.
- *aglio di Voghiera*: un nome di luogo dentro il nome di una cosa (`dati/lingue/cibi_per_tappa.json`: «È DOP»).

**Esercizi di comprensione** (gradino 1):

- `vf`: «Per Artusi l'aglio rinforza lo stomaco.» — vero («rinforzi lo stomaco, aiuti la digestione»).
- `vf`: «Per Artusi l'aglio va cotto molto nel soffritto.» — falso («state attenti che non si cuocia troppo»).
- `intruso` su quattro carte: *agliata*, *aglio*, *aglietto*… e una parola che somiglia senza essere della famiglia. *Le parole della pool vanno controllate su un dizionario prima di entrare* **[da fare]**.

**Esercizi di produzione** (gradino 2, a tessere): `costruisci` — «Componi la definizione di *fisima*.» con tessere che danno «un'idea strana che non ha ragione». In testo libero, fuori soglia: «Scrivi una frase con *affatto* come Artusi.» (valuta il docente).

**Esercizi di trasformazione** (gradino 2): `vesti` — la stessa parola in due frasi, una di Artusi e una di oggi («lo bandiscono affatto» / «non è affatto vero»): «Che cosa vuol dire *affatto* qui?»

**Osservazione linguistica** (non valutata): «Hai capito *fisima* senza dizionario. Che cosa ti ha aiutato: la parola o la frase?»

**Piccola sfida** (gradino 3, `conclusione`): due indizi dal testo — «i Romani lo davano all'infima gente» e «lo chiamano condimento plebeo» → «Che cosa vuol dire *plebeo* qui?» — *da gente povera, del popolo* (giusta) · *da cuoco* · *dal sapore forte* → «Perché?» — *le due frasi parlano di chi lo mangia* (giusta) · *lo dice il dizionario* · *suona così*.

**Confronto filologico** (facoltativo): **la stessa lingua, molto prima.** Frizzi riporta quattro versi in volgare che, secondo un manoscritto del mansionario del Duomo Giuseppe Masi citato da Scalabrini, si leggevano nella Cattedrale prima del terremoto del 1570 (Frizzi, II, «Questione sopra i versi italiani in essa scritti in mosaico»). L'OCR li dà così: «Il mile cento trenta cenge nato / Fo q[ues]to tempio a S. Gogio domnato / Da Glelmo ciptadin p[er] so amore / E nea fo l'op[er]a Nicolao scolptore». Il giocatore trova *ciptadin* → *cittadino*, *scolptore* → *scultore*, *tempio*. **Due dubbi dichiarati**: la lettura dell'OCR va collazionata sulla scansione (forme come «cenge», «domnato», «nea» sono probabilmente errori di lettura) **[da fare]**; e l'autenticità è discussa da secoli: Muratori, Bettinelli e Tiraboschi dubitavano dell'iscrizione volgare; Frizzi la difende nella forma riportata da Borsetti, e di questa variante tratta da Masi chiede «qual fede meriti l'officina donde fu tratta» (Frizzi, II). Il confronto si mostra con il dubbio, che è già una lezione del livello di informatica.

**Oggetto di interazione — l'aglio di Voghiera** (`dati/lingue/cibi_per_tappa.json`): curiosità «È DOP»; segnalazione aperta: nei ricettari antichi del progetto l'aglio compare solo come ingrediente di salse e Voghiera non è citata. Tre esercizi brevi facoltativi con i meccanismi della bottega (per esempio `smista`: «aglio, agliata, Voghiera: cosa, piatto, luogo»).

**Immagine.** `File:Aglio di voghiera bulbi.jpg`, autore F Ceragioli, **CC BY-SA 4.0**, «Aglio di Voghiera: three bulbs» (scelta di Pietro; licenza letta sui metadati di Wikimedia Commons il 17/12/2026).

**Test di ingresso — le dieci domande** (contributo alla banca): 3 vero/falso sul passo di Artusi; 3 significati in contesto (`vesti`) su *infima*, *plebeo*, *affatto*; 2 famiglie di parole (`intruso`); 1 ordine di tessere (`costruisci`); 1 dal confronto (*ciptadin* → ?). Tre scritte:

1. «"Lo bandiscono affatto": *affatto* vuol dire…» — del tutto · per niente · a volte.
2. «Quale parola è della famiglia di *aglio*?» — agliata · aquila · taglio.
3. «*Ciptadin*, oggi:» — cittadino · capitano · cipolla.

### 14.2 Ferrarese — «1. Cos'è una varietà linguistica»

**Obiettivo.** Lo studente sa che una lingua ha varietà legate al luogo, e che nessuna è l'errore di un'altra.

**Nucleo.** Una varietà è un modo di parlare legato a un luogo, a un gruppo o a un tempo. Il ferrarese ha più varietà, e l'italiano stesso è una varietà (`lingue.md` §1.4, regola 3).

**Testo autentico** — due detti dal vocabolario di Luigi Ferri, *Vocabolario ferrarese-italiano*, Ferrara 1889 (pubblico dominio; `fonti/dialetto/vocabolarioferr00ferrgoog.txt`), riscontrati nel testo:

- s.v. *Mulìn*: «Tuti i tira l'aqua al so mulin» — glossa di Ferri: «Ogni gallo raspa a sé».
- s.v. *Cunfòndar*: «Cunfondarss in t'un bichièr d'aqua» (prov.) — glossa di Ferri: «Inciampare nelle cialde e nei cialdoni».

*Azione*: il detto arriva a tessere mescolate, e il giocatore lo ricompone; poi abbina il detto alla glossa.

**Esempi.**

- **Le varietà del ferrarese** secondo il traduttore (`pietrofabbri/traduttore-ferrarese`, file `varieta.json`, fonte Wikipedia «Dialetto ferrarese», CC BY-SA 4.0): *cittadino* (Ferrara dentro le mura), *centrale* o «arioso» (fra gli altri Voghiera, Portomaggiore, Copparo), *occidentale* (Bondeno, Vigarano Mainarda), *orientale* (Codigoro, Comacchio, Goro), *transpadano* (oltre il Po, ibrido col polesano). Fiscaglia, Ostellato, Occhiobello e Goro compaiono in due varietà: i confini sono sfumati.
- **Una varietà ha parole per il suo mondo**: Azzi, *Vocabolario domestico ferrarese-italiano*, 1857, registra «Bùrga da mulin da Po», in italiano «Burchia» (`fonti/dialetto/vocabolariodome01azzigoog.txt`).
- **Il soggetto ripetuto**: nel detto c'è «Tuti *i* tira»; nel ferrarese il verbo vuole il soggetto espresso con un pronome (traduttore, regola R030 di `regole_grammaticali.json`: «a pióv» = «piove»).

**Esercizi di comprensione** (gradino 1):

- `smista` in tre cesti (cittadino, centrale, orientale): «Dove si parla questa varietà?» — Ferrara dentro le mura → cittadino; Voghiera → centrale; Comacchio → orientale. Nella pool, altre terne con *occidentale* (Bondeno) e *transpadano* (Canaro).
- `vf`: «Per Ferri, "tirare l'acqua al proprio mulino" è parlare di mulini.» — falso: Ferri lo spiega con un altro proverbio.

**Esercizi di produzione** (gradino 2): `costruisci` — ricomporre «Tuti i tira l'aqua al so mulin» dalle tessere. In testo libero, fuori soglia: «Spiega il detto con parole tue.» **La raccolta di detti a casa non si propone**: la regola del consenso è ancora una questione aperta (`lingue.md` §7, Q3).

**Esercizi di trasformazione** (gradino 2): `vesti` — il detto ferrarese accanto all'italiano «tutti tirano l'acqua al proprio mulino»: «Quale parola ferrarese corrisponde a *proprio*?» — *so* (giusta) · *al* · *i*.

**Osservazione linguistica** (non valutata): «Ferri traduce un proverbio con un altro proverbio. Perché non parola per parola?»

**Piccola sfida** (gradino 3, `conclusione`): «Goro è nella varietà orientale» e «Goro è nella varietà transpadana» → «Che cosa concludi?» — *i confini fra varietà sono sfumati* (giusta) · *una delle due fonti sbaglia* · *a Goro non si parla ferrarese* → «Perché?» — *la stessa fonte lo dice di più paesi* (giusta) · *Goro è grande* · *lo dice il nome*.

**Confronto filologico**: non c'è a questo livello. Il confronto naturale (lo stesso detto in italiano) è già nella trasformazione, e un confronto ripetuto non aggiunge contenuto (`lingue.md` §2, «mai vuoto quando c'è»).

**Oggetto di interazione — i detti sull'acqua** (`dati/lingue/bozze_150/FE.json`, voce sostituita a «i detti sul Po», di cui i vocabolari non hanno esempi): i due detti qui sopra.

**Due cose da proporre al traduttore** (`lingue.md` §5.4: ogni parola ferrarese si controlla sul glossario del traduttore, e i detti trovati per il gioco si propongono al suo elenco) **[da fare]**: (1) «Tuti i tira l'aqua al so mulin» non è nell'elenco dei proverbi del traduttore (`proverbi.jsonl`; il secondo detto c'è, come P00015); (2) la voce *Mulìn* («Mulino», Ferri 1889) non è nel glossario, che ha *Mulinar* e *Mulinài*. Si propongono con le regole del traduttore (`CONTRIBUTING.md` di quel repository).

**Immagine.** `File:Po di Volano al tramonto (Migliarino, Fiscaglia).JPG`, autore Threecharlie, **CC BY-SA 4.0** (scelta di Pietro; licenza come registrata in `dati/lingue/scelte_immagini_anno1.json`).

**Test di ingresso — le dieci domande**: 2 ricomposizioni di detti; 2 abbinamenti detto–glossa; 3 luoghi–varietà; 1 sul pronome soggetto; 1 su *so* = *proprio*; 1 sulla parola del mondo del Po (*bùrga*). Tre scritte:

1. «Voghiera: quale varietà del ferrarese?» — centrale · cittadino · transpadano.
2. «"Al so mulin": *so* vuol dire…» — proprio · sopra · solo.
3. «Il ferrarese è un italiano sbagliato?» — no, è una varietà · sì · solo in campagna.

### 14.3 Latino — «1. Alfabeto e pronuncia»

**Obiettivo.** Lo studente legge ad alta voce una frase latina con una delle due pronunce, e sa dire da quali fonti sappiamo come suonava il latino.

**Nucleo.** Il latino si scrive con il tuo alfabeto, ma non tutte le lettere suonano come in italiano. Il suono antico non si sente più: si ricostruisce dalle fonti. Ferrara ha sempre sentito il latino della Chiesa; il latino di Plinio si legge anche con la pronuncia ricostruita.

**Testo autentico** — Plinio il Vecchio, *Naturalis historia* **37.44** (ed. Mayhoff, `fonti/latino/plinio-il-vecchio-naturalis-historia-mayhoff-vol5b-libri-33-37.txt`; riscontrato):

> «Pado vero adnexa fabula est evidente causa, hodieque Transpadanorum agrestibus feminis monilium vice sucina gestantibus, maxume decoris gratia, sed et medicinae, creditur quippe tonsillis resistere et faucium vitiis, vario genere aquarum iuxta Alpis infestante guttura hominum.»

(Al Po è legata la leggenda, e c'è una ragione evidente: ancora oggi le contadine della Transpadana portano l'ambra come collana, soprattutto per bellezza, ma anche come rimedio; si crede infatti che protegga le tonsille e la gola, che le acque di vario genere vicino alle Alpi danneggiano.)

*Azione*: «Tocca le lettere che Plinio pronunciava diverse da te.» — con la pronuncia ricostruita: la *c* di *sucina*, *medicinae*, *faucium* (sempre dura); il gruppo *ae*; la *u* di *maxume*.

**Esempi.**

- *sucinum* viene da *sucus*: Plinio stesso lo dice, poco prima: «arboris sucum esse etiam prisci nostri credidere, ob id sucinum appellantes» (*NH* 37.43, stessa edizione).
- Gli Statuti di Ferrara del 1567 scrivono «Georgii & Maurelii huius almae civitatis Ferrariae patronorum» con *u* per *v* («ciuitatis») e con una *e* con un segno al posto di *ae* (l'OCR la legge «?»: **da riscontrare** sulla scansione) (`fonti/latino/statuta-urbis-ferrariae-1567.txt`). È il latino che Ferrara ha prodotto: lo stesso nome del patrono che il giocatore ha appena incontrato.
- Quintiliano scrive che fra *u* e *i* c'è un suono di mezzo («medius est quidam u et i litterae sonus: non enim sic *optimum* dicimus ut *opimum*», *Institutio oratoria* 1.4.8) e che *optimus* e *maximus*, scritti prima con la *u*, presero la *i* «primum Caesaris inscriptione» (1.7.21) (`fonti/latino/quintiliano-institutio-oratoria-1.txt`).

**Esercizi di comprensione** (gradino 1):

- `vf`: «Le contadine portavano l'ambra solo per bellezza.» — falso («sed et medicinae»).
- `intruso`: *sucina*, *tonsillis*, *faucium*, *aquarum* → quale parola italiana non ne discende? (le coppie *tonsille*, *fauci*, *acque* sono note; la quarta carta è una falsa amica) **[da fare]**: le carte si controllano su un dizionario.

**Esercizi di produzione** (gradino 2): `costruisci` a lettere maiuscole — «Scrivi SUCINA come su una pietra romana.» → **SVCINA** (la *V* per il suono *u*).

**Esercizi di trasformazione** (gradino 2): `smista` — parole del passo in due cesti, «c come in *cena*» e «c come in *casa*», **secondo la pronuncia della Chiesa**; poi le stesse in un solo cesto con la pronuncia ricostruita. La consegna dice quale pronuncia si sta usando.

**Osservazione linguistica** (non valutata): «Due stampe di Plinio scrivono *maxume* e *maxime*. Chi sbaglia?» — nelle due scansioni del progetto la vol5b stampa *maxume*, la vol5 *maxime*; con Quintiliano il giocatore scopre che forse nessuno sbaglia.

**Piccola sfida** (gradino 3, `conclusione`): «L'ambra arriva dai Germani in Pannonia» (*NH* 37.43, «adfertur a Germanis in Pannoniam maxume») e «le contadine del Po la portano al collo» (37.44) → «Da dove veniva la loro ambra?» — *da lontano, non dal Po* (giusta) · *dal Po* · *dalle Alpi* → «Perché?» — *Plinio dice da dove arriva* (giusta) · *il mito lo dice* · *lo dice il nome*. Prima della domanda sul processo, il passaggio fra domini: «Con Maurelio hai distinto un fatto da una fonte. Ora lo fai con i suoni del latino.»

**Confronto filologico** (facoltativo): con il greco, §14.7. È **lo stesso confronto** che si apre anche dal livello del greco, e si conta una volta sola.

**Oggetto di interazione — l'ambra contro il male di gola** (`dati/lingue/bozze_150/LA.json`, parola *sucinum*). La curiosità della bozza (le Eliadi in Ovidio) **non si usa qui** **[proposta]**: il mito di Fetonte entra una volta sola nella tappa, nel confronto del §14.7, per non ripetersi fra latino e greco.

**Immagine.** «Nessuna» (Pietro, 14/12/2026): **da ricercare** una fotografia di un'ambra romana con licenza libera (termini della bozza: «Roman amber necklace»), oppure da disegnare a mano.

**Test di ingresso — le dieci domande**: 2 vero/falso sul passo; 2 su *c* nelle due pronunce; 2 sulle lettere V/U; 2 parole latine → italiane; 1 su Quintiliano (da dove sappiamo il suono); 1 sull'etimologia di *sucinum*. Tre scritte:

1. «*Sucinum* viene da…» — *sucus*, succo · *sol*, sole · *sucula*.
2. «Come sappiamo come suonava il latino?» — dagli scrittori antichi · dalle registrazioni · dai dizionari moderni.
3. «Su una pietra romana, *SVCINA* si legge…» — sucina · svcina · sfcina.

### 14.4 Inglese — «1. Suoni dell'inglese»

**Obiettivo.** Lo studente sa che in inglese lettere e suoni non coincidono, e riconosce lo stesso suono scritto in modi diversi.

**Nucleo.** In inglese la stessa lettera può fare suoni diversi, e lo stesso suono può avere grafie diverse. Per pronunciare bisogna ascoltare, non solo leggere. (Livello CEFR reale A1, `lingue.md` §1.3.)

**Testo autentico** — **«Sumer is icumen in»**, canone del XIII secolo, British Library, **Harley MS 978, f. 11v** (pubblico dominio). Esistenza e collocazione sono riscontrate su due pagine aperte il 17/12/2026: la trascrizione dei *Wessex Parallel WebTexts* dell'Università di Southampton (https://www.southampton.ac.uk/~wpwt/harl978/sumertrs.htm) e la scheda della fonte nel catalogo DIAMM (https://www.diamm.ac.uk/sources/434). **Il testo intero non è stato letto in questa sessione** **[da fare]**: si copia dalla trascrizione di Southampton e si collaziona. Si usa l'incipit, «Sumer is icumen in, / Lhude sing cuccu!», con una registrazione libera da cercare **[da fare]**. Il legame con la voce: è un canto dell'estate, e la voce della tappa è la musica estiva di Belriguardo.

*Azione*: «Ascolta: tocca quando senti *cuccu*.» Poi: «Trova la parola di oggi: *Sumer* → ?» (*summer*).

**Esempi.** *summer*, *sun*, *some*: tre grafie, lo stesso suono vocalico; *sing*, *song*, *sung*: tre vocali, un solo verbo; *cuckoo* e *cuculo*: il nome imita il verso.

**Esercizi di comprensione** (gradino 1): `vf` — «Il canto parla dell'estate che arriva.» (vero); `intruso` — fra *summer*, *sun*, *some*, *soon*, quale non ha il suono di *summer*? (*soon*).

**Esercizi di produzione** (gradino 2): `costruisci` — «Riscrivi *Sumer is icumen in* in inglese di oggi.» con tessere che danno «Summer has come in».

**Esercizi di trasformazione** (gradino 2): `vesti` — una parola, tre pronunce registrate: quale è quella giusta? (richiede registrazioni libere: `dati/lingue/audio_disponibili.json` dice quali esistono; **[da fare]** la scelta).

**Osservazione linguistica** (non valutata): «Perché il cuculo ha quasi lo stesso nome in tante lingue?»

**Piccola sfida** (gradino 3, `tripla`): tre carte (*sun*, *soon*, *son*), tre etichette di suono, ascoltando le registrazioni: il giocatore scopre che *sun* e *son* suonano uguali e si scrivono diversi.

**Confronto filologico** (facoltativo): l'inglese del XIII secolo e quello di oggi, nello stesso verso (*Sumer* / *summer*; *cuccu* / *cuckoo*). È un confronto con una fase antica della stessa lingua (`lingue.md` §2).

**Oggetto di interazione — la musica estiva di Belriguardo** (`dati/lingue/bozze_150/EN.json`). Belriguardo, la delizia estense «nella villa di Voghiera», era il luogo dell'estate della corte, dove sotto Alfonso II «i giuochi, la musica, le cavalcate, le cacce» erano le occupazioni (Frizzi, III e IV); Lockwood (1987, p. 188) conferma che la famiglia ducale passava l'estate in villa, «specialmente Belriguardo», e fra i balli di Domenico da Piacenza elenca «Belriguardo» (p. 88; scheda in `fonti/inglese/lockwood_1987_schede.md`). Il trattato di Guglielmo Ebreo (ed. 1873) riporta il ballo come «Bel Riguardo» (`fonti/inglese/README.md`). Il ponte con l'inglese è la parola *summer*.

**Immagine.** «Nessuna» (Pietro, 14/12/2026): **da ricercare** (termini della bozza: «Delizia di Belriguardo», «Voghiera Belriguardo»).

**Test di ingresso — le dieci domande**: 3 ascolti (quale parola senti?); 3 stesso suono, grafia diversa; 2 dall'inglese antico all'inglese di oggi; 1 sull'onomatopea; 1 sul canto. Tre scritte:

1. «*Sumer*, oggi, si scrive…» — summer · sumer · simmer.
2. «Quale parola ha il suono di *sun*?» — son · soon · sin.
3. «*Cuckoo* imita…» — il verso dell'uccello · un nome di luogo · niente.

### 14.5 Lingua dei segni italiana (LIS) — «1. Cos'è una lingua visivo-gestuale»

**Obiettivo.** Lo studente sa che la LIS è una lingua con una grammatica sua, che usa mani, viso e spazio, e che non è italiano mimato.

**Nucleo.** Una lingua può viaggiare sulla vista invece che sull'udito: la LIS usa le mani, il viso e lo spazio. Un gesto che imita una cosa non è ancora un segno della lingua.

**Testo autentico** — un video della **Convenzione ONU sui diritti delle persone con disabilità, articolo 2**, tradotto in LIS dal CNR ISTC (gruppo SILIS), su Wikimedia Commons, categoria «Videos in Italian Sign Language» (`lingue.md` Q4bis: 49 articoli con il testo italiano parallelo dichiarato nella fonte; 54 dei 55 video della categoria sono CC BY-SA 4.0, uno CC BY 3.0; conteggio del 03/10/2026 in `dati/lingue/video_lis_disponibili.json`). L'articolo 2 è quello delle definizioni della Convenzione. **Il nome esatto del file e la sua licenza vanno letti sulla categoria** **[da fare]**: il file dei dati conserva i conti, non i nomi. Il testo italiano si prende **dalla fonte**, non si scrive (`lingue.md` Q4bis).

*Azione*: il video senza audio (come è); «Guarda: che cosa si muove oltre alle mani?» Il giocatore tocca *viso*, *spalle*, *sguardo* su una sagoma.

**Esempi.** Il gesto della voce, «impastare l'argilla del Po e modellarla a mano» (`dati/lingue/bozze_150/SI.json`), è un **gesto del mestiere**: lo capisce chiunque, perché imita. Il segno della LIS per *argilla* **il gioco non lo mostra**: non lo sa disegnare, e non lo scrive a tavolino (`lingue.md` Q4). I titoli dei livelli LIS 4–7 di Pietro — Configurazioni, Movimento, Orientamento, Luogo — sono le quattro cose che il giocatore imparerà a guardare in un segno.

**Esercizi di comprensione** (gradino 1): `vf` — «Nel video si muovono solo le mani.» (falso); `intruso` — *mani*, *viso*, *spazio*, *voce*: che cosa la LIS non usa? (*voce*).

**Esercizi di produzione** (gradino 2 e fuori soglia): la produzione vera è la **pagina del quaderno dei segni** (premio K, §17.6): il giocatore descrive un segno visto nel video — una mano o due, dove, come si muove — e scrive la sua frase. Il gioco non la corregge; la valuta il docente.

**Esercizi di trasformazione** (gradino 2): `costruisci` — la descrizione del gesto del vasaio («impastare») va riscritta nelle quattro voci *forma della mano*, *luogo*, *movimento*, *orientamento*, scegliendo fra tessere. Si descrive il gesto, non un segno LIS.

**Osservazione linguistica** (non valutata): «Dove guarda chi segna, mentre segna? Il viso fa parte della frase?»

**Piccola sfida** (gradino 3, `conclusione`): «Il gesto del vasaio lo capisci subito» e «il video non lo capisci senza testo» → «Che cosa concludi?» — *la LIS è una lingua: si impara* (giusta) · *la LIS è mimica* · *il video è sbagliato* → «Perché?» — *un segno è una convenzione, non solo un'imitazione* (giusta) · *le mani sono lente* · *mancano le parole*.

**Confronto filologico**: non c'è a questo livello. Un confronto fra LIS e italiano richiede di sapere la LIS, e la comunità sorda si coinvolge dopo l'anno 1 (`AGENTS.md` §3.1, «Le lingue»).

**Oggetto di interazione — le fornaci romane di Voghenza** (`dati/lingue/bozze_150/SI.json`; fonte della bozza: rivista della Fondazione Estense, 2003, **non riletta in questa sessione**). Che Voghenza fosse abitata in età romana lo dice anche l'iscrizione di Lucio Cassio Celere che Guarini registra (1621, libro VI, la voce di Voghenza). La curiosità della bozza («la prima diocesi del territorio ferrarese, poco dopo il 313… quindici vescovi») **non si usa finché non è riscontrata** su una fonte letta: le fonti locali ne discutono l'esistenza stessa (§3.2).

**Immagine.** «Nessuna» (Pietro, 14/12/2026): **da ricercare** (termini della bozza: «Voghenza Roman kiln», «Voghenza archeologia fornace»).

**Test di ingresso — le dieci domande**: 3 sui canali (mani, viso, spazio); 2 gesto o segno; 2 sul video (che cosa dice il testo italiano accanto); 2 sui quattro parametri; 1 sul pregiudizio. Tre scritte:

1. «La LIS è l'italiano fatto con le mani?» — no, è una lingua · sì · solo in parte.
2. «Che cosa la LIS non usa?» — la voce · il viso · lo spazio.
3. «Il testo italiano del video, chi l'ha scritto?» — chi ha fatto il video · il gioco · nessuno.

### 14.6 Greco — «1. Alfabeto»

**Obiettivo.** Lo studente legge e traslittera una parola greca lettera per lettera, e riconosce le lettere che ingannano.

**Nucleo.** Il greco ha un alfabeto suo, di ventiquattro lettere. Molte le conosci già; alcune ingannano: Ρ è una *r*, Η è una *e* lunga. (Il CEFR qui è solo metafora, `lingue.md` §1.3.)

**Testo autentico** — Strabone, *Geografia*, **V 1, 5** (ed. Meineke, Teubner, `fonti/greco/strabone-geographica-meineke-vol3.txt`; riscontrato nel testo, che stampa θ come ϑ):

> «μάλιστα δ' ὁ Πάδος· μέγιστός τε γάρ ἐστι καὶ πληροῦται πολλάκις ἔκ τε ὄμβρων καὶ χιόνων»

(«soprattutto il Po: è infatti il più grande, e si riempie spesso di piogge e di nevi».) Il numero del paragrafo, 5, è quello della numerazione corrente; nel file il segno di paragrafo è un segno tipografico, e il numero va **riscontrato** sulla scansione **[da fare]**.

*Azione*: «Trova il nome del Po, lettera per lettera.» Il giocatore tocca Π, Α, Δ, Ο, Σ e ottiene *Pados*.

**Esempi.** Πάδος → *Pados* → latino *Padus* → *Po*. μέγιστος → *megistos*, «il più grande»: la stessa radice di *mega-* in *megabyte* (livello di informatica 1-7, unità di misura). Ἠριδανός (*Eridanós*), il nome che i Greci davano a un fiume del mito (`dati/lingue/bozze_150/EL.json`).

**Esercizi di comprensione** (gradino 1): `vf` — «Ρ greca si legge *p*.» (falso); `intruso` — Π, Δ, Σ, R: quale non è greca? (R).

**Esercizi di produzione** (gradino 2): `costruisci` — «Scrivi *Pados* con le lettere greche.» → ΠΑΔΟΣ.

**Esercizi di trasformazione** (gradino 2): traslitterare μέγιστος e poi `vesti`: «Quale parola italiana viene da qui?» — *megafono* (giusta) · *magro* · *mese*.

**Osservazione linguistica** (non valutata): «*Mega-* nei computer e Strabone che parla del Po: perché la stessa parola?»

**Piccola sfida** (gradino 3, `scala`): metti in ordine Πάδος → *Pados* → *Padus* → *Po*, dal greco a oggi; poi la domanda sul processo («hai scomposto la parola in lettere»).

**Confronto filologico** (facoltativo): con il latino, §14.7.

**Oggetto di interazione — l'acqua del Po** (`dati/lingue/bozze_150/EL.json`, parola Ἠριδανός, legame «diretto: nome greco antico del Po»). Due correzioni proposte alla bozza **[da approvare]**: (1) il legame dice che gli autori greci «identificarono» il Po con l'Eridano, ma Strabone lo nega (§14.7): va scritto «alcuni autori lo identificarono, Strabone no»; (2) la curiosità su Fetonte non si usa qui, perché il mito sta nel confronto (§14.7).

**Immagine.** «Nessuna» (Pietro, 14/12/2026): **da ricercare** una fotografia del Po a Ferrara diversa dal Po di Volano già usato dal ferrarese (termini della bozza: «Po river Ferrara»).

**Test di ingresso — le dieci domande**: 3 lettere che ingannano (Ρ, Η, Χ); 3 traslitterazioni; 2 parole italiane che vengono dal greco; 1 sull'ordine Πάδος → Po; 1 sul nome Ἠριδανός. Tre scritte:

1. «ΠΑΔΟΣ si legge…» — Pados · Rados · Padoz.
2. «La lettera Ρ greca è una…» — r · p · b.
3. «*Mega-* viene da…» — μέγας, grande · μῆλον, mela · *magis*.

### 14.7 Il confronto fra latino e greco: l'Eridano

Il latino e il greco della tappa hanno lo stesso fiume e lo stesso mito. Invece di raccontarlo due volte, la tappa lo mette **una volta sola**, come confronto esplicito fra due autori in due lingue, e lo apre da tutti e due i livelli **[proposta]**.

| | Plinio (latino) | Strabone (greco) |
|---|---|---|
| Il passo | *NH* 37.31-32: i poeti (Eschilo, Filosseno, Euripide…) dissero che le sorelle di Fetonte, mutate in pioppi, piangono ambra «iuxta Eridanum amnem quem Padum vocavimus» — «quod esse falsum Italiae testimonio patet»; e delle isole Elettridi «nullus umquam ibi fuisse certum est» | *Geografia* V 1, 9: si devono lasciare i miti «τὰ περὶ Φαέθοντα καὶ τὰς Ἡλιάδας… περὶ τὸν Ἠριδανόν, τὸν μηδαμοῦ γῆς ὄντα, πλησίον δὲ τοῦ Πάδου λεγόμενον», e le isole Ἠλεκτρίδες: «οὐδὲ γὰρ τούτων οὐδέν ἐστιν ἐν τοῖς τόποις» |
| In italiano | «è falso, e l'Italia ne è testimone»; «è certo che lì non ci fu mai nessuna isola con quel nome» | «l'Eridano, che non è in nessun luogo della terra, ma si dice vicino al Po»; «niente di tutto questo si trova in quei luoghi» |
| Fonte nel repository | `fonti/latino/plinio-il-vecchio-naturalis-historia-mayhoff-vol5b-libri-33-37.txt` | `fonti/greco/strabone-geographica-meineke-vol3.txt` |

**Che cosa fa il giocatore**: abbina le due colonne (*Elettridi* ↔ Ἠλεκτρίδες, *electrum* ↔ ἤλεκτρον, *Padus* ↔ Πάδος) e risponde a una domanda: «Su che cosa Plinio e Strabone sono d'accordo?» — *che il mito non dice il vero sul Po*. È la stessa lezione del livello di informatica — una storia non è un documento — vista in due lingue antiche. Plinio riferisce anche l'etimologia dei poeti: l'ambra si chiamerebbe *electrum* perché il Sole era detto *Elector* (37.31). Il giocatore può chiedersi se sia vera, ed è una domanda senza risposta corretta dal gioco.

---

## 15. Registrazione, misure contro la copia, report

**Che cosa finisce nel file di consegna** (`meccaniche.md` §1, `inventario.md` §3) **[costruito]** per l'informatica, **[proposta]** per le lingue:

- per ognuno dei sette livelli: stato, punti, indice di processo, tempo, tentativi, errori, semi delle istanze affrontate;
- le risposte al gradino 3 date in meno di 6 secondi, come indicatore da guardare;
- le risposte in testo libero, con la consegna a cui rispondono (`IT`: la frase con *affatto*; `FE`: il detto con parole tue; `LIS`: la pagina del quaderno), da valutare dal docente;
- la carta di Maurelio con livello e data del prossimo ripasso (collezione);
- i premi approvati, nella salvadanaio, con le tre righe; la pagina K del quaderno dei segni;
- per i test di ingresso: le dieci domande, le risposte, il tempo, l'origine di ciascuna (registro dei ripassi).

**Misure contro la copia** (`meccaniche.md` §2.6) **[costruito]**: selezione, copia, taglia, menu contestuale e trascinamento disattivati; filigrana con nome, numero dell'istanza e ora; esercizi diversi per ogni studente e a ogni tentativo; un passo visibile alla volta. Nei campi di testo libero dei livelli linguistici l'incolla è bloccato **[da fare]**.

**Report** **[costruito]**: il pulsante «Esporta il report» scarica un `.txt` con riepilogo, indicatori da guardare e codice di ripresa `5D1:<base64url del JSON>:c=<checksum>` (formato in `meccaniche.md` §1, versione ridotta). Il report deve aggiungere i sei livelli linguistici quando saranno costruiti **[da fare]**.

---

## 16. Lista di controllo

Il §7 del modello applicato alla tappa. «Fatto» vuol dire fatto per **tutti e sette** i livelli; dove vale solo per l'informatica, lo stato lo dice.

| # | Punto del modello | Stato | Che cosa manca |
|---|---|---|---|
| 1 | Scheda completa nel file dei livelli e coerente con `schema-livelli.md` | da fare | `nota_didattica` è `null` (proposta nel §2.1); i campi `processi` e `modalità` non esistono ancora nello schema (fase 4, `modello-di-livello.md` §9 Q6); i livelli linguistici non hanno ancora un file di schede |
| 2 | Luogo, personaggio e aggancio come nella tabella delle tappe; tipo di legame dichiarato | da approvare | luogo, personaggio e aggancio combaciano con `anno1-mappa.md` §2; il legame è C (luogo della memoria) e il dubbio sulle reliquie a San Giorgio è scritto (§3.2); da decidere la divergenza fra `tappe.json` e `anno1-mappa.md` (§17, punto 9) |
| 3 | Fatti verificati, dubbi in `note_verifica` | da approvare | i fatti nuovi hanno fonte letta (§3.2, §18); il testo nuovo di `note_verifica` di P01 è proposto nel §4 e va scritto nel sorgente dei personaggi dopo l'approvazione; restano da riscontrare l'anno della lettera di Agatone, il paragrafo di Strabone, la lettura dei versi volgari del 1135 |
| 4 | Dialogo nei limiti dell'anno e solo di sé | da approvare | il dialogo costruito è nei limiti ma mette Maurelio «qui» (§5.2); proposta nuova contata; il rimando esce dall'epoca di Maurelio (§11); le battute di Plinio sono proposte (§12) |
| 5 | Obiettivi scritti, al massimo tre, verificabili da un gradino | fatto | tre per l'informatica (§2.1); uno per ciascun livello linguistico, verificato dalla piccola sfida (§14) |
| 6 | Esiste la specifica della tappa con le sezioni della 1-1 | fatto | questo documento |
| 7 | Premio scelto, quattro prove, tre righe | da approvare | sette proposte nel §17; le licenze delle immagini non sono state lette (Wikimedia Commons ha risposto 429 il 17/12/2026: §17, «Che cosa non è stato verificato») |
| 8 | Generatori per ogni gradino, pool di 20 senza ripetizioni | fatto solo per l'informatica | le sei pool linguistiche sono da scrivere (§14.0); per l'informatica mancano i tre fatti del racconto e la domanda sul processo (§7) |
| 9 | Varietà dei meccanismi, almeno uno nuovo | fatto | prima tappa: tutti i meccanismi sono nuovi; nei livelli linguistici nessun meccanismo compare più di due volte di fila nello stesso gradino |
| 10 | Due visioni costruite e corrispondenti agli approfondimenti | fatto per le visioni, da approvare per lo slot 2 | A1 e A2 costruite; Plinio come personaggio della A2 è una proposta (§12) |
| 11 | Immagini dichiarate con licenza, controlli passati | da fare | sprite dichiarati e controllati (B9, controllo 10); immagini `IT` e `FE` con licenza; `LA`, `EN`, `LIS`, `EL` da ricercare; emblema di Plinio e moneta di Maurelio da produrre; immagini dei premi con licenza da leggere |
| 12 | Prototipo rigenerato e test automatico che gioca la tappa | da fare | il prototipo non cambia con questa versione; `sorgenti/test/shot9.js` arriva alla bottega, ma non c'è un test che giochi la tappa fino alla soglia e alle visioni, e Playwright non è stato eseguito in questa sessione; i livelli linguistici non sono costruiti |
| 13 | Tutti i verificatori verdi | fatto, con i due rossi noti | dopo questa versione girano verdi tutti tranne `verifica_tavolozza.py` e `lingue/verifica_metadati_mancanti.py`, rossi noti perché dipendono dalla rete |

---

## 17. Da approvare da Pietro

Ogni punto ha una raccomandazione. Fino alla risposta vale la raccomandazione solo dove il punto dice «si costruisce così».

### 17.1 I sette premi

**Come si leggono.** Per ogni premio: le tre righe (`chi`, `cosa`, `riflessione`), le quattro prove di `premi.md` §3 e che cosa è stato verificato. Le tre righe sono brevi e nella lingua del gioco. **Che cosa non è stato verificato**: le pagine dei file di Wikimedia Commons non si sono potute aprire (il 17/12/2026 la pagina e l'API hanno risposto con errore 429, troppe richieste), quindi **le licenze, gli autori delle fotografie e le date dei file non sono state lette**. L'esistenza dei file è riscontrata dai titoli restituiti da una ricerca sul dominio commons.wikimedia.org, salvo dove è detto. Una richiesta che non arriva non è una risposta negativa (`AGENTS.md` §3.2): per ogni premio la prova 1 resta **aperta** finché qualcuno non apre la pagina del file. I fatti sulle opere che non vengono da una fonte letta sono segnati «da riscontrare».

**Prova 4 (non è un duplicato)**: `dati/premi.json` non ha ancora nessun premio deciso (tutti `null`), quindi nessuno dei sette duplica un premio esistente; la prova va ripetuta quando il catalogo si riempie.

#### Informatica — categoria proposta B (il file dice D)

- **Proposta**: Hans Holbein il Giovane, *Gli ambasciatori*, 1533, Londra, National Gallery (numero d'inventario **da riscontrare**).
  - `chi`: «Hans Holbein il Giovane, pittore, 1533: un ritratto doppio con una macchia strana ai piedi.»
  - `cosa`: «La macchia è un teschio dipinto deformato: si riconosce solo guardando il quadro di lato.»
  - `riflessione`: «Lo stesso segno è macchia o teschio: senza il punto di vista giusto, un dato non informa.»
  - Prove: 1 **aperta** (il file su Commons non è stato cercato: la ricerca è stata spesa sugli altri premi); 2 sì, è il nucleo del livello — un dato diventa informazione con il contesto; 3 sì, non è nella storia della tappa (il progetto cita Holbein per il ritratto di Erasmo, anno 3, e per un ornamento da tavola fra le immagini delle lingue, non per questo quadro); 4 sì.
- **Alternativa in D**: la meridiana di Gian Domenico Cassini nella basilica di San Petronio, Bologna. File esistenti: `File:Bologna-San Petronio-Meridiana di Cassini.jpg`, `File:Cassini's Meridian Line, Basilica di San Petronio, Bologna (26078268553).jpg`, `File:Meridiana di S. Petronio.jpg` (categoria «San Petronio (Bologna) - Meridiana»). Contro: la meridiana è l'esempio della tappa 1-2 in `curricolo.md` («Analogico e digitale: meridiana e clessidra»), e il premio della 1-1 toglierebbe alla 1-2 il suo oggetto.
- **Raccomandazione**: Holbein, se Pietro accetta B per questo livello; altrimenti cercare un'architettura che non sia la meridiana.

#### Italiano — categoria E

- **Proposta**: la tavola dell'aglio di un erbario a stampa del Cinquecento, i *Discorsi* di Pietro Andrea Mattioli su Dioscoride: la parola, la figura e la descrizione nella stessa pagina. **Il file non è individuato**: la ricerca ha trovato la categoria Commons «Allium sativum - botanical illustrations», da sfogliare.
  - `chi`: «Pietro Andrea Mattioli, medico senese del Cinquecento: un libro di piante con figure.» (dati biografici **da riscontrare**)
  - `cosa`: «Nella stessa pagina: la parola *aglio*, il disegno della pianta, la spiegazione.»
  - `riflessione`: «Parola, immagine, spiegazione: senza tutte e tre, chi non ha mai visto l'aglio non saprebbe che cos'è.»
  - Prove: 1 **aperta** (file da scegliere, edizione e data da leggere); 2 sì (forma e significato, il nucleo); 3 sì; 4 sì.
- **Raccomandazione**: approvare l'idea e scegliere il file guardando la categoria.

#### Ferrarese — categoria D

- **Proposta**: un **mulino natante del Po** (il «mulin da Po» di Azzi 1857), in una fotografia con licenza libera. Candidato trovato: `File:Il mulino del Po.jpg`, **contenuto non verificato** — può essere la ricostruzione sul Po a Ro o un'immagine del film omonimo, che sarebbe protetta; da guardare, e da cercare nella categoria «Ro (Riva del Po)».
  - `chi`: «Un mulino che galleggia sul Po, ancorato alla riva: i mugnai lo chiamavano *mulin da Po*.»
  - `cosa`: «Per questo mulino il ferrarese aveva parole sue, come *bùrga*, la barca che lo regge.»
  - `riflessione`: «Senza quei mulini il detto "tirare l'acqua al proprio mulino" a Ferrara avrebbe avuto un'altra immagine.»
  - Prove: 1 **aperta**; 2 sì (una varietà ha parole per il suo mondo); 3 sì; 4 **attenzione**: *Il mulino del Po* di Bacchelli è nella storia della tappa 1-29 (`anno1-ferrara.md` §7.2): se l'immagine fosse legata al romanzo o al film, il premio si sovrapporrebbe.
- **Raccomandazione**: approvare il soggetto (un mulino natante fotografato, non il film) e scegliere il file guardandolo.

#### Latino — categoria F

- **Proposta**: l'**iscrizione di Duenos**, su un piccolo vaso trovato a Roma (VI secolo a.C., Berlino, Antikensammlung: dati **da riscontrare**). File esistenti: `File:Duenos.jpg`, `File:Duenos inscription.jpg` (categoria «Duenos Inscription»).
  - `chi`: «Un vasaio romano senza nome, circa 2500 anni fa: una delle scritte latine più antiche.»
  - `cosa`: «Sul vaso c'è la parola *duenos*, che più tardi diventerà *bonus*, buono.»
  - `riflessione`: «Senza questa scritta non vedremmo il latino prima che cambiasse suono: Quintiliano notava lo stesso, *duellum* diventato *bellum*.»
  - Prove: 1 **aperta**; 2 sì (alfabeto e suono che cambia; la riga su Quintiliano è riscontrata: *Institutio oratoria* 1.4.15, «ex duello bellum»; *duenos* → *bonus* è **da riscontrare** su una fonte); 3 sì; 4 sì.
  - Metà del premio F è la trascrizione del testo (`premi.md` §1): **da prendere da un'edizione** **[da fare]**.
- **Raccomandazione**: approvare.

#### Inglese — categoria E

- **Proposta**: Alexander Melville Bell, *Visible Speech*, la prima edizione dell'alfabeto che disegna la posizione della bocca per ogni suono. File esistente (scansione di archive.org): `File:Visible speech, the science of universal alphabets, - or Self-interpreting physiological letters, for the writing of all languages in one alphabet (IA visiblespeechsci00bell).pdf`; ci sono altre due scansioni e la categoria «Visible Speech».
  - `chi`: «Alexander Melville Bell, insegnante di dizione: un alfabeto per scrivere i suoni.» (data dell'edizione, 1867, **da riscontrare** sulla pagina)
  - `cosa`: «Ogni lettera disegna dove stanno lingua e labbra quando pronunci quel suono.»
  - `riflessione`: «Le lettere inglesi ingannano: Bell provò a scrivere i suoni come si fanno, non come si scrivono.»
  - Prove: 1 **aperta**; 2 sì (lettere e suoni non coincidono); 3 sì; 4 sì.
- **Raccomandazione**: approvare.

#### LIS — categoria K

- **Proposta**: **la prima pagina del quaderno dei segni** (`premi.md` §2.1). La pagina porta: il titolo del livello, la data, lo spazio per il segno (il gioco non lo disegna), la riga di descrizione che il livello fornisce — «un segno del video dell'articolo 2: una mano o due, dove, come si muove» — e la frase che il giocatore scrive.
  - `chi`: «Tu, il giorno in cui hai visto una lingua senza voce.»
  - `cosa`: «Il primo segno che hai descritto: la mano, il luogo, il movimento.»
  - `riflessione`: «Questa pagina non c'era prima di te: nessun'altra copia del gioco ce l'ha uguale.»
  - Prove: 1 sì (la categoria K non ha fonte esterna); 2 sì; 3 sì; 4 sì per costruzione.
- **Raccomandazione**: approvare. Resta aperta la **forma del segno** nel quaderno (`lingue.md` Q4).

#### Greco — categoria B

- **Proposta**: la **coppa della scuola di Duride**, una kylix attica a figure rosse con scene di scuola: un maestro tiene un rotolo con lettere scritte (Berlino, Antikensammlung; datazione e numero d'inventario **da riscontrare**). File esistente: `File:Douris ARV 431 48 athlete - school scenes (02).jpg` (categoria «Douris»).
  - `chi`: «Duride, pittore di vasi ad Atene, circa 2500 anni fa: una lezione dipinta su una coppa.»
  - `cosa`: «Un ragazzo davanti al maestro, che tiene un rotolo scritto con l'alfabeto greco.»
  - `riflessione`: «Senza coppe come questa non sapremmo come si imparava a leggere ad Atene.»
  - Prove: 1 **aperta**; 2 sì (l'alfabeto in uso, a scuola); 3 sì; 4 sì.
- **Raccomandazione**: approvare, dopo aver guardato che il file mostri davvero il rotolo scritto.

### 17.2 Le altre decisioni

| # | Che cosa decidere | Raccomandazione |
|---|---|---|
| 1 | **Il dialogo di Maurelio** (§5.2): sostituire «fui vescovo qui» con la versione che porta Voghenza e il Po | approvare la versione proposta; è contata e ha le fonti accanto |
| 2 | **Il rimando** che parla del commercio «da secoli» (§11) | tenerlo: è nella tabella delle tappe ed è il gancio della 1-2 |
| 3 | **Plinio nello slot 2** (A2, §12), con tre battute | approvare: è il personaggio citato da questa tappa, e torna con «gli starnuti» |
| 4 | **Il testo di `note_verifica` di P01** e la frase dell'etichetta D + M (§4) | approvare; il testo va poi nel sorgente dei personaggi, non nel file generato |
| 5 | **Il territorio del Po (P92)** come sfondo della scheda di contesto e non come personaggio che parla (§4) | approvare |
| 6 | **La soglia dei livelli linguistici**: 4 validi al gradino 3 con coerenza ≥ 0,7, pool di 20, come l'informatica (§14.0) | approvare come provvisoria, da tarare quando il primo livello linguistico è costruito |
| 7 | **I testi autentici incerti**: `EN` (*Sumer is icumen in*: testo da collazionare); `LIS` (file del video da individuare); `IT`, confronto (versi del 1135: lettura e autenticità discusse) | approvare le scelte; il gioco mostra il dubbio sul confronto italiano, e il testo inglese entra dopo la collazione |
| 8 | **Il mito di Fetonte una volta sola**, nel confronto §14.7; la curiosità latina (Ovidio) e quella greca non si usano, e il legame greco si corregge in «alcuni autori lo identificarono, Strabone no» | approvare |
| 9 | **La divergenza fra `tappe.json` e `anno1-mappa.md`** per i luoghi dell'anno 1 (§3.2) | decidere quale vale per le voci; per la 1-1 non cambia niente. Se vale la mappa, le voci delle tappe 1-2 – 1-30 vanno riviste |
| 10 | **La chicca dei marmi di Voghenza** (§13) | non metterla finché non si sa dove sono oggi i due marmi |
| 11 | **I sette colori delle frecce** (§3.3) | sceglierli una volta per tutte le tappe, con A6 verde, prima di costruire la seconda tappa |
| 12 | **La categoria del premio di informatica**: B al posto della D del file | approvare B per questo livello, o chiedere un'architettura |

---

## 18. Fonti usate in questo documento

**Fonti locali** (lette in questa versione; si citano per autore, anno e voce o capitolo):

| Opera | File | Per che cosa |
|---|---|---|
| Antonio Frizzi, *Memorie per la storia di Ferrara*, ed. 1847, vol. I | `fonti/inglese/bub_gb_pNAjUtlUY9kC.txt` | Maurelio: vite leggendarie, culto (1366, monete, 1419, 1463), Chronica parva, Voghenza; nota dell'editore su Manini |
| lo stesso, vol. II | `fonti/inglese/bub_gb_6IoKAAAAIAAJ.txt` | la Cattedrale del 1135; i versi volgari e la loro questione |
| Marc'Antonio Guarini, *Compendio historico… delle chiese… di Ferrara*, 1621 | `fonti/inglese/compendiohistori00guar.txt` | Voghenza (Vicohabentia), i vescovi, Rotari; San Giorgio traspadano; festa del 7 maggio; iscrizione di Cassio Celere |
| Giuseppe Antenore Scalabrini, *Memorie istoriche delle chiese di Ferrara*, 1773 | `fonti/latino/scalabrini-memorie-istoriche-chiese-ferrara-1773.txt` | Vittore vescovo di Voghenza; i marmi dell'ambone di Voghenza |
| *Statuta urbis Ferrariae*, 1567 | `fonti/latino/statuta-urbis-ferrariae-1567.txt` | la festa dei patroni Giorgio e Maurelio |
| Plinio il Vecchio, *Naturalis historia*, ed. Mayhoff | `fonti/latino/plinio-il-vecchio-naturalis-historia-mayhoff-vol5b-libri-33-37.txt`, `…-vol5-libri-31-37.txt`, `…-praef-1-5.txt` | 37.31-32, 37.43, 37.44; praefatio 17 e 21 |
| Quintiliano, *Institutio oratoria*, libro 1 | `fonti/latino/quintiliano-institutio-oratoria-1.txt` | 1.4.8, 1.4.15, 1.7.21 |
| Strabone, *Geografia*, ed. Meineke | `fonti/greco/strabone-geographica-meineke-vol3.txt` | V 1, 5 e V 1, 9 |
| Pellegrino Artusi, *La scienza in cucina*, 1891 | `fonti/italiano/artusi_la_scienza_in_cucina_etc.txt` | ricetta n. 104 |
| Cristoforo da Messisbugo, *Banchetti*, 1549 | `fonti/italiano/bub_gb_9yA8AAAAcAAJ.txt` | «Agliata» |
| Luigi Ferri, *Vocabolario ferrarese-italiano*, 1889 | `fonti/dialetto/vocabolarioferr00ferrgoog.txt` | i due detti, s.v. *Mulìn* e *Cunfòndar* |
| Carlo Azzi, *Vocabolario domestico ferrarese-italiano*, 1857 | `fonti/dialetto/vocabolariodome01azzigoog.txt` | «mulin da Po», «bùrga» |
| Lewis Lockwood, *La musica a Ferrara nel Rinascimento*, 1987 | `fonti/inglese/lockwood_1987_schede.md` (scheda, il libro non è nel repository) | Belriguardo, pp. 88 e 188, come riportato nella bozza `EN.json` |

**Dati del progetto**: `dati/videogioco-5-duchi-livelli.json`, `dati/videogioco-5-duchi-anno1-personaggi.json`, `dati/videogioco-5-duchi-facoltativi.json`, `dati/premi.json`, `dati/lingue/bozze_150/FE.json`, `dati/lingue/bozze_150/LA.json`, `dati/lingue/bozze_150/EN.json`, `dati/lingue/bozze_150/SI.json`, `dati/lingue/bozze_150/EL.json`, `dati/lingue/bozze_150/tappe.json`, `dati/lingue/cibi_per_tappa.json`, `dati/lingue/scelte_immagini_anno1.json`, `dati/lingue/personaggi_citati.json`, `dati/lingue/video_lis_disponibili.json`; del traduttore (`pietrofabbri/traduttore-ferrarese`): `varieta.json`, `regole_grammaticali.json`, `glossario.jsonl`, `proverbi.jsonl`.

**Pagine web aperte il 17/12/2026**: i risultati di ricerca su commons.wikimedia.org per i premi (solo i titoli dei file); la pagina dei *Wessex Parallel WebTexts* su Harley 978 (https://www.southampton.ac.uk/~wpwt/harl978/sumertrs.htm), di cui si è letto solo che la fonte è Harley 978, f. 11v; i metadati Commons di `File:Aglio di voghiera bulbi.jpg` (autore, licenza, data), letti con l'API prima che rispondesse 429.

---

## 19. Registro modifiche

- **v1.0 (17/12/2026)**: Riscrittura completa con il modello di livello (modello-di-livello.md v0.6), prima tappa riscritta e esempio per le altre 149. La specifica copre i sette livelli della tappa (informatica e le sei lingue) nell'ordine del flusso: scheda con processi di pensiero, modalità e riga «perché lo fai»; il luogo resta un solo pin (la Cattedrale) e il racconto diventa l'origine di Ferrara, il Po, Voghenza, San Giorgio, la Cattedrale, con le fonti locali lette (Frizzi 1847, Guarini 1621, Scalabrini 1773, Statuti 1567); scheda di contesto, incontro, carta, rimando, visioni con i due slot facoltativi (San Giorgio e la proposta di Plinio), chicche; per ciascuna lingua nucleo, testo autentico verificato o con il dubbio dichiarato, esempi, esercizi delle componenti 4-8, osservazione, confronto (latino e greco in un confronto solo sull'Eridano), oggetto, immagine, dieci domande del test di ingresso; sette premi proposti con le tre righe e le quattro prove; lista di controllo del §7 del modello e sezione delle decisioni per Pietro. Il prototipo non cambia; il §3 e la sua tabella restano compatibili con B9 e con il controllo 10. Il salto da v0.6 a v1.0 segna la prima versione scritta con il modello.

- **v0.6 (07/10/2026)**: §7: la regola delle risposte scritte segue la decisione del 07/10/2026 (testo libero ammesso, valutato dal docente).

- **v0.5 (07/10/2026)**: Il documento rimanda al modello di livello; l'implementazione è prototipo/index.html; nel §6 le posizioni e i campi delle visioni sono quelli della tabella del §3 e del codice, che il §6 contraddiceva (fase 2 della roadmap: allineamento al modello di livello).

- **v0.4 (04/10/2026)**: **gli sprite di questa piazza sono dichiarati, e prima non lo erano.**
  - undici file in `sorgenti/art/out/` descrivevano questa zona — la facciata, il cartello, la lapide, due statue, il protagonista in quattro fotogrammi, tre ritratti disegnati a mano — e nessun codice li caricava e nessun dato li nominava. Il controllo 2 di `art/verifica_immagini.py` li dichiarava file morti, e aveva ragione;
  - ora sono la tabella `SPRITE` di `sorgenti/ambienti_livelli.py` (§3.1): il posto è **riletto dalla tabella 3 di questo documento** e la misura è **misurata sul PNG**;
  - due controlli nuovi: il **B9** di `verifica_ambienti.py` riapre la tabella 3 e confronta posti e scala, e il **10** di `verifica_immagini.py` moltiplica i 39,8 m della facciata per i 12,8 px per metro della scala e pretende che il risultato sia proprio quei 509 px;
  - il vuoto `sprite_nessun_codice_li_produce` dichiara la cosa scomoda: nessun codice produce questi file.

- **v0.3 (30/09/2026)**:
  - zona ricostruita con la geometria reale (open data del Comune);
  - vista 3/4 e movimento fluido;
  - facciata della Cattedrale riconoscibile, ritratti di Borso e Maurelio;
  - punto della tappa spostato davanti al portale;
  - uscita verso la Loggia.

- **v0.2 (30/09/2026)**:
  - Borso diventa il personaggio giocante;
  - zona percorribile in stile Pokémon;
  - nuovo dialogo di Maurelio, che parla solo di sé;
  - pool per gradino (4 su 20) con 9 meccanismi diversi ed esempio animato;
  - pausa di autoregolazione;
  - visioni A1 e A2 costruite;
  - chicche: leoni, art. 9, facciata.
- **v0.1 (28/09/2026)**: prima specifica e implementazione nel prototipo.
