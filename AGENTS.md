# Istruzioni per chi lavora al progetto (persone e IA)

Questo file serve a chiunque riprenda il lavoro senza il contesto delle conversazioni in cui è nato, per esempio un'altra IA o un altro progetto di Claude. Va letto prima di modificare qualsiasi cosa. **Per riprendere il lavoro da una chat nuova**: lo stato, le decisioni che aspettano Pietro e i prossimi passi sono in `docs/videogioco-5-duchi-roadmap-documentazione.md` §7, aggiornato a ogni sessione; il repository GitHub (`main`) è sempre la versione corrente.

## 1. Che cos'è

«I cinque duchi» è un videogioco didattico per insegnare informatica in un liceo scientifico, opzione scienze applicate: 5 anni, 30 livelli per anno. Il committente e autore è **Pietro Fabbri**, docente di informatica (classe di concorso A041) a Ferrara. Parti dal `README.md` per il quadro generale e l'elenco dei documenti.

## 2. Fonte di verità e ordine di lettura

1. `docs/` è la **fonte di verità**. `dati/` contiene gli stessi contenuti in forma leggibile dai programmi. `prototipo/` si genera da `sorgenti/`.
2. Ordine di lettura: `README.md` → `docs/videogioco-5-duchi-gioco.md` → `docs/videogioco-5-duchi-esercizi.md` → il documento del tema su cui lavori. Per gli anni 2, 3, 4 e 5, leggi prima la sezione §0 e le questioni aperte del documento dell'anno: contengono decisioni prese e limiti che non si possono dare per scontati. **Prima di assegnare un luogo a una tappa, leggi `docs/videogioco-5-duchi-luoghi.md`**: è trasversale e vale per tutti e cinque gli anni. **Prima di scrivere un livello linguistico, leggi `docs/videogioco-5-duchi-lingue.md`**: è trasversale, vale per tutti e cinque gli anni, e contiene i 900 titoli con la loro provenienza. **Prima di scegliere un'immagine per un oggetto o per un testo autentico, leggi `docs/videogioco-5-duchi-lingue-immagini.md`**: contiene la regola delle quattro categorie, le etichette, la misura 96×72 e i sette controlli.
3. Se due documenti si contraddicono, vale quello con la data più recente. Conviene segnalare la contraddizione a Pietro.
4. **Ogni documento dichiara il suo tipo** (`tipo:` nell'intestazione, §4). Per sapere che cosa è deciso si leggono i documenti `normativo`; il **come ci si è arrivati** è nello storico (`docs/videogioco-5-duchi-storico.md`) e non serve per lavorare; il lavoro in corso è nel `piano` (`docs/videogioco-5-duchi-roadmap-documentazione.md`).
5. **Le regole di metodo** — come si scrivono i numeri, come si fanno i controlli, come si versionano i documenti — sono in `docs/videogioco-5-duchi-metodo.md`. Vanno lette prima di toccare un dato o un verificatore.

## 3. Decisioni di Pietro e regole per tema (non cambiarle senza chiedere)

Il §3.1 contiene le **decisioni di Pietro**, cioè le scelte di progetto: non si cambiano senza chiedere. Il §3.2 contiene le **regole per tema**, cioè come si lavora ai dati di ciascun tema: discendono dalle decisioni e dal metodo (`metodo.md`), e ognuna rimanda al documento che la spiega. **Lo stato delle questioni aperte non è scritto qui**: è nell'audit (`docs/videogioco-5-duchi-audit.md`), che è l'unico posto dove si aggiorna.

### 3.1 Decisioni di Pietro

**Struttura**
- **30 livelli per anno**, in sequenza. Ogni livello ha una **soglia minima** per passare al successivo e **due approfondimenti facoltativi**, che non sono mai propedeutici a nulla.
- **Nessuna competenza in ingresso presupposta.** Ciò che non è informatica ma serve, il gioco lo costruisce.
- **Una sola modalità di gioco.** Si gioca sempre, anche a casa, e occasionalmente in classe.
- **Il modello di livello** — le parti di un livello, la bottega in quattro gradini con pool di 20, la soglia di 4 esercizi validi all'ultimo gradino — è in `docs/videogioco-5-duchi-modello-di-livello.md`. Le regole segnate lì come **provvisorie** aspettano una decisione (§9 di quel documento).
- **Una tappa contiene sette livelli**: quello di informatica e uno per ciascuna delle sei lingue, ognuno con la sua soglia, e il ragazzo li fa tutti (07/10/2026, `lingue.md` Q1).
- **La tappa è un ambiente con sette ingressi**, segnati da frecce di sette colori, in ordine libero, accanto a chicche interattive brevi che intrattengono e portano uno stimolo culturale. **La tappa successiva si apre con la soglia di informatica**; il livello *n* di una lingua richiede tutti i premi precedenti di quella lingua, e si può tornare indietro con un espediente narrativo per anno (07/10/2026, `lingue.md` Q10–Q11, `modello-di-livello.md` §2).
- **Ogni livello dice al giocatore perché lo fa.** Ogni livello dichiara uno o due **processi di pensiero**, nominati al giocatore e verificati al gradino 3, e una **modalità**: in ogni anno, per ciascuno dei sette ambiti, **5 livelli su 30 sono a coppie o in piccolo gruppo**, anche in informatica; il compagno può essere a distanza (07/10/2026, `modello-di-livello.md` §9 Q6).
- **Le prove di corte sono abolite** (07/10/2026): i 15 livelli diventano normali e vanno riscritti con un argomento proprio. Restano le **tappe a mani nude** alle x-15 e x-30, come sfida dentro la tappa (`modello-di-livello.md` §6, §9 Q8).
- **Le lingue** (07/10/2026): la LIS usa solo materiali online, e la comunità sorda si coinvolge dopo l'anno 1; il greco moderno ha al più un accenno, e il greco punta su etimologia, radici, indoeuropeo, cultura e filosofia; chi non sa l'italiano parte, dopo che l'anno 1 sarà costruito, da un modulo d'ingresso più semplice con **Niccolò III**, prima di Borso; il ferrarese lo raccoglie il progetto da fonti pubblicate e lo rivede Pietro; un **testo autentico** esiste fuori dal gioco con la sua fonte, non è mai scritto dal progetto, e si usa con un'azione, non si legge e basta (`lingue.md` Q2–Q8).
- **Il file di consegna è un `.txt` con firma**, e il gioco è **un prodotto a sé**, con i requisiti della piattaforma gamificata come caso particolare (07/10/2026, `meccaniche.md` §3).
- **Le Nuove Indicazioni nazionali 2026 si acquisiscono** e il curricolo si riallinea a loro (07/10/2026, `curricolo.md` §7).
- **Le domande si esplorano livello per livello** (07/10/2026): ora si decide l'ossatura, cioè ciò che si può decidere senza condizionare il resto; i dettagli dei contenuti si decidono quando si scrive il livello.
- **La carta del personaggio e il premio restano tutti e due** (07/10/2026): la carta è il personaggio e regge il ripasso, il premio è l'oggetto del livello. **Il ripasso a distanza (Leitner) è obbligatorio** e fa parte della soglia; i test di ingresso restano facoltativi.
- **Le risposte in testo libero sono ammesse** (07/10/2026): il gioco non le valuta, le mette nel file di consegna e le valuta il docente. Per la soglia contano solo risposte che il gioco corregge da solo; codice, formule e comandi si verificano eseguendoli.

**Anno 1**
- Un **percorso unico**: 30 tappe contigue dentro le mura di Ferrara, non cronologiche. Ogni personaggio rimanda al successivo solo dopo la soglia.
- **I facoltativi sono "visioni di Borso"**: consecutive, senza nuovi punti sulla mappa, in tono seppia.
- **Borso d'Este è il personaggio giocante.** Gli altri personaggi parlano **solo di sé e della propria epoca**, mai di Borso.
- **Zone percorribili** in vista dall'alto 3/4, stile GBA, con la geometria reale della città. Le zone non si sovrappongono: sono celle di Voronoi entro 150 m.

**Anno 2** (decisioni del 01/10/2026, vedi `anno2-penisola.md` §0.1)
- **Ercole I è il personaggio giocante**, come Borso nell'anno 1.
- **Carta d'Italia a strati**: la pianta della penisola in orizzontale, una colonna di 12 strati in verticale. Ogni tappa è un **pin** letto a una certa profondità. I personaggi che agiscono fuori dalla penisola entrano da una **porta** (la notizia che arriva a Ferrara).
- **30 personaggi obbligatori**, uno per livello; gli altri sono facoltativi o di atlante.
- **Nessun vincolo di monotonia degli strati**: il percorso scende e risale, perché l'ordine dei livelli è degli argomenti, non degli anni.

**Anno 3** (decisioni del 01/10/2026, vedi `anno3-europa.md` §0.1)
- **Dal terzo anno il duca non è il personaggio giocante ma la guida.** Chi gioca attraversa; il duca commenta e non viaggia mai. La regola «il duca è il personaggio giocante» vale per gli anni 1 e 2, non per il 3.
- **La corte di Ferrara è l'unico luogo percorribile.** Ogni tappa è una **risorsa che arriva** sulla tavola (ambasciatore, volume, opera, orefice, musica, carta geografica, mestiere). Le risorse di fuori entrano da una **porta**.
- **Carta d'Europa a strati**, con 15 strati. Alfonso **non sa** ciò che arriva dalle epoche che non ha vissuto, e il gioco lo dichiara.
- **Le 30 tappe coprono tutta l'Europa, da Atene a Torino.** Il Novecento entra con una sostituzione — la 3-28 passa da Turing a **Levi**, con Turing facoltativa forte — e con un **atlante di tredici voci** (decisione del 02/10/2026, `anno3-europa.md` §13 Q1).
- **Il decreto di espulsione degli ebrei del 1510** entra nel gioco con la fonte, confrontando tre voci (vedi `anno3-europa.md` §5, «3.10 bis»). **Non usarlo finché la verifica V1 non è fatta.**

**Anno 4** (vedi `anno4-mondo.md` §0.2–§3.5)
- **L'archivio della corte è l'unico luogo percorribile**, come la corte nell'anno 3. Ogni tappa è **un documento che entra** e che il giocatore **cataloga**: tavoletta, papiro, iscrizione, registro, lettera, diagramma. L'unità di gioco non è la risorsa, è il documento.
- **Il giocatore costruisce un registro**: ogni tappa deposita una riga con i campi `id`, `titolo`, `autore`, `data`, `luogo`, `strato`, `porta`, `tradotto_da`, `manca`, `attendibilita`. I campi `tradotto_da` e `manca` sono l'innovazione dell'anno. Alla tappa 4-30 il registro si stampa e **una riga resta vuota**.
- **Il pianeta a strati** con 16 strati `S60`–`S75`, in **scala logaritmica dichiarata**. Un solo strato è vuoto per costruzione: `S60`, prima delle città, perché non ci sono documenti. `S66`, l'India antica, ha la tappa 4-16 con **Ashoka** dal 02/10/2026 (`anno4-mondo.md` §0.4).
- **Le sette porte** dell'archivio (`PT-SCR`, `PT-ORR`, `PT-CRR`, `PT-MAR`, `PT-REG`, `PT-LAB`, `PT-VOC`) dicono **come** è arrivato ogni documento. `PT-VOC` non si apre mai prima della fine.
- **Ercole II non viaggia e non sa**: commenta il documento, e la sua domanda è «a chi serve?». Non spiega mai la tappa.
- **I ritorni sono una risorsa** (decisione del 07/10/2026): una persona già obbligatoria in un anno precedente può tornare obbligatoria, come Leonardo (2-8 e 3-13), e il gioco fa riferimento agli anni passati nella storia e negli argomenti. La vecchia regola più stretta dell'anno 4 (`anno4-mondo.md` §6.4) resta come preferenza.
- **Il presente entra come facoltative forti**: Berners-Lee alla 4-11 e Malala alla 4-29 (decisione del 02/10/2026, `anno4-mondo.md` §13 Q2).

**Anno 5** (decisioni del 01/10/2026, vedi `anno5-mondo.md` §0.2–§3.6)
- **Il quinto duca è Alfonso II d'Este, e il luogo è un cantiere**: la sala da progetto degli ingegneri ducali davanti alla pianta dell'**Addizione Erculea** (1592). È l'unico luogo percorribile dell'anno.
- **Il principio zero cambia oggetto**: non è il mondo a non esistere, è **il tempo**. Nessuno dei trenta personaggi sapeva che cosa sarebbe successo dopo, e il gioco, che sa, **non può dirlo**.
- **Ogni tappa è un numero, e il numero è sbagliato.** Regola non negoziabile: **nessun numero può essere mostrato senza il suo errore accanto**, e la domanda non è quanto hai indovinato ma **da quanto ti sei sbagliato e da che cosa dipende**.
- **Il tempo è la mappa**: sedici strati `S80`–`S95`, di cui **sei sono vuoti** (`S90`–`S95`, dal 2026 in poi) e restano **fasce bianche** per tutta la partita.
- **Le sette porte** sono `PT-LAB`, `PT-PAP`, `PT-MAT`, `PT-CAB`, `PT-CIT`, `PT-URB` e **`PT-FUT`, che non porta niente** e si apre solo alla tappa 5-30.
- **Il deliverable è la carta delle stime**: trenta righe con `livello`, `metodo`, `valore`, `errore`, `distanza`, `ipotesi`, `incertezza`, `porta`, `attendibilita`, `firma` — **più** le sei previsioni con la data.
- **Alfonso II non vede la fine del proprio progetto**: muore nel 1597 e nel 1598 il ducato passa al papato. È la prima volta nel gioco che la guida non attraversa la propria storia.
- **Sei persone viventi su trenta** (Fei-Fei Li, LeCun, Buolamwini, Hinton, Gebru, Hassabis): solo emblema, scheda `in formazione`, **nessuna affermazione di correttezza**.
- **Nessuna frase che contenga il futuro come dato**: non «l'IA sostituirà molti lavori» ma «dal 2015 esistono sistemi che scrivono testi».
- **Personaggi** `Q301`…`Q330`. Codici definitivi fino a nuova indicazione.

### 3.2 Regole per tema

**Regola dei luoghi** (trasversale, vedi `luoghi.md`, valida dal 01/10/2026)
- **Ogni associazione fra una persona e un luogo dichiara un tipo di legame**: `B` biografico (nato, vissuto, morto lì), `A` dell'azione (lì è successo qualcosa di decisivo), `S` simbolico (il luogo fa capire l'eredità), `I` interpretativo (solo per i luoghi che **non esistono**), `C` di crescita (cresciuto lì, non nato).
- **La prova da superare**: la frase «questa persona è legata a questo luogo» deve essere vera **senza metafore**. Se devo ricorrere a «gli ricorda», «evoca», «è il simbolo», il legame non passa.
- **Il criterio è l'eliminazione, non l'inclusione**: se un altro luogo funzionerebbe uguale, non è un luogo. «Meglio 60 associazioni solidissime che 150 ottenute per analogia».
- **Un solo pin per tappa**, in tutti e cinque gli anni. Le associazioni multiple finiscono in `altri_luoghi`.
- **I luoghi fantastici non hanno coordinate** (Paradiso terrestre, Luna, castello di Atlante, isola di Alcina, regno di Logistilla, valle del Senno): vanno disegnati a mano sulla carta del gioco, con un segno dedicato, e **il gioco dichiara che non sono reali**. È l'unica eccezione alla regola dei pin.
- Un toponimo inesistente non entra nel catalogo finché non esiste come luogo reale.
- **Una tappa che il registro non può verificare ha un'ipotesi, e l'ipotesi dichiara di che grado è** (`luoghi.md` §4.8, `dati/ipotesi_luoghi.json`): `documentata` (il punto è un indirizzo), `argomentata` (il luogo esiste ma *quella* è stata scelta dal progetto, e vale **N metri dichiarati**), `immaginata` (**non c'è un luogo**: nessuna coordinata, e il gioco lo dice al ragazzo). Ogni record porta la `fonte` da cui viene il punto e la `frase` che il gioco mostra. Le ipotesi stanno **accanto** al registro, non dentro: dentro, `verifica_pin.py` cercherebbe un Paese per un nome che è due luoghi («Bombay e Delhi»).
- **Un nome doppio «A e B» è una strada**: A è la partenza, B è l'arrivo, **il pin è l'arrivo** e il tratto fra i due ha due punti reali. Una parte che **non è un luogo** («la Ionia», «il regno», «Spagna») non ha strato e resta a parole.

- **Nessuna stanza ha un disegno proprio** (`furioso.md` §4.12): la stanza del filone prende il **pin reale e verificato** del personaggio e ne cambia solo l'etichetta. Non illustrare le stanze e non disegnare una carta per esse.

**L'inventario** (trasversale, vedi `inventario.md`, del 03/10/2026)
- **Gli elementi con cui si gioca sono un elenco chiuso di nove**: la voce, l'oggetto di interazione, il pin e la strada, il test di ingresso, il richiamo all'origine, il premio, la fascia, la carta del personaggio, le visioni (`inventario.md` §1). Ognuno dichiara **che cosa dà in cambio** e **se è facoltativo**: se un nuovo elemento non ha le due cose, non entra.
- **Cinque su nove sono facoltativi**, e non è generosità: sono i cinque che il progetto può rendere opzionali senza che il livello perda il nucleo.
- **Un premio per livello, e va nella salvadanaio**: la salvadanaio contiene i premi, **non le loro immagini**, e i cinque registri personali devono essere **rileggibili dal gioco** (un registro che il gioco non sa rileggere si perde alla prima reinstallazione).
- **Ogni premio porta tre righe** — `chi`, `cosa`, `riflessione` — e la terza è una **prova, non una formula**: «se non ci fosse stato lui oggi non potremmo…» è la forma, e vale solo per i premi che sono persone. Se la riflessione si può scrivere senza pensarci, il premio è decorativo e non entra.
- **La lingua dei segni ha una categoria tutta sua, la K**: la scheda che il giocatore ha prodotto. Non esistono centocinquanta figure sorde storiche documentabili, e comunque **il gioco non sa disegnare la propria lingua dei segni**: è il più grande limite che ha, ed è dichiarato.
- **Nessun elemento promette un vantaggio futuro**: l'unica riga in cui il gioco non dà niente è quella della fascia, ed è l'unica in cui il giocatore scrive.

**La sequenza delle tappe** (trasversale, vedi `sequenza.md`, del 03/10/2026)
- **Le tabelle della sequenza non si scrivono a mano**: le genera `sorgenti/sequenza_tappe.py` leggendo le tabelle delle trenta tappe dei documenti d'anno. Se il generatore non le aggiorna, la tabella mente senza che nessuno se ne accorga.
- **Una tappa ha un solo luogo, e le due fonti devono dirlo insieme**: il registro dei luoghi e il documento d'anno. Se non coincidono, la divergenza si scrive in `dati/sequenza_tappe.json` con la sua dichiarazione, e la verifica **S7** la segnala se manca. È nato dalla **4-16** (il registro portava ancora il luogo di Ibn Khaldun dopo che il documento era passato ad Ashoka) e dalla **3-28** (Torino nel documento, Manchester nel registro). **Entrambe sono chiuse dal 03/10/2026**: la divergenza fra registro e documento è **zero**, e `DICHIARATE` in `sequenza_tappe.py` è vuota e dichiarata.
- **Le colonne si leggono per intestazione, non per numero**: il quarto anno ha due colonne in più della seconda e della terza, e un parser che conta le barre mette i nomi nelle colonne sbagliate senza accorgersene.
- **Le facoltative stanno fuori dalla sequenza**: sono facoltative per definizione, e una sequenza che le include mente sul percorso che il giocatore fa.

**I premi** (trasversale, vedi `premi.md`, del 03/10/2026)
- **Un premio è un oggetto vero che il ragazzo guarda e che gli dice che cosa sa adesso**: non una medaglia, non un punto, non una promessa. Le **undici categorie** sono un elenco **chiuso**: una dodicesima non si aggiunge quando manca un premio, si usa una delle undici o si dichiara il vuoto.
- **Quattro prove, e tutte e quattro**: esiste e si può vedere (licenza libera, etichetta, autore, data); **insegna il livello** (senza questa è una decorazione); **non è già nella storia** (il premio è la scoperta, non il ripasso); **non è un duplicato** (due premi uguali sono uno solo).
- **Non entra mai un'opera generata**, per la stessa ragione che non entrano le immagini degli oggetti (`lingue-immagini.md` §1): un premio inventato insegna che esistono opere che non esistono.
- **L'informatica ha un premio per tappa come le altre discipline**: centocinquanta, che portano il catalogo a **1050** (`premi.md` §4.0). La richiesta del 03/10 diceva «tranne informatica» ed è stata superata il **04/10/2026**: i centocinquanta livelli informatici hanno un premio come gli altri, e la riga non è più l'eccezione. §2.2 resta dichiarata *senza* premio solo per la **sfida a mani nude**, dove il premio è la prestazione.
- **Le immagini degli oggetti si scelgono guardando, e chi guarda non sono io**: `sorgenti/lingue/fogli_oggetti.py` produce i fogli di controllo, `giudizi_oggetti.py` registra i giudizi e **rifiuta** tutto ciò che non regge — etichetta fra le nove, categoria fra le quattro, file fra i candidati guardati, **motivo di almeno 25 caratteri**. Un motivo più corto è un campo compilato a macchetta. I **50 MB** dei fogli e i **35 MB** della cache non sono nel ramo e si rigenerano con un comando dai due JSON, che sono nel ramo.
- **La lingua dei segni ha la categoria K**, la scheda che il giocatore produce (`premi.md` §2.1): centocinquanta figure sorde storiche non esistono, e la prova 4 le avrebbe contate come duplicati. Resta aperta `lingue.md` Q4 — **la forma del segno nel quaderno**, che il gioco non può disegnare.

**Modello pedagogico** (trasversale, vedi `pedagogia.md` e `ripassi.md`, del 03/10/2026)
- **Regola d'ingresso**: una pratica entra nel gioco **solo se conserva il principio e resta ciò che è**. Il modello è stato scritto per una classe; gli strumenti d'aula (contatore meccanico, scatola per exit ticket, minuto da 50, protocollo di silenzio, feedback a dita e post-it, formazioni del banco) **non entrano**, e la ragione di ognuna è in `pedagogia.md` §5.
- **Trasparenza radicale**: nessuna pratica che il giocatore non possa spiegare. Un meccanismo di gratificazione non entra senza che il giocatore ne legga la funzione accanto a quello che fa. Il progetto ha già la regola nella sua forma più forte: **un vuoto si dichiara, non si riempie** (i tre gradi di `ipotesi_luoghi.json`, le nove etichette delle immagini, i tipi di legame dei luoghi).
- **Vantaggio tangibile, non promesso**: ogni esercizio lascia subito qualcosa di vero. È la ragione per cui i **test di ingresso** danno un elenco di dieci nomi con l'origine di ciascuno e non un punteggio (`ripassi.md` R4).
- **Infrastruttura minima**: una pagina HTML unica, offline, senza account, senza server, senza installare niente. Nessuna dipendenza da piattaforme o servizi che possano cambiare.
- **Formato individuale o comunitario**: ogni livello deve dichiarare come si gioca, e **la scelta segue l'obiettivo, non la preferenza**. Oggi non esiste nessun campo che lo dichiari: è una voce nuova (`Modalità`) ancora da scrivere (`pedagogia.md` §1.4).
- **Nessuna impotenza appresa**: nessun livello in cui la macchina risolve e lo studente guarda. **Il gioco non usa l'IA per prodursi** — niente immagini generate, niente testi inventati — e nell'anno 5 l'IA è contenuto, non strumento. **Eccezione per i film** (Vittoria, 26/12/2026): le voci sono sintetiche, una diversa per personaggio, e il gioco lo dichiara nei crediti.
- **Contagio, non risentimento**: nessuna micro-regola del gioco serve a gestire il risentimento verso chi sbaglia, e nessun meccanismo permette a un comportamento di propagarsi agli altri. Nel gioco si traduce in una cosa sola: **nessun confronto pubblico** — nessuna classifica, nessun punteggio esposto, file di consegna personale. L'escalation a basso profilo e il silenzio senza reazione visibile restano protocolli di classe e il gioco non li sostituisce.
- **La sfida a mani nude** è **una tappa ogni quindici livelli**, due volte per anno: `1-15`, `1-30`, `2-15`, `2-30`, `3-15`, `3-30`, `4-15`, `4-30`, `5-15`, `5-30`. Se si interrompe, **si riparte senza penalità aggiuntiva e senza reazione visibile**, come nei test di ingresso.

**Mappe e dati geografici** (trasversale, vedi `mappe.md`)
- **Il fondo geografico degli anni 2, 3 e 4 è in `dati/mappe/`**: **25 file**, 19 tolti da Natural Earth (pubblico dominio) in tre scale — 110m mondo, 50m Europa, 10m penisola — più `mondo_admin1.json`, i tre `*_altitudine.json` e i due `rilievo_*.json`; il conto è **calcolato** in `dati/mappe_manifest.json` e verificato da `python3 sorgenti/gis/verifica_inventario_mappe.py`, che confronta il numero che ne fa con quello che i documenti riportano. Il file delle **unità amministrative di primo livello del mondo** è `mondo_admin1.json` (50 unità, che coprono **54 pin su 54**; costruito il 03/10/2026, la scelta è punto-in-poligono sul pin e la semplificazione scende da sola finché l'anello contiene ancora il proprio pin); il suo conto di copertura è `dati/mondo_admin1_copertura.json`, che sta in **`dati/` e non in `dati/mappe/`**.
- **Ogni file di `dati/mappe/` dichiara da dove viene, in `dati/mappe_manifest.json`** (v1, 04/10/2026): fonte, produttore, scala, geometrie, punti e byte, con i conti **calcolati** sui file veri. Il manifest sta in `dati/` e non in `dati/mappe/`, come `altitudine_manifest.json`. Rigenera con `python3 sorgenti/gis/mappe_manifest.py` e verifica con `python3 sorgenti/gis/verifica_inventario_mappe.py` (I1–I8): il conto è **25 file, 1,52 MB**, e i documenti che riportano il numero o il peso devono dirlo. Un file che non trova la sua fonte nella lista del generatore **non è di Natural Earth per default**: è di provenienza ignota, e va detto. È successo il 04/10: quattro documenti avevano dato quattro numeri diversi (19, 21, 23, 25) e nessuno li confrontava, perché nessun file diceva da dove viene.
- **I file di `dati/mappe/` NON sono JSON valido.** Sono in un formato a delta con quantizzazione, e si leggono **solo** con `sorgenti/gis/mappe_lettore.py`, che restituisce coordinate in gradi decimali. Non usare `json.load` su questi file.
- **I pin degli anni dal secondo in poi sono verificati** (02/10/2026, `sorgenti/gis/verifica_pin.py`, otto controlli): il pin deve cadere nel Paese e nell'unità amministrativa che il documento dichiara. I 90 degli anni 2-4 sono **slot di pin**, uno per tappa; su tutti e cinque gli anni sono 120 slot e 71 con coordinate. **Prima di aggiungere o cambiare un pin, rilancia il verificatore** (`--anno N` per un anno, `--tutti` per tutti): ha trovato due coordinate sbagliate che erano dichiarate `verificata` (Baghdad, Karakorum), perché risolvevano il titolo e non il luogo. **L'anno 1 ha cinque controlli suoi** dal 03/10/2026 (`sorgenti/gis/verifica_anno1.py`, **A1-A5**, `mappe.md` §8ter): per una città dentro le mure gli otto controlli qui sarebbero *falsi*, perché la domanda che conta è «è dentro o fuori dal muro?». Il perimetro viene da `dati/ferrara_fondo.json` (OSM `barrier=city_wall`), non da Natural Earth, che non ha il muro di Ferrara. **A4 è quello che vale**: nessun altro anno può averlo, perché fra due tappe si può passare fuori e rientrare. Rilancia `python3 sorgenti/gis/verifica_anno1.py` dopo aver toccato una coordinata dell'anno 1.
- **Le altezze degli edifici non sono un dato disponibile**: misurate nel 24% dei casi a Milano e nel 3% a Roma. Ogni edificio che ne usa una deve dichiarare la fonte (`lidar`, `osm`, `stimata`), come fanno i campi `attendibilita` e `manca` del registro dell'anno 4.
- **OpenStreetMap è autorizzato dal 02/10/2026** (`mappe.md` §10 Q1, risolta): entra, i dati derivati viaggiano con ODbL e l'attribuzione «© OpenStreetMap contributors». **Non scaricare dati OSM per gli edifici senza dichiarare edificio per edificio da dove viene la sagoma e da dove viene l'altezza.**
- Per rifare le mappe: `scarica_ne.py`, poi `mappe_formato.py`, poi **sempre** `verifica_mappe_numeriche.py`: dà 57 controlli e ne ha già trovati cinque difetti invisibili a occhio. E poi **sempre** `verifica_pin.py` per i pin degli anni dal secondo in poi: otto controlli, `--tutti` per tutti e cinque gli anni.
- **Per rimisurare quota e pendenza** usa `rilievo.py`; se Pillow non è installato, `rilievo_senza_pil.py` fa lo stesso con `zlib` e dà gli stessi numeri.

**Luoghi e sagome** (trasversale, vedi `luoghi-edifici.md`)
- **Ogni luogo ha un `tipo`** fra sette, e il tipo decide come si disegna: `citta`, `citta_antica`, `edificio`, `area`, `percorso`, `situazione`, `porta`. **`situazione` e `porta` non hanno coordinate e non si disegnano**: nel quinto anno la casella «Luogo (pin)» contiene una situazione (tappe 5-18, 5-22, 5-24…), e le porte `PT-*` sono uscite dal nodo, non strade.
- **Ogni scheda dichiara lo stato della coordinata** (`verificata`, `non_e_un_luogo`, `da_geocodificare_wfs`, `da_geocodificare_a_mano`) e **l'articolo a cui il nome ha risolto**. Nessuna coordinata manca in silenzio: un vuoto non dichiarato è una bugia.
- **Il dettaglio di un luogo ha sei campi**: `impianto`, `materiali`, `edifici`, `cronologia`, `terreno`, `vuoto`. Il campo `cronologia` non è decorativo: una tappa nel 1450 non può usare la piazza di oggi. Il campo `vuoto` dice **che cosa non si sa**, e va riempito come gli altri.
- **Un campo vuoto non si stima.** Le dimensioni in metri di una piazza, se la fonte non le dà, restano vuote. Il default tipologico lo sceglie il motore e lo dichiara.
- Il file dei luoghi si **rigenera** con `python3 sorgenti/luoghi/estrai_luoghi.py` e poi `classifica.py`: non si scrive a mano, perché un inventario scritto a parte diverge dai documenti, e un inventario che diverge è falso. **La tabella delle colonne va riletta** quando un documento cambia: nel 4º anno la colonna si chiama `Pin` e non `Luogo (pin)`, e la prima versione leggeva la colonna sbagliata trovandosi trenta nomi di persone al posto di trenta luoghi.
- **Il rilievo si misura, non si stima**: `sorgenti/gis/rilievo.py`, confrontato con le altitudini di riferimento di Wikidata su 32 punti, errore medio 32,9 m (`luoghi-edifici.md` §4; il numero di prima, 12,6 m su 14 punti, non era verificabile). Non usare `lon mod 16` per il pixel dentro un tassello: è l'indice di un tassello, non di un pixel (256 pixel, non 16).
- **Le sagome degli edifici vengono da OSM**, dichiarando la provenienza edificio per edificio (`luoghi-edifici.md` §2); il codice del gioco non è obbligato a licenza libera, i dati derivati sì.

**L'*Orlando furioso* nel quinto anno** (vedi `furioso.md`)
- **Il testo è l'edizione 1928** della Biblioteca BEIC, trascritta su Wikisource, **in pubblico dominio**, e si scarica con `python3 sorgenti/furioso/scarica_wikisource.py`. Non usare Project Gutenberg (solo 16 canti), né Liber Liber (non estraibile), né Internet Archive (OCR rovinato). Le tre scelte e i loro motivi sono nel documento, §1.1.
- **Il testo vive nella zona `Pagina:`**, non nelle pagine dei canti: `prop=extracts` su `Orlando furioso (1928)/Canto N` restituisce **zero caratteri** senza alcun errore. Si scarica `Pagina:<volume>/<n>` con `prop=revisions&rvslots=main`, in lotti da cinquanta.
- **Una citazione del *Furioso* non si scrive a memoria.** I versi si prendono dall'indice e si scrivono in `dati/furioso/citazioni.json` con `costruisci_citazioni.py`; si verificano con `verifica_citazioni.py`. Il verso si individua con un **frammento distintivo**, mai con un numero di riga: la *rima extranea* (metà delle ottave ne ha sette versi, non otto) sposta tutti i numeri, e i numeri di riga sbagliavano 53 versi.
- **Un buco dichiarato non si rimappa in silenzio.** Le 44 ottave assenti e i 44 numeri ripetuti dal trascrittore restano buchi: chi tiene l'indice tiene anche l'elenco dei numeri di cui non è sicuro. Un numero spostato di uno in un canto intero non si vede.
- **Il pin e la stanza sono due cose diverse** (regola dei due strati, **ratificata** il 02/10/2026, `furioso.md` §2.2): il **pin** — il luogo dove il gioco si **ferma** — resta il luogo reale e verificato del personaggio e va sulla mappa; la **stanza** è quella del filone e può non esistere (`I`) o non essere un luogo (`N`). Una stanza di tipo `I` o `N` **con** coordinate è un errore, ed è controllato (`verifica_citazioni.py`, verifica **F14**). `dati/luoghi_gioco.json` porta il blocco `tappe`: trenta record con `pin` e `stanza`, generato da `costruisci_citazioni.py --luoghi` e controllato dalla verifica **F15**.
- **Una tappa, una ottava**: nessuna citazione può riprendere l'ottava di un'altra tappa, e nessuna può cadere su un'ottava con un difetto di trascrizione. Lo controlla lo script, non l'occhio.
- **Il legame `I` si sceglie sul luogo, non sul tono.** `I` significa «questo luogo non esiste»: se il luogo esiste, il legame è `A` o `S`, per quanto fantastica sia la citazione. I quattro luoghi ammessi come inesistenti sono dichiarati in `citazioni.json` (`luoghi_inesistenti`), e `verifica_citazioni.py` vieta qualsiasi altro `I`.
- **Esiste anche il tipo `N`, il non luogo** (dal 02/10/2026): non è un luogo che non esiste, è una cosa che non è un luogo — una condizione che si attraversa, come «l'aria sopra la foresta». Gli elenchi `luoghi_inesistenti` e `non_luoghi` devono restare **disgiunti**, ed è controllato.
- **Una facoltativa è una persona o un luogo con cui il giocatore interagisce**, e va pensata per la parte informatica della tappa che la apre. Il suo codice è quello della tappa più la lettera `F` (`5-22F`), e una facoltativa **può portare il protagonista fuori dal continente purché lo dichiari**. Codice e apertura sono controllati.
- **L'Africa del *Furioso*** è il tema più serio del quinto anno e va trattato con la regola di `luoghi.md` §6.1, **riscritta il 02/10/2026 sulla parola del testo**: il poema chiama «i Mori» il nemico e usa «barbari» solo come voce di un personaggio; «Africa» è una terra, non un nome di popolo. Il gioco non deve insegnare nient'altro su quelle righe, e non deve mai usare quelle parole come etichetta di un popolo reale.

**Immagini dei personaggi** (trasversale, vedi `ritratti.md`)
- **Due immagini, non una**: **ritratto autentico** se esiste un'immagine con licenza libera che ritrae davvero la persona; altrimenti **emblema**, che dichiara **perché** la persona non ha un volto qui. Nessuna terza via e nessun volto generato. **Vale per le schede 48×54**; per le figure in tre dimensioni del gioco e dei film vedi §5.
- **L'emblema è disegnato, e la regola del 4 ottobre 2026 è che non sia anonimo** (`ritratti.md` §3ter): porta il **segno geometrico della famiglia** del motivo — le sette famiglie sono classificate dalla frase, non scritte a mano, e il catalogo porta `emblema_famiglia` e `emblema_famiglia_da` — le **iniziali** della persona, e una firma di cinque caselle che serve solo a rendere i file distinti. I colori vengono dalla tavolozza, mai da un esadecimale nel codice. `sorgenti/art/emblema.py` non usa librerie: PNG con `zlib`.
- **Un'immagine per persona, e si conta sui distinti**: i file di ritratto e di emblema in `sorgenti/art/out/` devono essere **tanti quanti le persone del catalogo**, distinti per sha256. Fino al 4 ottobre non lo erano: sessanta emblemi erano diciotto file. Perciò `chiave_persona()` ha `ALIAS`, i tre casi in cui due nomi sono la stessa persona — e sono tre **dichiarati**, non trovati da una regola, perché una regola che unisse due nomi perché uno contiene l'altro avrebbe unito «il territorio del Po» e «i Bersaglieri del Po».
- **Ogni ritratto porta un'etichetta**: `fotografia`, `dipinto`, `xilografia`, `miniatura`, `autoritratto`, `rilievo`, `immagine tradizionale`, `immagine di epoca`. Un autoritratto e una fotografia non si ritagliano come una miniatura, e un visitatore deve poter capire che cosa sta guardando.
- **La misura è 48×54 px**, come i 138 ritratti e i 60 emblemi. I file in `sorgenti/art/out/` sono già ridotti: non vanno ridimensionati di nuovo, e il motore non deve riportarli a una misura maggiore.
- **In `sorgenti/art/out/` stanno due famiglie diverse, e il 4 ottobre 2026 solo una era dichiarata.** Le **persone** sono 198 file (138 `ritratto_*` e 60 `emblema_*`, uno per persona), gli **sprite** sono gli 11 file della tappa 1-1 — la facciata, il cartello, la lapide, due statue, il protagonista in quattro fotogrammi e tre ritratti a mano — e sono dichiarati dalla tabella `SPRITE` di `dati/ambienti_livelli.json`, con il posto letto dalla tabella 3 di `tappa-1-01.md` e la misura misurata sul PNG. Il controllo 2 accetta gli uni e gli altri e chiama morti gli altri; fino al 4 ottobre chiamava morti gli undici sprite, e aveva ragione: **nessun codice li caricava e nessun dato li nominava**, e undici file di disegno che il motore non può usare non sono un patrimonio. Il vuoto `sprite_nessun_codice_li_produce` dice la cosa scomoda: quei file sono un disegno del primo prototipo e nessun codice li rifà.
- **Un numero dichiarato va riletto dalla sua fonte, non creduto.** Il manifesto degli ambienti si può editare a mano come qualunque altro file, e i posti degli sprite ne erano la prova: sono diventati un numero che invecchiava senza che nessuno lo guardasse. Il controllo **B9** riapre `tappa-1-01.md` e confronta posti e scala; il controllo **10** moltiplica i 39,8 m della facciata per i 12,8 px per metro della scala e pretende che il risultato sia proprio quei 509 px dichiarati accanto nel documento.
- **Una ricerca automatica propone, non decide.** Un nome di file non è una prova: la ricerca ha restituito un gatto per Renata Viganò e una ceramica iraniana per i mercanti di Ferrara. Ogni immagine entra nel gioco solo dopo un attestato in `sorgenti/art/attestazione_immagini.json`, che porta etichetta e motivo.
- **Una richiesta che non arriva non è una risposta negativa.** Vale per ogni ricerca, ogni download e ogni interrogazione: se la risposta non c'è, la scheda resta `da_rivedere` e non diventa un fatto. È la regola che ha salvato quindici schede dopo che un `HTTP 429` era stato letto come «nessun ritratto esiste».
- Le 53 immagini sotto CC BY o CC BY-SA richiedono di mostrare autore e licenza: i crediti del gioco li leggono da `ritratti_disponibili.json`, campo `dettagli`, e non si scrivono a mano.

**Sistema linguistico** (trasversale, vedi `lingue.md`, decisioni del 02/10/2026)
- **Sei lingue, cinque anni, trenta livelli all'anno: 900 livelli.** Italiano, ferrarese, latino, inglese, **LIS** (lingua dei segni italiana, non una generica «lingua dei segni»), greco. I 150 livelli informatici restano 150: i due sistemi sono **distinti** e non si sommano.
- **Il CEFR è metafora per il latino e il greco**, livello reale per inglese, ferrarese e LIS. Dove compare una sigla CEFR, il documento dice in una riga se è metafora o livello reale.
- **Nessuna delle sei lingue è la versione tradotta di un'altra.** Lo stesso argomento si presenta nelle sei con strutture diverse, e la differenza è il contenuto, non un dettaglio.
- **L'anno 1 parte dal basso e il resto no**: la padronanza iniziale è quella della 2ª-3ª primaria, ma contenuti, esempi e problemi sono degni di un adolescente. Nessun testo «da bambini».
- **Ogni livello ha nove componenti**: nucleo teorico, esempi, testo autentico, esercizi di comprensione, di produzione, di trasformazione, **osservazione linguistica**, piccola sfida, e confronto filologico (facoltativo come componente, mai vuoto quando c'è). Un livello senza testo autentico non esiste.
- **L'«occhio del linguista» è in tutti i 900 livelli**, anche nei primi. È il principio trasversale: non imparare soltanto una lingua, imparare a renderti conto di come funziona una lingua. Non è valutato e non fa perdere punti.
- **I trenta livelli di ogni anno si dividono in cinque blocchi da sei**: Fondamenta, Struttura, Comprensione, Produzione, Consapevolezza linguistica. I blocchi non sono le tappe: sono un taglio interno alla sequenza dei livelli.
- **Le sei associazioni fra lingua e oggetto** sono fissate e non si cambiano: Italiano→Cibi, Ferrarese→Detti popolari, Latino→Superstizioni, Inglese→Musiche, Lingua dei segni→Artigianato tipico, Greco→Bevande. Le ragioni sono in `lingue.md` §5.1.
- **L'oggetto è FACOLTATIVO in tutti i 900 livelli**: non blocca, non dà punti, non sblocca niente. Gli esercizi dell'oggetto sono **gli stessi meccanismi** di quelli informatici, cambia solo il contenuto.
- **B2 è chiusa (08/10/2026)**: quello che Pietro non ha commentato è confermato; le segnalazioni del progetto le risolve il progetto (`associazioni.json` v2, campo `cambiate_08_10_2026`). **I fatti interessanti si segnalano** nel campo `curiosita`, verificati. **Un personaggio citato e non ancora incontrato diventa una scheda interattiva con un'immagine**, meglio se si incontra di nuovo dopo: i due slot facoltativi di informatica servono anche a questo (`modello-di-livello.md` §5).
- **L'informatica non ha un oggetto di interazione** (decisione di Pietro del 09/12/2026): la sua interazione è il personaggio del livello e i personaggi facoltativi, che danno accesso all'informatica; senza il personaggio non si va avanti. **Tutto è facoltativo tranne l'informatica.** La bozza `dati/informatica/oggetti_bozza.json` non è adottata e resta come materiale per i facoltativi.
- **Ogni lingua ha una fonte di verità scaricata** in `fonti/` (`fonti-di-verita.md`).
- **Il ferrarese ha come fonte di verità il traduttore** `pietrofabbri/traduttore-ferrarese` (decisione di Pietro dell'08/12/2026): ogni parola ferrarese del gioco si controlla sul suo glossario; i detti trovati per il gioco si propongono al suo elenco di proverbi con le sue regole (`lingue.md` §5.4).
- **Le voci che non si verificano ora restano con la segnalazione e si decidono nella revisione livello per livello** (decisione di Pietro dell'08/12/2026; vale anche per i candidati del latino alle tappe 1-23 e 1-29, Giraldi e Calcagnini).
- **Il latino delle superstizioni non è solo classico** (decisione di Pietro del 09/12/2026: «usa anche il latino ecclesiastico, Ferrara ha almeno 500 anni meno di Roma»). Valgono il latino cristiano, liturgico, medievale e umanistico: Vulgata, inni, epigrafi delle chiese ferraresi, Statuti, cronache, umanisti di corte. Una formula romana attaccata a un luogo ferrarese che con Roma non c'entra è un legame debole: si preferisce il latino che quel luogo ha davvero prodotto o conservato.
- **Tutte le lingue hanno una voce per tappa, 150, legata al luogo** (decisione di Pietro del 10/10/2026); il greco con bevande del luogo e dell'epoca; ogni voce si valida su testi di riferimento del suo campo (`lingue.md` §5.4). Bozze in `dati/lingue/bozze_150/`.
- **I cibi dell'italiano dipendono dal luogo** (decisione di Pietro del 07/10/2026): un piatto tipico per ogni tappa, centocinquanta voci in `dati/lingue/cibi_per_tappa.json`, **niente nomi dialettali e niente bevande**. La lista fissa di trenta voci italiane è superata (`lingue.md` §5.4).
- **Le trenta voci per lingua in `dati/lingue/associazioni.json` sono PROPOSTE**, non voci confermate. Per il ferrarese la voce non è un testo ma un **campo da rilevare**: i proverbi si raccolgono, non si scrivono.
- **I 900 titoli sono in `sorgenti/lingue/`**, sei file di 150 righe, e ogni riga dichiara la sua provenienza: `titolo` (di Pietro) oppure `tema` (proposto). `titoli_livelli.txt` è un output, non un sorgente. Prima di usare un titolo, `python3 sorgenti/lingue/verifica_titoli.py` deve dare **0 problemi**.
- **Non scrivere una lingua dei segni a tavolino**, e non raccogliere proverbi ferraresi senza la regola del consenso: entrambe le cose sono questioni aperte (`lingue.md` §7 Q3 e Q4).

**Fonti visive** (trasversale, vedi `fonti-visive.md`)
- **La tavolozza esiste dal 03/10/2026**: `dati/fonti_visive/tavolozza.json`, **18 voci**, e la scelta dichiarata è **non ricolorare tutto a una tavolozza unica ma dichiarare i colori di ogni fonte**. Ogni voce porta da dove viene il colore (`wikidata_p465`, `wikipedia_infobox`, dichiarata, stato) e **un colore che non si trova in nessuna fonte non viene inventato**: i cinque pigmenti senza esadecimale sono in `pigmenti_senza_colore_macchina`. Prima di cambiare un colore, gira `python3 sorgenti/verifica_tavolozza.py` (sei controlli, A1–A6, con `--offline`).
- **Le sagome degli edifici esistono dal 03/10/2026**: `dati/edifici_footprint.json`, **5209 edifici su 54 luoghi**, in formato delta. Ogni edificio porta `forma`, `altezza_m` e `fonte_altezza` (`osm_height`, `osm_levels`, `assente`): **3336 su 5209 non hanno altezza e diventano un volume neutro dichiarato**, mai una stima. Il file si rigenera con `python3 sorgenti/gis/edifici_footprint.py` (con `--riprendi`, `--prova`, `--luogo`): senza `--riprendi` un'interruzione fa perdere tutto il lavoro.
- **Il fondo cittadino dell'anno 1 esiste dal 03/10/2026**: `dati/ferrara_fondo.json`, 14 tratti di mura OSM, 4,20 km² interni, con la tolleranza di 60 m scelta **come la più piccola in cui tutte e 28 le tappe del primo anno cadono dentro**. Rigenera con `python3 sorgenti/gis/ferrara_fondo.py`. Il vuoto di **1037 m** fra gli ultimi due estremi è dichiarato nel file e nessuna fonte lo disegna.
- **Esiste `dati/ambienti_livelli.json`: un ambiente per ognuno dei 150 livelli**, costruito sul modello della tappa 1-1 e con tutti i vuoti dichiarati (99 con coordinate, 69 con sagome, **uno solo disegnato**). Ogni ambiente dichiara in `tipo_da` da dove viene il suo tipo. Rigenera con `python3 sorgenti/ambienti_livelli.py` e verifica con `python3 sorgenti/verifica_ambienti.py` (nove controlli, B1-B9).
- **I colori delle carte stanno in un file dal 03/10/2026**: `dati/fonti_visive/colori_cartografici.json`, **19 voci**. Un colore entra in due modi e solo due: preso dalla tavolozza, e allora porta la `chiave_tavolozza` confrontata byte per byte; oppure dichiarato lì, e allora porta `motivo` e `criterio`. **Nessun colore entra perché stava già nel codice.** In più vale una regola che le carte hanno e le immagini non hanno: **una categoria con il riempimento ha anche il bordo**, e i due si dichiarano insieme.
- **`dati/mappe/` contiene SOLO file nel formato a delta.** Un file in un altro formato li dentro fa crashare `mappe_lettore.leggi()`: è successo il 03/10/2026 con `mondo_admin1_copertura.json`, che sta in `dati/` e non li. Il lettore ora controlla la forma del file e solleva un `ValueError` che lo dice.
- **Le cime con la loro quota sono in `dati/mappe/*_altitudine.json`** (15, 2 e 26 punti; il conto della fonte in `dati/altitudine_manifest.json`). La fonte è **mondiale in tutte e tre le scale** — il file chiamato «europa» elenca 86 cime da longitudine -167 a +160 — e **i tre file non sono annidati**: sono selezioni diverse della stessa fonte globale a dettagli diversi, non tre risoluzioni dello stesso elenco. Non è un modello del terreno e la quota è quella della fonte: l'Everest è a **8848 m**, il valore del 1954.
- **Nessuna immagine si stira**, e per le carte la regola è più forte: **ogni carta porta la proiezione dichiarata**, come porta la scala, perché una proiezione non dichiarata mente sulle distanze senza che nessuno se ne accorga guardando.
- **Una parola ambigua si cerca con due parole**: alla voce «pipa» (la pianta del Cinquecento) Commons restituisce il rospo del genere *Pipa*. I termini corretti sono nel campo `termini` di `dati/fonti_visive/fonti_visive.json`.
- **Un incidente non si disegna: si mostra l'oggetto che resta.** Le tre tappe che nominano un incendio (4-3, 4-10, 4-13) hanno per emblema un peso di bronzo, uno scaffale vuoto con un cartellino scritto a metà e un frammento di stele: **nessuna delle tre ha una fiamma**. Il gioco rappresenta l'oggetto che l'incendio ha lasciato, ed è la forma «il testo al posto dell'immagine» che vale anche per l'Africa del *Furioso*.
- **Un vuoto si dichiara, non si riempie**, e una voce che il gioco non usa si dichiara con la prova: la **carestia** non è nominata da nessuna delle centocinquanta tappe, e `dati/fonti_visive/incidenti.json` porta la scansione dei cinque documenti degli anni che lo dimostra (`fonti-visive.md` §6). Una voce cercata e non usata è la malattia di M1 nella categoria sbagliata: il numero che si guardava era un altro.
- **La ricerca propone, una persona decide**, in ogni categoria: ritratti, oggetti, fonti visive. La decisione si registra nei rispettivi file di attestazione: `sorgenti/art/attestazione_immagini.json` ha i giudizi su tutte le 195 immagini dei ritratti; `dati/lingue/attestazione_oggetti.json` e `dati/fonti_visive/attestazione.json` non hanno ancora nessuna scelta.

**Percorsi del duca** (trasversale, vedi `percorsi.md`)
- **L'ordine dei numeri di tappa non è un ordine di viaggio.** I pin sono sparsi su un continente, e l'ordine degli argomenti li fa attraversare avanti e indietro: nell'anno 3 il percorso delle tappe è **18 318 km e 539 giorni** a cavallo, il giro che copre tutti i luoghi è **9 308 km e 275 giorni**. Non correggere i numeri di tappa per far quadrare il viaggio. **Il percorso del duca segue l'ordine delle tappe** (decisione di Pietro del 07/10/2026, `percorsi.md` Q1): non c'è un giro a parte, e **la storia di ogni anno deve dare un senso** al fatto che i posti siano proprio quelli, in quell'ordine.
- **I mezzi di trasporto sono per anno, e non si cambiano senza dichiararlo**: a piedi nel primo, cavallo e galera nel secondo e nel terzo, **nave, carovana e diligenza con anche treno, aereo, moto, sci, elicottero e monopattino** nel quarto, e **aereo e treno con i mezzi del *Furioso*** — ippogrifo, drago, sirena, carro di delfini, carro di serpenti — nel quinto. Ogni mezzo porta due campi nuovi: `tipo` (`storico` o `gioco`) e `dal`, l'anno in cui è attestato (la moto è del 1903, gli sci del 1900, l'elicottero del 1936, il monopattino del 2001). Le velocità sono **stime dichiarate** (`percorsi_mezzi.py`), non date storiche, e ogni distanza è **in linea d'aria**: il cammino reale è più lungo. **Un mezzo non si usa in una tappa in cui non era ancora inventato**, e non si «corregge» lo specchio retrovisore per farlo funzionare: il controllo `controlla_anacronismi()` lo dice per tappa, e quando lo ha detto ha trovato un difetto nella nostra stessa impostazione (`percorsi.md` §1.2).
- **Nell'anno 4 il duca non viaggia**: all'archivio arriva un documento, e il mezzo che conta è quello di chi lo porta (`anno4-mondo.md` §3). Non disegnare il duca in viaggio nell'anno 4.
- **Il ritorno è il momento degli incontri**: sulla strada del ritorno il duca non cerca niente e incontra, e lì si aprono le tappe facoltative con i personaggi nuovi (`percorsi.md` §4). Il ritorno non è un costo: è un dispositivo.
- **I buchi geografici degli anni 2 e 3 sono continentali** (Sardegna, Inghilterra, Scozia, Portogallo, Balcani), non solo continentali: vanno trattati come facoltative (`luoghi.md` §4.7).

**Questioni aperte** (trasversale, vedi `audit.md`)
- **Tutte le questioni aperte stanno in `docs/videogioco-5-duchi-audit.md`**, ed è l'unico posto in cui se ne scrive lo stato. Prima di aprire una discussione, guarda l'audit: la domanda può essere già chiusa, o essere una delle bloccanti (§2 dell'audit), a cui non si risponde senza Pietro.
- **Una domanda nuova va nell'audit**, non lasciata in un documento. Quando si chiude, l'esito va nella tabella delle chiuse dell'audit e il racconto della chiusura nello storico (`metodo.md` §3.3).
- **`conta_questioni.py` confronta il proprio conto con i numeri dell'audit e con quelli che il README ne copia**, anche in lettere: se non concordano, è l'audit che ha torto. Non correggere un numero a mano senza far girare lo script; la prova del difetto è `sorgenti/lingue/prova_difetto_questioni.py`.
- **La prima riga di una voce decide se è chiusa**: le parole «chiusa», «chiuso», «risolta», «ratificata», «confermata» in quella riga la contano come chiusa. In una domanda aperta non si usano, neanche in un altro senso («un elenco chiuso»).

**Immagini degli oggetti linguistici** (trasversale, vedi `lingue-immagini.md`, decisioni del 02/10/2026)
- **Quattro categorie, non una**: `foto`, `dipinto`, `stampa`, `nessuna`. Un oggetto che non ha immagine libera va **dichiarato** (`nessuna`), non disegnato. Nel gioco **non entra un'immagine generata** per nessun oggetto, come per i volti.
- **Le trenta voci ferraresi non hanno immagine** e non ne possono avere: sono campi di rilevazione. Non è una ricerca saltata, è una categoria dichiarata nei dati.
- **La scheda dell'oggetto è 96×72 px** (i ritratti sono 48×54). **Le immagini non si strecano mai**: il ritaglio è ammesso solo se non toglie l'oggetto, e si dichiara sulla scheda.
- **Sotto 160×120 l'immagine non entra**, perché nel gioco verrebbe ingrandita e il gioco non ingrandisce.
- **Ogni immagine porta etichetta, autore, licenza, data e museo/inventario**: la data solo se c'è, e «non c'è» è una risposta ammessa.
- **Una ricerca che restituisce un file non ha trovato l'oggetto.** La scelta la fa una persona e si registra in `dati/lingue/attestazione_oggetti.json` con etichetta e **motivo del giudizio**. Il lavoro di ieri ne ha prodotto la prova: alla voce «la correggia» il file migliore era un pittore che si chiama Correggio, alla voce «gli occhiali» una moschea di Istanbul, alla voce «la sete» un canale a Sète.
- **Il controllo G7** segnala le voci in cui nessun candidato nomina l'oggetto: sono 67 su 146, e vanno guardate per prime. Non è un errore ed è per questo che non fa fallire `verifica_immagini_oggetti.py`.
- **Il latino non si cerca su Commons**: le fonti sono i corpus epigrafici (EDCS, EDR) e le biblioteche digitali. 27 voci latine su 28 hanno solo proposte scoperte per caso.
- **Prima di ridimensionare**, aspetta che le immagini siano scelte: ridurre prima significa buttare via il lavoro.

**Esercizi e testo**
- **Pool per gradino**: per esempio 4 esercizi giusti su una pool di 20 equivalenti, estratti a caso.
- **Meccanismi sempre diversi**: tante schermate, colori, forme.
- **Poco testo nell'anno 1**, che cresce negli anni successivi (limiti in `esercizi.md` §3).
- **Linguaggio**: trattare i ragazzi da adulti, con parole che capirebbe un bambino.

**Quadro trasversale**
- Diritto → Etica → Filosofia → Psicologia → Arti, con il percorso IO → ORDINE → ALTRO → MONDO → SENSO. Si usa **al massimo un aggancio per tappa**, mai valutato. L'informatica resta il centro.

**Punteggio, privacy, integrità**
- Il punteggio misura il **processo**.
- Nessun account e nessun server. Consegna con un file su Google Classroom.
- Nessuna sorveglianza con webcam o IA (GDPR, AI Act).

**La catena dei luoghi** (trasversale, del 03/10/2026)
- **Un dato di `dati/luoghi_gioco.json` non si corregge a mano.** Il registro è generato: `sorgenti/luoghi/estrai_luoghi.py` (dai documenti) → `coordinate.py` (da Wikipedia) → `classifica.py` (i tipi) → `aggiorna_registro.py` (l'unione). Un campo corretto a mano sparisce alla prima rigenerazione: è successo il 03/10/2026, e il generatore avrebbe rimesso indietro la correzione della 4-16.
- **Una correzione che un controllo trova va in `dati/luoghi_correzioni.json`,** non dentro il file che l'ha rivelata. Il file delle risoluzioni automatiche resta la fotografia di quello che il geocodificatore aveva trovato, e le correzioni sopra vengono riapplicate a ogni generazione, con la fonte e il controllo che le ha trovate. Baghdad e Karakorum sono le prime due.
- **Le tabelle dei documenti si leggono per intestazione, mai contando le barre.** Il quinto anno ha una colonna in più (la stanza, fra il pin e la voce) e il numero fisso leggeva la stanza al posto della voce: 29 tappe su 30 con il filone del *Furioso* al posto della persona.
- **Una regola sta in un posto solo.** Lo stato della coordinata è deciso da `stato_di()` in `classifica.py`; due copie di quella regola erano già divergenti sulle sette ferraresi.
- **I campi compilati a mano sopravvivono:** `terreno`, `controllo`, `dettagli` e il blocco `tappe` (i trenta binomi pin/stanza del quinto anno) li porta dietro `aggiorna_registro.py`, che **unisce** e non sovrascrive.
- **Il controllo è `sorgenti/verifica_catena_luoghi.py`** (L1–L5): nessuna voce è il testo di una colonna sbagliata, ogni correzione dichiarata è nel registro, nessun luogo fantasma, i campi a mano ci sono, e ogni sostituzione dichiarata è arrivata **dai documenti**.

**La parte orale** (trasversale, vedi `parlato.md`, del 03/10/2026)
- **La Web Speech API è esclusa**: su Chrome manda l'audio ai server di Google e non funziona offline. Un gioco senza server (`meccaniche.md` §1) non può mandare la voce di un adolescente fuori dal dispositivo, e non si simula un riconoscimento che non c'è.
- **Si può allenare il parlato senza riconoscere la voce**: le misure che il motore prende sono **durata, pause, ritmo** (il modello suona a intervalli irregolari) e **riascolto**. Sono quattro numeri, non un modello, e bastano per il punteggio di processo.
- **La lingua dei segni non è una lingua orale** (`lingue.md` Q4): il suo canale è il viso, e nessun numero di registrazioni la riguarda.
- **Il ferrarese ha zero registrazioni libere** (`dati/lingue/audio_disponibili.json`, verificato il 03/10/2026) e non è un buco: l'ascolto di quella lingua **si produce**, chiedendo a chi la parla. Chi non ha nessuno che la parli non è penalizzato e il gioco lo dichiara.
- **L'audio non entra nel file di consegna**: è dato personale di un minore. Nel `.txt` finisce la misura del parlato, non la voce.
- **Il controllo è `sorgenti/verifica_parlato.py`** (A1–A4): i numeri del documento devono combaciare con il dato, e il livello del riconoscimento automatico deve restare dichiarato come non fatto — anche nel titolo.

**Prima di dichiarare una lacuna, cerca** (`metodo.md` §2.7): la domanda è «dove lo abbiamo già costruito senza accorgercene?».

## 4. Convenzioni

**Documenti**
- Ogni `.md` ha un'intestazione YAML (`titolo`, `versione`, `data`, `autore`, `documenti collegati`) e un **registro delle modifiche** in fondo.
- **Un valore dell'intestazione che contiene «: » va tra virgolette**, e un campo non si ripete: altrimenti l'intestazione non è YAML valido e il grafo di `2b` legge male il titolo. Lo controlla `python3 sorgenti/intestazioni.py`, e `--correggi` mette le virgolette.
- A ogni modifica si aumenta la versione e si aggiunge una riga al registro.
- **Ogni documento dichiara il suo tipo** nell'intestazione (`tipo:`), uno fra cinque (decisione del 06/10/2026):
  - `normativo`: che cosa è deciso, scritto al presente. Non racconta come ci si è arrivati;
  - `catalogo`: tabelle generate dai dati, con la prosa che le spiega;
  - `audit`: le domande aperte e quelle chiuse, una scheda per domanda;
  - `storico`: come ci si è arrivati — i difetti trovati, le prove, le lezioni. È `docs/videogioco-5-duchi-storico.md`;
  - `piano`: il lavoro in corso, con le fasi e il loro stato.
  `verifica_coerenza.py` («tipi dei documenti») rifiuta un documento senza tipo, con due tipi o con un tipo fuori elenco.
- **Per registrare una nuova versione si usa `python3 sorgenti/nuova_versione.py docs/<file>.md "che cosa è cambiato e perché"`**: alza la versione, aggiorna la data, scrive la riga nel registro nel formato e nel verso che quel registro già usa, aggiorna la tabella del `README.md` e i rimandi «`<file>.md (vN.N)`» negli altri documenti.
- **Aggiornare un rimando di versione, o un campo dell'intestazione che non è il contenuto, non è una modifica** e non alza la versione del documento che lo contiene (decisione del 06/10/2026). Prima ogni rimando aggiornato generava una versione nuova, a catena, con righe di registro che dicevano solo «il rimando è l'unica cosa che cambia».
- **Un controllo che non è mai stato visto fallire non è un controllo**, e **un registro che perde una riga mente sul proprio lavoro**: le due regole, e i verificatori che le fanno rispettare (`verifica_prove.py`, X1-X6; `verifica_registri.py`, R1–R5), sono in `metodo.md` §1.1 e §3.2.

**Codici**
- **Livelli**: `anno-numero`, per esempio `1-1`.
- **Personaggi**: `P01…P94` (anno 1). Gli anni 2, 3, 4 e 5 usano la serie `Q`, che continua senza riaprire la numerazione: `Q01…Q92` (anno 2), `Q101…Q130` (anno 3), `Q201…Q230` (anno 4), `Q301…Q330` (anno 5). **Codici definitivi fino a nuova indicazione.**
- **Luoghi**: `L01…L32`.
- **Nodi della mappa dell'informatica**: `B1.1`, `E7.3`… (vedi `riferimenti/mappa-informatica/`).
- **Attendibilità delle fonti**: D (documentato), I (interpretato), M (memoria), L (leggenda), F (figura letteraria), C (collettivo).

**Coordinate**
- WGS84. Coordinate locali in metri: `x = (lon − 11,62) · 111320 · cos(44,8375°)`, `y = (lat − 44,8375) · 110540`.
- Ogni zona percorribile ha un proprio sistema ruotato (vedi `motore-e-grafica.md` §2).

**Stile dei testi**
Italiano semplice: frasi brevi, niente gergo non spiegato, niente tono infantile.

**Metodo**
Le regole con cui si lavora ai dati, ai controlli e ai documenti sono in `docs/videogioco-5-duchi-metodo.md`, e valgono come questa pagina: i numeri si calcolano e non si scrivono a mano, ogni controllo ha la prova del difetto, un controllo guarda che cosa conta e non solo quanto, un elenco si confronta con la fonte che lo genera, un dato generato non si corregge a mano, una richiesta che non arriva non è una risposta negativa. Le occasioni in cui ciascuna regola è nata sono in `storico.md` §3.

## 5. Vincoli tecnici e di contenuto

**Tecnica**
- Il prototipo è **una sola pagina HTML**, offline, senza librerie esterne e senza richieste di rete a runtime.

**Contenuti e immagini**
- **Immagini** solo in pubblico dominio o con licenza libera, sempre attribuite in `FONTI-E-LICENZE.md`.
- **Volti delle figure in tre dimensioni** (decisione di Vittoria, 26/12/2026): vengono da un ritratto storico, il più fedeli possibile; se non se ne trova nessuno si possono inventare, e lo si dichiara in `sorgenti/figure/LEGGIMI.md`. Nelle schede con il ritratto resta la regola di prima: ritratto autentico oppure emblema.
- Per le persone viventi, solo emblemi.
- **Fatti storici**: verificali prima di usarli. I dubbi vanno segnati nelle schede (`note_verifica`).

**Dati**
- **Dati geografici**: open data del Comune di Ferrara (CC BY 4.0), con attribuzione.
- **Niente dati degli studenti** nel repository.

**Persistenza**
- Il progetto **non ha server e non ha account**: niente telemetria, niente salvataggio remoto, niente richieste di rete a runtime.
- **Le previsioni che il giocatore scrive nelle fasce bianche sono dati personali**: restano nel file di consegna e non vanno mai pubblicate in un repository.

## 6. Come lavorare

1. Leggi i documenti pertinenti e verifica che la modifica rispetti il §3.
2. Modifica il documento in `docs/`, poi i dati in `dati/` se servono, poi il codice in `sorgenti/`.
3. Rigenera il prototipo con `python3 build_mappa_html.py` da `sorgenti/`. Se hai Playwright, esegui i test in `sorgenti/test/`.
4. Aggiorna versione e registro dei documenti toccati con `python3 sorgenti/nuova_versione.py docs/<file>.md "che cosa è cambiato e perché"`: aggiorna anche la tabella del `README.md` e i rimandi negli altri documenti.
4bis. Fai girare **tutti** i verificatori, e se hai aggiunto o tolto un documento o un controllo `python3 sorgenti/allinea_conti_readme.py` (`metodo.md` §4).
5. **Prima di dichiarare finito, passa `python3 sorgenti/verifica_coerenza.py`**: confronta le versioni fra intestazioni, tabella del README e rimandi incrociati, controlla che i file citati esistano (i file dichiarati «da produrre» sono un caso diverso e li riconosce), e riconcilia le cifre dichiarate con i dati. Se il checkout è parziale, aggiungi `--elenco` con l'elenco dei file del ramo remoto.
6. Nel messaggio di commit, spiega **che cosa** è cambiato e **perché**.

## 7. Da sapere

- `sorgenti/gis/estrai.py` legge i dati che una sessione di Claude aveva ricevuto dal browser integrato. Il percorso è specifico di quella sessione. Per rifare l'estrazione, interroga direttamente il WFS del Comune come descritto in `motore-e-grafica.md` §1.
- `sorgenti/civici.py` e `geo.py` richiedono lo shapefile dei numeri civici del Comune di Ferrara, che non è nel repository perché pesa circa 50 MB. Senza, il build usa `sorgenti/gis/vie_etichette.json`
