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

## Testi

Poche parole, frasi che direbbe una persona. Una battuta dice una cosa sola e sta in una riga di sottotitolo. La scheda resta a schermo almeno 1,2 secondi più 0,06 per ogni lettera. Se il testo corre, si tolgono parole: la scena non si allunga.

## La Macchia

Striscia a terra e si allunga, non vola. Per farle prendere qualcosa in alto si usa `mangia()` in `base.js`: arriva strisciando, si schiaccia, si allunga fino all'oggetto, lo inghiotte, ricade, se ne va. Il piede resta sempre a terra. I suoni in `suono1.py` seguono gli stessi tempi.

## I volti

Vengono dai ritratti storici: il metodo è in `sorgenti/figure/LEGGIMI.md`.

## La voce

**Dal 27 dicembre una sola voce narrante** (Pietro: i timbri dei personaggi non andavano bene). Legge tutto lei e racconta i personaggi in prima persona: «Mi chiamo Salinguerra, e devo uscire a trattare». La prima volta il personaggio dice chi è. La scheda a schermo porta il suo nome.

Riferimento: `voci/narratore.wav`, generato con VoxCPM2 e **mai spostato di altezza**: è lo spostamento che rovinava il timbro. Le parole che dice sono in `tappa-1-01/voci.py`. Le battute riprendono dal riferimento, come spiegato sotto.

Come si fanno le battute (chi le fa non le sente, quindi ogni passaggio ha una misura):

1. Ogni battuta riprende dal riferimento (`prompt_wav_path`, `prompt_text`, `reference_wav_path`), in due o tre prove con semi diversi: `voci.py`.
2. `scegli.py` sceglie la prova: un riconoscitore vocale controlla che si capiscano le parole, poi contano ritmo e naturalezza (DNSMOS).
3. Numeri e accenti difficili si scrivono in lettere: «millequattrocentosettantuno», «Maurèlio».
4. I tempi della scena seguono la voce: `tempi.py` legge le durate vere.

## Da decidere

- **Licenza della trascrizione musicale** di Monica Cellio (`rendance_abc`): da verificare.

## Registro delle modifiche

- **0.3** (27/12/2026): una sola voce narrante, anche in apertura e loggia.
- **0.2** (26/12/2026): volti dai ritratti, voci nuove, testi più corti, la Macchia che si allunga.
- **0.1** (26/12/2026): prima stesura, con il film della tappa 1-1.
