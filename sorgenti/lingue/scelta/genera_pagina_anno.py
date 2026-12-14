"""Genera la pagina per scegliere le immagini di un anno intero (oggi l'anno 1).

Legge `dati/lingue/immagini_anno<N>.json` (`cerca_immagini_anno.py`) e scrive
`sorgenti/lingue/scelta/anno<N>/index.html`. La pagina mostra una tappa per volta
(sei voci, una per lingua) e salva le scelte nella collezione `scelte_anno<N>`
dell'archivio della pagina, con lo stesso meccanismo di `pagina.tpl.html`
(`window.claude.use("db")`, un documento per voce, campi `file` e `nessuna`).
Chiave del documento: `<LINGUA>-<anno>-<NN>`, per esempio `IT-1-01`, `EL-1-17`.

Le miniature (`miniature_anno.py`) stanno accanto alla pagina in
`miniature-<n>.json`; quale file contiene quale tappa lo dice
`miniature-indice.json`, che il generatore legge se esiste. Senza indice assume
tre file da dieci tappe.

Uso:  python3 sorgenti/lingue/scelta/genera_pagina_anno.py --anno 1
"""
import argparse
import json
import os

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.abspath(os.path.join(QUI, "..", "..", ".."))
D = os.path.join(RADICE, "dati", "lingue")
ORDINE = {"IT": 0, "FE": 1, "LA": 2, "EN": 3, "SI": 4, "EL": 5}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anno", type=int, default=1)
    a = ap.parse_args()
    cartella = os.path.join(QUI, "anno%d" % a.anno)
    os.makedirs(cartella, exist_ok=True)
    with open(os.path.join(D, "immagini_anno%d.json" % a.anno), encoding="utf-8") as f:
        risultati = json.load(f)["risultati"]
    indice = {}
    p = os.path.join(cartella, "miniature-indice.json")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            indice = json.load(f)
    voci = []
    for r in sorted(risultati, key=lambda r: (r["numero"], ORDINE[r["lingua"]])):
        prec = r.get("scelta_precedente")
        v = {"k": r["chiave"], "lingua": r["lingua"], "tappa": r["tappa"],
             "numero": r["numero"], "voce": r["voce"], "luogo": r.get("luogo", ""),
             "curiosita": r.get("curiosita", ""),
             "pacco": indice.get(r["tappa"]) or "miniature-%d.json" % ((r["numero"] - 1) // 10 + 1),
             "candidati": [{"file": c["file"], "licenza": c["licenza"], "autore": c["autore"],
                            "data": c.get("data", ""), "url": c["url_pagina"],
                            "larghezza": c.get("larghezza"), "altezza": c.get("altezza")}
                           for c in r["candidati"]]}
        if prec:
            v["prec"] = {"esito": prec["esito"], "file": prec.get("file"),
                         "fra_i_candidati": prec.get("tra_i_candidati", True)}
        voci.append(v)
    with open(os.path.join(QUI, "pagina_anno.tpl.html"), encoding="utf-8") as f:
        html = f.read()
    dati = json.dumps(voci, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace("/*DATI*/", dati)
    html = html.replace('"scelte_anno1"', '"scelte_anno%d"' % a.anno)
    with open(os.path.join(cartella, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("anno %d: %d voci, %d candidati, %d con scelta precedente -> %s" % (
        a.anno, len(voci), sum(len(v["candidati"]) for v in voci),
        sum(1 for v in voci if "prec" in v),
        os.path.relpath(os.path.join(cartella, "index.html"), RADICE)))


if __name__ == "__main__":
    main()
