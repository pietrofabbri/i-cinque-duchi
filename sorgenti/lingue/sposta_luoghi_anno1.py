#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sposta le voci dell'anno 1 sui luoghi della mappa (decisione di Pietro, 24/12/2026).

Applica la proposta di `confronto_luoghi_anno1.py`: ogni voce va alla tappa della
mappa (`anno1-mappa.md` §2) che ha il suo stesso luogo. Le voci che non trovano
posto **non si cancellano**: occupano le tappe rimaste scoperte come segnaposto e
portano `da_riscrivere`, con il perche'. Finche' quel campo c'e', la tappa non ha
ancora una voce sua. Le voci legate per persona o per tema portano
`legame_da_riscrivere`.

E' uno spostamento: nessun testo cambia. I campi nuovi sono `tappa_precedente`,
`da_riscrivere`, `legame_da_riscrivere`.

Uso:  python3 sorgenti/lingue/sposta_luoghi_anno1.py              # applica (una volta sola)
      python3 sorgenti/lingue/sposta_luoghi_anno1.py --controlla  # le voci sono ancora coerenti fra i file?
"""
import json
import os
import sys

import confronto_luoghi_anno1 as c

LEGAME = {"P": "il legame passa dalla persona, non dal luogo: va riscritto",
          "T": "il legame e' solo per tema: va riscritto"}


def percorso(*pezzi):
    return os.path.join(c.LING, *pezzi)


def scrivi(dati, *pezzi):
    """Riscrive il file con la stessa forma che aveva (rientro, a capo finale)."""
    with open(percorso(*pezzi), encoding="utf-8") as f:
        prima = f.read()
    vecchi = json.loads(prima)
    for stile in ({"indent": 1}, {"indent": 2}, {}, {"separators": (",", ":")}):
        if json.dumps(vecchi, ensure_ascii=False, **stile) == prima.rstrip("\n"):
            break
    else:
        raise SystemExit("%s: forma del file non riconosciuta" % pezzi[-1])
    coda = "\n" if prima.endswith("\n") else ""
    with open(percorso(*pezzi), "w", encoding="utf-8") as f:
        f.write(json.dumps(dati, ensure_ascii=False, **stile) + coda)


def spostamenti():
    """Per lingua: tappa vecchia -> (tappa nuova, tipo). Tipo None = segnaposto."""
    tutti = {}
    for s in c.SIGLE:
        dest = c.destinazioni(s)
        trovate = c.assegna(dest)
        fuori = [n for n in range(1, 31) if n not in trovate]
        vuote = [n for n in range(1, 31) if n not in trovate.values()]
        tutti[s] = {a: (b, dest[a][b]) for a, b in trovate.items()}
        tutti[s].update({a: (b, None) for a, b in zip(fuori, vuote)})
        assert sorted(b for b, _ in tutti[s].values()) == list(range(1, 31)), s
    return tutti


def segna(voce, vecchia, nuova, tipo, luogo):
    if vecchia != nuova:
        voce["tappa_precedente"] = "1-%d" % vecchia
    if tipo is None:
        voce["da_riscrivere"] = "segnaposto: questa voce non c'entra con %s, ne serve una nuova" % luogo
    elif tipo in LEGAME:
        voce["legame_da_riscrivere"] = LEGAME[tipo]


def applica():
    tappe = c.leggi("bozze_150", "tappe.json")
    nuovi = c.catena()
    luogo = {n: nuovi[n][0].split(" (")[0] for n in nuovi}
    prime = [t for t in tappe if t["anno"] == 1]
    if all(t["luogo"] == luogo[t["numero"]] for t in prime):
        raise SystemExit("gia' applicato: i luoghi di tappe.json sono quelli della mappa")
    sp = spostamenti()

    def nuova(sigla, n):
        return sp[sigla][n][0]

    def riordina(righe, numero, chiave):
        """Rimette in ordine di tappa solo le righe toccate, nei posti che occupavano."""
        posti = [i for i, r in enumerate(righe) if numero(r)]
        for i, r in zip(posti, sorted((righe[i] for i in posti), key=chiave)):
            righe[i] = r

    # le cinque lingue delle bozze
    for s in c.SIGLE[1:]:
        d = c.leggi("bozze_150", s + ".json")
        for v in d["voci"]:
            if v["tappa"].startswith("1-"):
                n = int(v["tappa"][2:])
                m, tipo = sp[s][n]
                v["tappa"] = "1-%d" % m
                segna(v, n, m, tipo, luogo[m])
        riordina(d["voci"], lambda v: v["tappa"].startswith("1-"), lambda v: int(v["tappa"][2:]))
        scrivi(d, "bozze_150", s + ".json")

    # l'italiano, e tappe.json che ne ripete il piatto
    d = c.leggi("cibi_per_tappa.json")
    for t in d["tappe"]:
        if t["anno"] == 1:
            n = t["numero"]
            m, tipo = sp["IT"][n]
            t.update(tappa="1-%d" % m, numero=m, luogo=luogo[m])
            segna(t, n, m, tipo, luogo[m])
    riordina(d["tappe"], lambda t: t["anno"] == 1, lambda t: t["numero"])
    scrivi(d, "cibi_per_tappa.json")
    piatti = {t["numero"]: t for t in d["tappe"] if t["anno"] == 1}
    segnalazioni = {nuova("IT", t["numero"]): t["segnalazione_piatto"] for t in prime}
    for t in prime:
        n = t["numero"]
        t.update(luogo=luogo[n], piatto_italiano=piatti[n]["piatto"], segnalazione_piatto=segnalazioni[n])
    scrivi(tappe, "bozze_150", "tappe.json")

    # le immagini seguono la loro voce
    d = c.leggi("scelte_immagini_anno1.json")
    for x in d["scelte"]:
        m = nuova(x["lingua"], int(x["tappa"][2:]))
        x.update(tappa="1-%d" % m, id="%s-1-%02d" % (x["lingua"], m))
    scrivi(d, "scelte_immagini_anno1.json")
    d = c.leggi("immagini_anno1.json")
    for x in d["risultati"]:
        m = nuova(x["lingua"], x["numero"])
        x.update(tappa="1-%d" % m, numero=m, chiave="%s-1-%02d" % (x["lingua"], m), luogo=luogo[m])
    scrivi(d, "immagini_anno1.json")
    d = c.leggi("immagini_oggetti.json")

    def italiano1(x):
        return x["lingua"] == "IT" and x.get("anno") == 1
    for x in d["risultati"]:
        if italiano1(x):
            x["numero"] = nuova("IT", x["numero"])
    riordina(d["risultati"], italiano1, lambda x: x["numero"])
    scrivi(d, "immagini_oggetti.json")
    for nome in ("scelte_immagini_pietro.json", "scelte_immagini_provvisorie.json"):
        d = c.leggi(nome)
        for x in d["scelte"]:
            if x["chiave"].startswith("IT-1-"):
                x["chiave"] = "IT-1-%02d" % nuova("IT", int(x["chiave"][5:]))
        scrivi(d, nome)


def controlla():
    guasti = []
    nuovi = c.catena()
    tappe = {t["numero"]: t for t in c.leggi("bozze_150", "tappe.json") if t["anno"] == 1}
    for n, t in tappe.items():
        if t["luogo"] != nuovi[n][0].split(" (")[0]:
            guasti.append("1-%d: il luogo non e' quello della mappa" % n)
    v = {s: {n: x[0] for n, x in c.voci(s).items()} for s in c.SIGLE}
    for s in c.SIGLE:
        if sorted(v[s]) != list(range(1, 31)) or len(set(v[s].values())) != 30:
            guasti.append("%s: non sono 30 voci diverse su 30 tappe" % s)
    for n, t in tappe.items():
        if t["piatto_italiano"] != v["IT"][n]:
            guasti.append("1-%d: il piatto di tappe.json non e' quello dei cibi" % n)
    for nome, chiave in (("scelte_immagini_anno1.json", "scelte"), ("immagini_anno1.json", "risultati")):
        for x in c.leggi(nome)[chiave]:
            if v[x["lingua"]][int(x["tappa"][2:])] != x["voce"]:
                guasti.append("%s: %s %s e' di un'altra voce" % (nome, x["lingua"], x["tappa"]))
    aperte = {}
    for s in c.SIGLE:
        righe = c.leggi("cibi_per_tappa.json")["tappe"] if s == "IT" else c.leggi("bozze_150", s + ".json")["voci"]
        prime = [r for r in righe if r["tappa"].startswith("1-")]
        aperte[s] = (sum("da_riscrivere" in r for r in prime), sum("legame_da_riscrivere" in r for r in prime))
    for s, (a, b) in aperte.items():
        print("%-32s %2d voci da scrivere, %2d legami da riscrivere" % (c.NOMI[s], a, b))
    print("totale: %d voci da scrivere, %d legami da riscrivere" % tuple(map(sum, zip(*aperte.values()))))
    for g in guasti:
        print("GUASTO", g)
    print("== luoghi dell'anno 1: %d difetti" % len(guasti))
    return 1 if guasti else 0


if __name__ == "__main__":
    if "--controlla" not in sys.argv:
        applica()
    sys.exit(controlla())
