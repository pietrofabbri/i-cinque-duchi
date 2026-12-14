"""Miniature dei candidati di `dati/lingue/immagini_anno<N>.json`, per la pagina
di scelta di un anno (`genera_pagina_anno.py`).

Come `miniature.py` e `miniature_parallelo.py`: 250 px di larghezza, indirizzi
su **upload.wikimedia.org** (non thumb.wikimedia.org, che la rete del progetto non
raggiunge), User-Agent di progetto, pause fra i download e backoff sul 429. In
più, come `prepara_pubblicazione.py`, ricomprime ogni miniatura in JPEG
(qualità 72, sfondo bianco sotto la trasparenza).

Dove scrive: `sorgenti/lingue/scelta/anno<N>/miniature-<n>.json`, ognuno
`{file: "data:image/jpeg;base64,..."}`, **ciascuno sotto i 15 MB** (limite
16 MB per file di una pagina pubblicata): le tappe si raggruppano in ordine finché
il file sfiorerebbe il limite (`--max-mb`, 12 di default), e
`miniature-indice.json` dice quale file contiene quale tappa. La pagina carica
un file per volta, quello della tappa che si guarda.

Il lavoro a metà sta in una cache **fuori dal repo** (cartella temporanea di
sistema, `--cache` per cambiarla): si rilancia e riparte da dove era. Il repo
riceve solo i file definitivi.

Uso:  python3 sorgenti/lingue/scelta/miniature_anno.py --anno 1
      opzioni: --pausa 2.5  --parallelo 2  --max-minuti 50  --max-mb 12
"""
import argparse
import base64
import concurrent.futures as cf
import io
import json
import os
import sys
import tempfile
import time

from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import miniature as m  # noqa: E402

RADICE = m.RADICE


def ricomprimi(dati):
    try:
        im = Image.open(io.BytesIO(dati))
        im.load()
    except Exception:
        return None
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        fondo = Image.new("RGB", im.size, (255, 255, 255))
        fondo.paste(im, mask=im.split()[-1])
        im = fondo
    else:
        im = im.convert("RGB")
    out = io.BytesIO()
    im.save(out, "JPEG", quality=72, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(out.getvalue()).decode()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anno", type=int, default=1)
    ap.add_argument("--pausa", type=float, default=2.5)
    ap.add_argument("--parallelo", type=int, default=2)
    ap.add_argument("--max-minuti", type=float, default=0)
    ap.add_argument("--max-mb", type=float, default=12)
    ap.add_argument("--cache", default=os.path.join(
        tempfile.gettempdir(), "cinque_duchi_miniature_anno%d.json"))
    a = ap.parse_args()
    cache_p = a.cache % a.anno if "%d" in a.cache else a.cache
    with open(os.path.join(RADICE, "dati", "lingue", "immagini_anno%d.json" % a.anno),
              encoding="utf-8") as f:
        risultati = json.load(f)["risultati"]
    titoli = sorted({c["file"] for r in risultati for c in r["candidati"]})
    cache = {}
    if os.path.exists(cache_p):
        with open(cache_p, encoding="utf-8") as f:
            cache = json.load(f)
    mancano = [t for t in titoli if t not in cache]
    print("candidati distinti %d, già in cache %d, da scaricare %d" % (
        len(titoli), len(cache), len(mancano)), flush=True)
    fine = time.time() + a.max_minuti * 60 if a.max_minuti else None

    def scarica(url):
        time.sleep(a.pausa)
        corpo, _ = m.richiesta(url)
        return corpo

    for i in range(0, len(mancano), 30):
        if fine and time.time() > fine:
            break
        blocco = mancano[i:i + 30]
        url = m.indirizzi(blocco)   # upload.wikimedia.org, 250 px
        with cf.ThreadPoolExecutor(a.parallelo) as ex:
            corpi = list(ex.map(lambda t: scarica(url[t]) if t in url else None, blocco))
        for t, corpo in zip(blocco, corpi):
            if corpo:
                uri = ricomprimi(corpo)
                if uri:
                    cache[t] = uri
        with open(cache_p, "w", encoding="utf-8") as f:
            json.dump(cache, f)
        print("  %d/%d" % (min(i + 30, len(mancano)), len(mancano)), flush=True)

    ancora = [t for t in titoli if t not in cache]
    # raggruppa per tappa, in ordine, sotto il limite
    limite = a.max_mb * 1e6
    per_tappa = {}
    for r in sorted(risultati, key=lambda r: r["numero"]):
        per_tappa.setdefault(r["tappa"], {}).update(
            {c["file"]: cache[c["file"]] for c in r["candidati"] if c["file"] in cache})
    gruppi, corrente, peso = [], [], 0
    for tappa, mini in per_tappa.items():
        p = sum(len(v) for v in mini.values())
        if corrente and peso + p > limite:
            gruppi.append(corrente)
            corrente, peso = [], 0
        corrente.append(tappa)
        peso += p
    if corrente:
        gruppi.append(corrente)
    cartella = os.path.join(QUI, "anno%d" % a.anno)
    os.makedirs(cartella, exist_ok=True)
    for vecchio in os.listdir(cartella):
        if vecchio.startswith("miniature-") and vecchio.endswith(".json"):
            os.remove(os.path.join(cartella, vecchio))
    indice = {}
    for n, tappe in enumerate(gruppi, 1):
        contenuto = {}
        for t in tappe:
            contenuto.update(per_tappa[t])
            indice[t] = "miniature-%d.json" % n
        nome = os.path.join(cartella, "miniature-%d.json" % n)
        with open(nome, "w", encoding="utf-8") as f:
            json.dump(contenuto, f)
        print("miniature-%d.json: tappe %s … %s, %d miniature, %.1f MB" % (
            n, tappe[0], tappe[-1], len(contenuto), os.path.getsize(nome) / 1e6))
    with open(os.path.join(cartella, "miniature-indice.json"), "w", encoding="utf-8") as f:
        json.dump(indice, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("senza miniatura: %d su %d" % (len(ancora), len(titoli)))
    return 0 if not ancora else 1


if __name__ == "__main__":
    sys.exit(main())
