#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Confronto fra i luoghi vecchi e nuovi dell'anno 1, per le voci delle lingue.

Le voci dell'anno 1 sono legate ai luoghi della tabella superata di
`anno1-ferrara.md` §6.2; la catena valida e' quella di `anno1-mappa.md` §2.
Questo script scrive `dati/lingue/bozze_150/CONFRONTO_LUOGHI_ANNO1.md`: dove
potrebbe andare ogni voce e quante resterebbero da rifare. **Non sposta niente.**

I conti sono calcolati. Le destinazioni possibili (`DEST`) sono un giudizio,
preso leggendo il campo `legame` di ogni voce; per l'italiano, che non ha quel
campo, il luogo della tabella e la curiosita'. Vanno rilette da una persona.

  L  stesso luogo: il legame nomina il luogo nuovo, o la vecchia tappa era li'
  P  il personaggio della tappa nuova: il luogo cambia, la persona no
  T  solo il tema: il legame va riscritto

Fra le destinazioni possibili si sceglie l'assegnazione che sistema piu' voci,
una per tappa; a parita', quella con piu' L e P, e chi e' gia' al posto
giusto ci resta.

Uso:  python3 sorgenti/lingue/confronto_luoghi_anno1.py            # scrive il documento
      python3 sorgenti/lingue/confronto_luoghi_anno1.py --controlla # e' quello che i dati danno?
"""
import json
import os
import re
import sys

RADICE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LING = os.path.join(RADICE, "dati", "lingue")
USCITA = os.path.join(LING, "bozze_150", "CONFRONTO_LUOGHI_ANNO1.md")
SIGLE = ["IT", "FE", "LA", "EN", "SI", "EL"]
NOMI = {"IT": "Italiano (cibi)", "FE": "Ferrarese (detti)", "LA": "Latino (superstizioni)",
        "EN": "Inglese (musiche)", "SI": "Lingua dei segni (artigianato)", "EL": "Greco (bevande)"}
PESO = {"L": 1000 + 40, "P": 1000 + 20, "T": 1000}

# Tappa vecchia -> tappe nuove con lo stesso luogo; fra parentesi se solo in parte.
LUOGHI = {1: "1", 2: "", 3: "(3) (7)", 4: "(2) (3) (4)", 5: "14", 6: "7", 7: "8", 8: "10", 9: "(7) (10)",
          10: "7", 11: "6", 12: "15", 13: "21 29 30", 14: "(21) (22) (26)", 15: "10", 16: "8 13", 17: "25",
          18: "8", 19: "10", 20: "8", 21: "8 18", 22: "7 26", 23: "5", 24: "27 29 30", 25: "9", 26: "24 26",
          27: "", 28: "6 28 (8)", 29: "5", 30: ""}

# Tappa vecchia -> destinazioni possibili della voce, per lingua.
DEST = {
    "IT": "1:L1 2: 3:L3,L7 4:L2,L3 5:L14 6:L7 7:L8 8:L10 9:L7,L10 10:L7 11:L6 12:L15 13:L29,L30 14:L21,L22 "
          "15:L10 16:L13 17:L25 18:L8 19:L10 20:L8 21:L18,L8 22:L7,L26 23:L5 24:L27,L29,L30 25:L9 26:L24,L26 "
          "27:P27 28:L6,L28 29:L5,T18 30:",
    "FE": "1:L1 2:T4 3:L7 4:L2,L3,T23 5:L14 6:L7,T11 7:L8,T18 8:L10 9:L10 10:L7 11:L6 12:L15 13:L21,T20 "
          "14:L22,L21 15:L10 16:L13,T30 17:L25 18:L8,T9 19:L10 20:L8,T7 21:L18 22:L26 23:L5 24:L29,L27 25:L9 "
          "26:L24 27:P27 28:L28 29:L5,T2 30:",
    "LA": "1:L1 2:T27 3:L15 4:L4 5:L14 6:P16,L15 7:L8 8:L10 9:L10,L7 10:L7 11:L6 12:L15 13:L30 14:L21,P22 "
          "15:L10 16:P22 17:L25 18:L8 19:L10 20:L8 21:L18 22:L7 23:L5 24:P27 25:L9 26:L24 27:P26 28:L28,L6 "
          "29:L5 30:",
    "EN": "1:L1 2:P4 3:L3 4:L1,T4 5:L14 6:L7 7:L8,P18 8:L10 9:L7 10:L7,P22 11:L6 12:L15 13:L30,L29,P13 14:L22 "
          "15:L10 16:P13,L3 17:L25 18:L8 19:L10 20:L8,P18 21:L18 22:L26 23:L4,L1 24:L30,L29,L27 25:L9 26:L24 "
          "27:T27 28:P28 29:L1,T4 30:P22",
    "SI": "1:L1 2: 3:L1 4:L2,L3 5:L14 6:L7 7:L8 8:L10 9:L7,P16 10:L7,P11 11:L6 12:L15 13:L30 14:L21 15:L10,P25 "
          "16:L13 17:P25,L10 18:L8 19:L10,P25 20:L8 21:L18 22:L26 23:L5 24:L29 25:L9 26:L24 27:T27 28:L28 "
          "29:L18 30:",
    "EL": "1:L1 2:T14 3:L18 4:L18 5:L18 6:L18 7:L18 8:L10 9:L10,L7 10:T23 11:L6 12:P23 13:L29,L30 14:L21,L22 "
          "15:P23,L10 16:L13,T23 17:P25,P23 18:L7 19:T23 20:L7,L8 21:L18 22:L26 23:L5 24:P23,T27 25:L9 "
          "26:T23 27:T27 28:P28 29:L18 30:",
}


def leggi(*pezzi):
    with open(os.path.join(LING, *pezzi), encoding="utf-8") as f:
        return json.load(f)


def catena():
    """Tappa -> (luogo, personaggio) dalla tabella valida, letta per intestazione."""
    with open(os.path.join(RADICE, "docs", "videogioco-5-duchi-anno1-mappa.md"), encoding="utf-8") as f:
        testo = f.read()
    sezione = testo[testo.index("## 2. Le 30 tappe"):testo.index("## 3. Posizione")]
    righe = [[c.strip() for c in r.strip("| ").split(" | ")] for r in sezione.split("\n") if r.startswith("|")]
    testa = next(r for r in righe if any("uogo" in c for c in r) and any("ersonaggio" in c for c in r))
    il = next(i for i, c in enumerate(testa) if "uogo" in c)
    ip = next(i for i, c in enumerate(testa) if "ersonaggio" in c)
    return {int(r[0][2:]): (r[il], r[ip].replace("**", "")) for r in righe if re.match(r"1-\d+$", r[0])}


def destinazioni(sigla):
    fuori = {}
    for pezzo in DEST[sigla].split():
        n, _, d = pezzo.partition(":")
        fuori[int(n)] = {int(x[1:]): x[0] for x in d.split(",") if x}
    assert sorted(fuori) == list(range(1, 31)), sigla
    return fuori


def peso(v, t, tipo):
    return PESO[tipo] + (1 if v == t else 0)


def assegna(dest):
    """Assegnazione di peso massimo (cammini aumentanti di guadagno massimo, Bellman-Ford)."""
    di_tappa = {}
    while True:
        occupata = {v: t for t, v in di_tappa.items()}
        costo = {("v", v): 0 for v in dest if v not in occupata}
        da = {}
        cambiato = True
        while cambiato:
            cambiato = False
            for v, scelte in sorted(dest.items()):
                for t, tipo in sorted(scelte.items()):
                    if occupata.get(v) == t:
                        a, b, g = ("t", t), ("v", v), -peso(v, t, tipo)
                    else:
                        a, b, g = ("v", v), ("t", t), peso(v, t, tipo)
                    if a in costo and costo[a] + g > costo.get(b, -10**9):
                        costo[b] = costo[a] + g
                        da[b] = a
                        cambiato = True
        libere = [(c, -n[1]) for n, c in costo.items() if n[0] == "t" and n[1] not in di_tappa]
        if not libere or max(libere)[0] <= 0:
            return {v: t for t, v in di_tappa.items()}
        nodo = ("t", -max(libere)[1])
        while nodo in da:
            prima = da[nodo]
            if nodo[0] == "t":
                di_tappa[nodo[1]] = prima[1]
            nodo = prima


def anni_dopo():
    """Il luogo di tappe.json e' quello della tabella dell'anno? Risponde con i numeri."""
    luoghi = {t["tappa"]: t["luogo"] for t in leggi("bozze_150", "tappe.json")}
    uguali = totale = 0
    for anno, nome in ((2, "anno2-penisola"), (3, "anno3-europa"), (4, "anno4-mondo"), (5, "anno5-mondo")):
        viste = set()
        with open(os.path.join(RADICE, "docs", "videogioco-5-duchi-%s.md" % nome), encoding="utf-8") as f:
            for riga in f:
                m = re.match(r"\| \*\*(%d-\d+)\*\* \|" % anno, riga)
                celle = riga.split(" | ")
                if m and len(celle) > 6 and m.group(1) not in viste:
                    viste.add(m.group(1))
                    uguali += celle[3].strip().replace("`", "") == luoghi[m.group(1)]
        assert len(viste) == 30, nome
        totale += len(viste)
    assert uguali == totale, "gli anni 2-5 non coincidono piu': riscrivere la frase"
    return "in %d tappe su %d il luogo di `tappe.json` è quello della tabella dell'anno" % (uguali, totale)


def voci(sigla):
    if sigla == "IT":
        return {t["numero"]: (t["piatto"], None) for t in leggi("cibi_per_tappa.json")["tappe"] if t["anno"] == 1}
    return {int(v["tappa"][2:]): (v["voce"], v["verificata"])
            for v in leggi("bozze_150", sigla + ".json")["voci"] if v["tappa"].startswith("1-")}


def documento():
    vecchi = {t["numero"]: t["luogo"] for t in leggi("bozze_150", "tappe.json") if t["anno"] == 1}
    nuovi = catena()
    if all(vecchi[n] == nuovi[n][0].split(" (")[0] for n in nuovi):
        raise SystemExit("le voci sono gia' state spostate (sposta_luoghi_anno1.py): il confronto resta quello "
                         "del 24/12/2026 e non si rigenera")
    assert len(vecchi) == len(nuovi) == 30
    scelte = leggi("scelte_immagini_anno1.json")["scelte"]
    con_immagine = {(s["lingua"], int(s["tappa"][2:])) for s in scelte if not s["nessuna"]}
    v = {s: voci(s) for s in SIGLE}
    dest = {s: destinazioni(s) for s in SIGLE}
    ass = {s: assegna(dest[s]) for s in SIGLE}
    conti = {}
    for s in SIGLE:
        tipi = [dest[s][a][b] for a, b in ass[s].items()]
        fermi = sum(1 for a, b in ass[s].items() if a == b)
        potrebbero = [n for n in range(1, 31) if n in dest[s][n]]
        conti[s] = {"fermi": fermi, "gia": len(potrebbero),
                    "img_gia": sum(1 for n in potrebbero if (s, n) in con_immagine), "tenute": len(tipi), "L": tipi.count("L"), "P": tipi.count("P"),
                    "T": tipi.count("T"), "rifare": 30 - len(tipi),
                    "img": sum(1 for (l, n) in con_immagine if l == s),
                    "img_tenute": sum(1 for a in ass[s] if (s, a) in con_immagine)}
    tot = {k: sum(conti[s][k] for s in SIGLE) for k in conti["IT"]}
    scoperte = [n for n in nuovi if not any(re.search(r"\b%d\b" % n, x) for x in LUOGHI.values())]
    r = ["---", "tipo: piano", "---", "# Anno 1: i luoghi delle voci e quelli della mappa", "",
         "*Generato da `sorgenti/lingue/confronto_luoghi_anno1.py`: non si corregge a mano. "
         "È materiale per una decisione di Pietro: **nessuna voce è stata spostata**.*", "",
         "## In breve", "",
         "Le %d voci dell'anno 1 (30 per lingua) sono legate ai luoghi di una tabella superata "
         "(`anno1-ferrara.md` §6.2). La mappa valida (`anno1-mappa.md` §2) ha altri luoghi, o gli stessi in un "
         "altro ordine. Le strade sono due." % (30 * 6), "",
         "| | Spostare le voci (e rifare quelle che mancano) | Rifare tutto |", "|---|---|---|",
         "| Voci che si tengono | **%d** (%d già al posto giusto, %d da spostare) | %d (quelle che vanno bene dove sono) |"
         % (tot["tenute"], tot["fermi"], tot["tenute"] - tot["fermi"], tot["gia"]),
         "| Voci da scrivere e verificare da capo | **%d** | **%d** |" % (tot["rifare"], 180 - tot["gia"]),
         "| Legami da riscrivere, voce buona | %d (tipi P e T) | – |" % (tot["P"] + tot["T"]),
         "| Voci già scritte che escono dall'anno 1 | %d | %d |" % (tot["rifare"], 180 - tot["gia"]),
         "| Immagini già scelte da Pietro che si salvano | %d su %d | %d su %d |"
         % (tot["img_tenute"], tot["img"], tot["img_gia"], tot["img"]), "",
         "Spostare costa **circa %d voci nuove in meno** che rifare. Il prezzo: %d delle voci tenute (tipo T) "
         "si legano al luogo nuovo solo per il tema, che è il legame più debole."
         % (180 - tot["gia"] - tot["rifare"], tot["T"]), "",
         "C'è anche una via di mezzo: spostare solo i tipi L e P e rifare anche le T "
         "(%d voci da rifare)." % (tot["rifare"] + tot["T"]), "",
         "## Che cosa è calcolato e che cosa è un giudizio", "",
         "- **Calcolati:** i luoghi, i conti, le immagini, la scelta della combinazione che sistema più voci.",
         "- **Un giudizio, da rileggere:** dove *può* andare ogni voce. È preso dal campo `legame`; i cibi non "
         "ce l'hanno, e per loro vale il luogo della vecchia tabella. Nessuna fonte è stata riaperta.",
         "- **L** = stesso luogo · **P** = stessa persona, luogo diverso · **T** = solo il tema.", "",
         "## Per lingua", "",
         "| Lingua | Già al posto giusto | Da spostare | di cui L / P / T* | Da rifare | Immagini salvate |",
         "|---|---|---|---|---|---|"]
    for s in SIGLE:
        c = conti[s]
        r.append("| %s | %d | %d | %d / %d / %d | **%d** | %d su %d |" % (
            NOMI[s], c["fermi"], c["tenute"] - c["fermi"], c["L"], c["P"], c["T"], c["rifare"],
            c["img_tenute"], c["img"]))
    r += ["| **Totale** | **%d** | **%d** | **%d / %d / %d** | **%d** | **%d su %d** |" % (
        tot["fermi"], tot["tenute"] - tot["fermi"], tot["L"], tot["P"], tot["T"], tot["rifare"],
        tot["img_tenute"], tot["img"]), "",
        "\\* L / P / T conta anche le voci già al posto giusto.", "",
        "## I luoghi, tappa per tappa", "",
        "Fra parentesi quando il luogo corrisponde solo in parte.", "",
        "| Tappa | Luogo delle voci oggi (§6.2) | Dove sta quel luogo nella mappa | Luogo della mappa | Personaggio |",
        "|---|---|---|---|---|"]
    for n in range(1, 31):
        dove = re.sub(r"(\d+)", r"1-\1", LUOGHI[n]) or "**in nessuna tappa**"
        r.append("| 1-%d | %s | %s | %s | %s |" % (n, vecchi[n], dove, nuovi[n][0], nuovi[n][1]))
    r += ["", "**Tappe della mappa senza nessun luogo corrispondente nella vecchia tabella (%d):** %s." % (
        len(scoperte), "; ".join("1-%d %s" % (n, nuovi[n][0].split(" (")[0]) for n in scoperte)), "",
        "Il caso opposto pesa altrettanto: molte voci stanno nello stesso luogo. Il Castello compariva "
        "in cinque tappe e Palazzo Paradiso in tre; nella mappa ne hanno una sola ciascuno.", "",
        "**Gli anni 2-5 sono a posto:** %s." % anni_dopo(), "",
        "## Le voci che cambiano luogo", "",
        "È una proposta. Quando più voci andrebbero nella stessa tappa ne resta una sola, scelta dal calcolo: "
        "si può scambiare con un'altra «già presa» e i conti restano quasi uguali. Un caso da guardare: alla "
        "1-4 il personaggio è Guido d'Arezzo, ma il calcolo preferisce l'organo del Duomo (stesso luogo) al "
        "pentagramma di Guido (stessa persona).", ""]
    for s in SIGLE:
        r += ["### %s" % NOMI[s], "", "| Voce | Oggi | Se si sposta | Tipo |", "|---|---|---|---|"]
        for n in range(1, 31):
            nome = v[s][n][0] + (" 🖼" if (s, n) in con_immagine else "") + \
                (" (non verificata)" if v[s][n][1] is False else "")
            if n in ass[s]:
                b = ass[s][n]
                if b == n:
                    r.append("| %s | 1-%d %s | resta | %s |" % (nome, n, vecchi[n], dest[s][n][b]))
                else:
                    r.append("| %s | 1-%d %s | 1-%d %s | %s |" % (
                        nome, n, vecchi[n], b, nuovi[b][0].split(" (")[0], dest[s][n][b]))
            else:
                alt = ", ".join("1-%d" % x for x in sorted(dest[s][n]))
                r.append("| %s | 1-%d %s | **esce** (%s) | – |" % (
                    nome, n, vecchi[n], ("andrebbe in %s, già pres%s" % (alt, "e" if "," in alt else "a")) if alt else "nessun luogo adatto"))
        vuote = [n for n in nuovi if n not in ass[s].values()]
        r += ["", "Tappe che restano senza voce, da scrivere (%d): %s." % (
            len(vuote), ", ".join("1-%d %s" % (n, nuovi[n][0].split(" (")[0]) for n in vuote)), ""]
    r += ["🖼 = Pietro ha già scelto l'immagine.", "",
          "## Che cosa si fa dopo la decisione", "",
          "In tutti e due i casi si aggiornano `tappe.json`, `cibi_per_tappa.json` e i file delle lingue, e si "
          "rifà la ricerca delle immagini per le voci nuove. Per ogni voce nuova servono una fonte aperta, il "
          "legame scritto e il controllo che non ripeta una delle 150 della sua lingua (`ISTRUZIONI.md`). "
          "Le voci che escono non si cancellano: si tengono come riserva.", ""]
    return "\n".join(r)


def main():
    testo = documento()
    if "--controlla" in sys.argv:
        with open(USCITA, encoding="utf-8") as f:
            uguale = f.read() == testo
        print("il documento e' quello che i dati danno" if uguale else "il documento va rigenerato")
        return 0 if uguale else 1
    with open(USCITA, "w", encoding="utf-8") as f:
        f.write(testo)
    print("scritto: %s" % os.path.relpath(USCITA, RADICE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
