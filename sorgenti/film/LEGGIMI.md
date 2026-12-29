---
titolo: "I film fra una tappa e l'altra: sequenza e modo di montare una scena"
tipo: piano
versione: 0.3
data: 2026-12-26
autore: Pietro Fabbri (con Claude)
documenti collegati: AGENTS.md, FONTI-E-LICENZE.md, docs/videogioco-5-duchi-tappa-1-01.md
---

# I film fra una tappa e l'altra

## La sequenza

| Quando | File in `gioco/` | Durata | Che cosa racconta | Stato |
|---|---|---|---|---|
| prima del tutorial | `apertura.mp4` | 1:46 | la morte di Borso, il Libro, la Macchia | rifatto il 27/12, da rivedere |
| fra tutorial e livello 1 | `maurelio.mp4` | 0:55 | san Maurelio sbiadito; la Macchia si mangia «maggio» e resta il 7 | da approvare |
| fra livello 1 e livello 2 | `loggia.mp4` | 1:09 | Maurelio torna, la fuga nella nebbia, i merciai | rifatto il 27/12, da rivedere |
| fra livello 2 e livello 3 | non ancora nel gioco | 1:09 | Salinguerra | da approvare, sul branch `integrazione/sorgenti-5d` |
| prima del livello 4 | `guido.mp4`, si guarda da `gioco/film.html` | 1:44 | Salinguerra affida una canzone; Guido Monaco; la Macchia sposta le note | da approvare, sul branch `cantiere/film-anno1` |

Ogni film finisce con la domanda da cui comincia la prova seguente. Quello di Maurelio lascia un 7 senza parole: la prima domanda della tappa 1-1 è «Che cosa indica questo numero?».

Un film parte da solo una volta e si può sempre saltare. `maurelio.mp4` è chiamato da `filmTappa` in `sorgenti/gioco/src/tutorial.js`; `loggia.mp4` da `racconta` in `citta.js`.

## Come si monta una scena

Le scene sono disegnate dal gioco stesso: stessa piazza, stesse figure, stessa Macchia. Ogni fotogramma dipende solo dal tempo, quindi si disegnano in qualsiasi ordine. Esempio completo: `tappa-1-01/`. Per le scene in Blender: `apertura-e-loggia/`. Servono Playwright, ffmpeg e, per le voci, `voxcpm`, `faster-whisper`, `speechmos` e `librosa`. Le cartelle di lavoro sono in cima agli script.

1. **Battute** in `voci.py`, tutte lette dal narratore (vedi sotto).
2. **Tempi** in `tempi.py`: per ogni battuta il pezzo di audio, l'inquadratura, il momento, il segno (`vero`, `racconta`, `fantasia`), il testo a schermo.
3. **Inquadrature** in `scena1.js`: `[durata, tappa, disegno(t)]`. `base.js` dà i mattoni: `cammina` (Borso), `salta` (paggio), `mostro` e `scia` (Macchia), `ripresa` (cinepresa), `colore` (dove torna il colore), `cartiglio` (le scritte), `carta` (il teatrino).
4. `unisci.py` mette la scena dentro la pagina del gioco e crea `film1.html`.
5. `node gira.js prova 2,10,30` disegna qualche istante da guardare. `node gira.js cart cart` fa i sottotitoli. `node gira.js f 24 0 4` fa un quarto dei fotogrammi; gli altri con 1, 2 e 3.
6. `suono1.py` fa musica, effetti e voci. `monta1.py` fa mp4 e sottotitoli.

### Dal film 4 in poi: gli attrezzi comuni

Gli script che non cambiano da un film all'altro sono in `attrezzi/`. Un film nuovo ha bisogno solo di tre file nella sua cartella: `film.py` (battute e scaletta), `scena.js` (inquadrature), `suono.py` (musica ed effetti). I luoghi nuovi vanno in `luoghi/`, le voci in `voci/`.

Dalla cartella del film, con `LAVORO` = cartella di lavoro:

1. `../attrezzi/insisti.sh python ../attrezzi/voci.py`, poi `python ../attrezzi/scegli.py`
2. `python ../attrezzi/tempi.py` (scrive `tempi.json` e `battute.json` nella cartella di lavoro)
3. `python ../attrezzi/unisci.py gioco/index.html figure_dati.js sorgenti/film/tappa-1-NN film.html luogo…`
4. `node ../attrezzi/gira.js prova 2,10,30`, poi `cart cart`, poi `f 24 0 4` … `f 24 3 4`
5. `python suono.py`, `python ../attrezzi/monta.py uscita`

Tutti riprendono da dove erano: i pezzi gia' fatti non si rifanno. Le voci occupano fino a 10 GB di memoria, quindi non vanno insieme ai fotogrammi.

## Testi

Poche parole, frasi che direbbe una persona. Una battuta dice una cosa sola e sta in una riga di sottotitolo. La scheda resta a schermo almeno 1,2 secondi più 0,06 per ogni lettera. Se il testo corre, si tolgono parole: la scena non si allunga.

## La Macchia

Striscia a terra e si allunga, non vola. Per farle prendere qualcosa in alto si usa `mangia()` in `base.js`: arriva strisciando, si schiaccia, si allunga fino all'oggetto, lo inghiotte, ricade, se ne va. Il piede resta sempre a terra. I suoni in `suono1.py` seguono gli stessi tempi.

## I volti

Vengono dai ritratti storici: il metodo è in `sorgenti/figure/LEGGIMI.md`.

## La voce

**Dal 27 dicembre una sola voce narrante** (Pietro: i timbri dei personaggi non andavano bene). Legge tutto lei e racconta i personaggi in prima persona: «Mi chiamo Salinguerra, e devo uscire a trattare». La prima volta il personaggio dice chi è. La scheda a schermo porta il suo nome.

Riferimento: `voci/narratore.wav`, generato con VoxCPM2 e **mai spostato di altezza**: è lo spostamento che rovinava il timbro. Le parole che dice sono in `attrezzi/personaggi.py`. Le battute riprendono dal riferimento, come spiegato sotto.

Come si fanno le battute (chi le fa non le sente, quindi ogni passaggio ha una misura):

1. Ogni battuta riprende dal riferimento (`prompt_wav_path`, `prompt_text`, `reference_wav_path`), in due o tre prove con semi diversi: `voci.py`.
2. `scegli.py` sceglie la prova: un riconoscitore vocale controlla che si capiscano le parole, poi contano ritmo e naturalezza (DNSMOS).
3. Numeri e accenti difficili si scrivono in lettere: «millequattrocentosettantuno», «Maurèlio».
4. I tempi della scena seguono la voce: `tempi.py` legge le durate vere.

## Il metodo con una voce per personaggio (superato)

Chi fa le voci non le sente, quindi ogni passaggio ha una misura.

1. **Un riferimento lungo per personaggio** (6-8 secondi, tre frasi di chiacchiera naturale, con una domanda). Si genera con VoxCPM2 descrivendo la voce: `(descrizione)testo`. Una frase breve fatta da sola esce piatta: la naturalezza viene dal riferimento.
2. **Voci lontane fra loro.** `misura.py` dà l'altezza (F0) e la naturalezza (DNSMOS). Fra due personaggi della stessa scena servono almeno 25 Hz. La descrizione non basta a ottenere una voce grave o da bambino: si corregge il riferimento con ffmpeg, che sposta insieme altezza e timbro (`asetrate=48000*0.74,aresample=48000,atempo=1.31`).
   | Personaggio | Altezza mediana | Fattore |
   |---|---|---|
   | Borso | 116 Hz | 0,74 |
   | San Maurelio | 143 Hz | 0,90 |
   | Il paggio | 241 Hz | 1,30 |
   | Salinguerra | 94 Hz | 0,58 |
   | Guido | 184 Hz | 0,88 |
   Le voci sono in `sorgenti/film/voci/`: **vanno riusate**, così i personaggi restano gli stessi in ogni film.
3. **Le battute** in `voci.py`: ogni battuta riprende dal riferimento (`prompt_wav_path`, `prompt_text`, `reference_wav_path`), in più prove con semi diversi.
4. **La scelta** in `scegli.py`: un riconoscitore vocale controlla che si capiscano le parole, poi contano ritmo (circa 13 lettere al secondo) e naturalezza.
5. Gli accenti difficili si scrivono: «Maurèlio». Tempi: su questa macchina circa 25 secondi per ogni secondo di voce, senza altri lavori pesanti in corso.

## Da decidere

- **Licenza della trascrizione musicale** di Monica Cellio (`rendance_abc`): da verificare.

## Registro delle modifiche

- **0.3** (27/12/2026): una sola voce narrante, anche in apertura e loggia.
- **0.2** (26/12/2026): volti dai ritratti, voci nuove, testi più corti, la Macchia che si allunga.
- **0.1** (26/12/2026): prima stesura, con il film della tappa 1-1.

## Il terzo anno: come sono fatti i film 3-1 … 3-30

- **La cornice** è sempre la sala delle casse (`luoghi/corte3.js`): Alfonso sta per partire, arriva una cassa con un numero, e non parte. `corte3({porta, valigia:[x,z,ry,y], cassa:[x,z,ry], apre, num})` muove porta, valigia, cassa e numero. La valigia si vede in ogni film. I numeri già usati: 22, 7, 3, 19, 11, 26, 14, 29. L'1 è riservato alla valigia vuota del film 30.
- **Sette scene, sempre in quest'ordine:** la partenza, il luogo di chi parla, il disegno dell'idea, una battuta nella sala, l'esito o il limite dell'idea, la missione del film dopo, il titolo.
- **La musica:** quattro note che salgono (`VAL=[-10,-5,-3,2]`), all'inizio e alla fine.
- **I sottotitoli coprono la fascia sotto y = 590:** nei disegni niente numeri o parole sotto y = 550.
- **I programmi:** `tappa-3-NN/{film.py,scena.js,suono.py}`, il luogo in `luoghi/`, la figura in `../figure/figure3NN.py`, i nomi in `attrezzi/personaggi.py`, una riga nella coda (`attrezzi/coda.txt`). Prima di mettere in coda si guardano almeno otto fotogrammi con `attrezzi/prova.sh`.
