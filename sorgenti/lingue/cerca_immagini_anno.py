"""Cerca su Wikimedia Commons i candidati per le immagini di TUTTE le voci di un
anno (oggi l'anno 1: tappe 1-1 … 1-30, sei lingue, 180 voci).

Perché esiste. Le voci degli oggetti sono state riscritte una per tappa
(`dati/lingue/bozze_150/<SIGLA>.json`, campo `termini_immagine`; l'italiano in
`dati/lingue/cibi_per_tappa.json`, campo `piatto`). I candidati di
`immagini_oggetti.json` (v1/v2) riguardano le voci di prima: non valgono per
queste. Questo script cerca di nuovo, per ogni voce dell'anno, e porta con sé
le scelte provvisorie di Pietro (`scelte_immagini_pietro.json`) **solo se la voce
è rimasta la stessa**: in quel caso vanno confermate, non date per buone.

Regole che riusa da `cerca_immagini_oggetti.py` (non le riscrive):
- licenza libera (`LIB_OK`) e mai non commerciale (`LIB_NO`);
- l'autore si legge con `autore_di`, che guarda tre chiavi (Artist, Credit,
  Attribution). **Un candidato senza autore si scarta**: è la regola del progetto
  (`verifica_immagini_oggetti.py` G5/G8), non una cortesia;
- lo User-Agent dichiara il progetto, come in `cerca_immagini_v2.py`: con uno
  generico Commons risponde 429.

Che cosa fa di diverso:
- fino a 8 candidati per voce, raccolti termine per termine nell'ordine dato (il
  primo termine ha la precedenza) finché sono 8;
- per ogni candidato: titolo, url della pagina, **url del file**, autore,
  licenza, larghezza e altezza;
- pause fra le richieste e **backoff esponenziale** sul 429 (rispetta
  `Retry-After`, e allunga la pausa di base finché le risposte tornano buone);
- **salva dopo ogni voce**: se si interrompe, si rilancia e riparte da dove era.
  Una voce la cui ricerca è fallita per la rete (non perché non c'è niente) non si
  registra come finita e viene ripetuta al lancio successivo.

Termini per voce:
- FE, LA, EN, SI, EL: `termini_immagine` della bozza;
- IT: il piatto senza articolo, poi «piatto + primo luogo», poi i singoli
  luoghi della tappa (il luogo dà la seconda possibilità: se il piatto non ha
  foto, almeno si vede dove si mangia).

Uscita: `dati/lingue/immagini_anno1.json` (versione 1).

Uso:
    python3 sorgenti/lingue/cerca_immagini_anno.py --anno 1
    python3 sorgenti/lingue/cerca_immagini_anno.py --anno 1 --rifai     # da capo
    python3 sorgenti/lingue/cerca_immagini_anno.py --anno 1 --solo-scelte  # nessuna rete:
        # riapplica solo le scelte precedenti al file già prodotto
    opzioni: --pausa 2.5 (secondi di base fra richieste), --max-minuti 50
"""
import argparse
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cerca_immagini_oggetti as base  # noqa: E402
import cerca_immagini_v2 as v2  # noqa: E402  (imposta anche lo User-Agent di progetto)

RADICE = base.RADICE
D = os.path.join(RADICE, "dati", "lingue")
CIBI = os.path.join(D, "cibi_per_tappa.json")
BOZZE = os.path.join(D, "bozze_150")
SCELTE = os.path.join(D, "scelte_immagini_pietro.json")
LINGUE = ("IT", "FE", "LA", "EN", "SI", "EL")
MAX_CANDIDATI = 8
NOTA = ("Proposte, non scelte. Candidati su Wikimedia Commons con licenza libera e "
        "autore dichiarato (i file senza autore sono scartati, regola del progetto), "
        "cercati per le voci attuali di ogni tappa. `scelta_precedente` c'è solo "
        "se la voce è rimasta la stessa di quando Pietro scelse "
        "(dati/lingue/scelte_immagini_pietro.json): è da confermare, non è definitiva. "
        "Le scelte si fanno con sorgenti/lingue/scelta/anno1/ e si registrano poi in "
        "dati/lingue/attestazione_oggetti.json.")


# ---------------------------------------------------------------- rete

class Passo:
    """Pausa di base fra richieste, che si allunga col 429 e si accorcia piano."""
    base = 2.5
    attuale = 2.5
    buone = 0
    ultima = 0.0
    errori_rete = 0  # richieste fallite per sempre nella voce corrente


def aspetta():
    quanto = Passo.attuale * random.uniform(0.9, 1.3)
    resto = Passo.ultima + quanto - time.time()
    if resto > 0:
        time.sleep(resto)
    Passo.ultima = time.time()


def get_paziente(params, tries=8):
    """Come `cerca_immagini_oggetti.get`, ma con pausa e backoff esponenziale."""
    for k in range(tries):
        aspetta()
        try:
            r = urllib.request.Request(
                base.API + "?" + urllib.parse.urlencode(params),
                headers={"User-Agent": base.UA, "Accept": "application/json"})
            with urllib.request.urlopen(r, timeout=60) as f:
                d = json.load(f)
            Passo.buone += 1
            if Passo.buone >= 15 and Passo.attuale > Passo.base:
                Passo.attuale = max(Passo.base, Passo.attuale / 1.25)
                Passo.buone = 0
            return d
        except urllib.error.HTTPError as e:
            Passo.buone = 0
            if e.code in (429, 503):
                try:
                    richiesto = float(e.headers.get("Retry-After") or 0)
                except ValueError:
                    richiesto = 0
                attesa = min(max(richiesto, 15 * 2 ** k), 300)
                Passo.attuale = min(Passo.attuale * 1.5, 20)
                print("   HTTP %d: attendo %.0f s (tentativo %d/%d, pausa di base %.1f s)"
                      % (e.code, attesa, k + 1, tries, Passo.attuale), flush=True)
                time.sleep(attesa)
                continue
            return {"_errore": "HTTP %d" % e.code}
        except Exception as e:  # rete, timeout, JSON non valido
            time.sleep(min(5 * 2 ** k, 120))
    return {"_errore": "insuccesso"}


def candidati_per(termine):
    """Candidati con licenza libera e autore noto per un termine, o None se la
    richiesta è fallita (diverso da: nessun risultato)."""
    d = get_paziente({
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": "filetype:bitmap %s" % termine, "gsrnamespace": "6",
        "gsrlimit": "20", "prop": "imageinfo",
        "iiprop": "extmetadata|url|size", "iiurlwidth": "160",
    })
    if "_errore" in d:
        return None
    pagine = sorted((d.get("query", {}).get("pages", {}) or {}).values(),
                    key=lambda p: p.get("index", 0))
    out = []
    for p in pagine:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {}) or {}

        def val(k):
            return (meta.get(k, {}) or {}).get("value", "") or ""

        lic = re.sub(r"<[^>]+>", " ", val("LicenseShortName")).strip() or val("License")
        if base.LIB_NO.search(lic) or not base.LIB_OK.search(lic):
            continue
        autore = base.autore_di(meta)          # riletto a ogni candidato
        if not autore:                         # regola G5/G8: niente autore, niente candidato
            continue
        titolo = p.get("title", "")
        out.append({
            "file": titolo,
            "titolo": re.sub(r"^File:", "", titolo),
            "url_pagina": ii.get("descriptionurl", ""),
            "url_file": ii.get("url", ""),
            "autore": autore,
            "licenza": lic[:80],
            "data": re.sub(r"<[^>]+>", " ", val("DateTimeOriginal")).strip()[:60],
            "larghezza": ii.get("width"),
            "altezza": ii.get("height"),
            "termine": termine,
        })
    return out


def cerca_voce(termini, fallback_da=None, soglia=3):
    """Fino a 8 candidati, termine per termine. Ritorna (candidati, ok).

    I termini dall'indice `fallback_da` in poi (per l'italiano, i luoghi) si
    usano solo se i precedenti hanno dato meno di `soglia` candidati: la foto di
    un luogo non deve riempire la riga di un piatto che ha già le sue foto."""
    visti, out, ok = set(), [], True
    for k, t in enumerate(termini):
        if len(out) >= MAX_CANDIDATI:
            break
        if fallback_da is not None and k >= fallback_da and len(out) >= soglia:
            break
        c = candidati_per(t)
        if c is None:
            ok = False
            continue
        for x in c:
            if x["file"] not in visti and len(out) < MAX_CANDIDATI:
                visti.add(x["file"])
                out.append(x)
    return out, ok


# ---------------------------------------------------------------- voci

def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def senza_articolo(s):
    return v2.senza_articolo(s.strip())


def voci_anno(anno):
    """Le 6 voci di ogni tappa dell'anno, nell'ordine tappa, lingua."""
    with open(CIBI, encoding="utf-8") as f:
        cibi = {t["tappa"]: t for t in json.load(f)["tappe"]}
    bozze = {}
    for sigla in LINGUE[1:]:
        with open(os.path.join(BOZZE, sigla + ".json"), encoding="utf-8") as f:
            bozze[sigla] = {v["tappa"]: v for v in json.load(f)["voci"]}
    voci = []
    for n in range(1, 31):
        tappa = "%d-%d" % (anno, n)
        for lingua in LINGUE:
            if lingua == "IT":
                t = cibi[tappa]
                luogo = t["luogo"].replace("`", "")
                pezzi = [p.strip() for p in luogo.split(",") if p.strip()]
                piatto = senza_articolo(t["piatto"])
                termini = [piatto]
                if pezzi:
                    termini.append("%s %s" % (piatto, pezzi[0]))
                # un luogo di tre lettere («Po») dà solo rumore
                termini += [p for p in pezzi if len(p) >= 4]
                voci.append({"chiave": "IT-%d-%02d" % (anno, n), "lingua": "IT",
                             "tappa": tappa, "anno": anno, "numero": n,
                             "voce": t["piatto"], "luogo": luogo,
                             "curiosita": t.get("curiosita", ""), "termini": termini})
            else:
                b = bozze[lingua][tappa]
                voci.append({"chiave": "%s-%d-%02d" % (lingua, anno, n), "lingua": lingua,
                             "tappa": tappa, "anno": anno, "numero": n,
                             "voce": b["voce"], "luogo": cibi[tappa]["luogo"].replace("`", ""),
                             "curiosita": b.get("curiosita", ""),
                             "legame": b.get("legame", ""),
                             "termini": list(b["termini_immagine"])})
    return voci


def scelte_precedenti():
    """Chiave nuova -> scelta, con la voce di allora, per i soli anni/lingue che
    il file copre: IT-<anno>-<NN> e <LINGUA>-<NN> (anno 1 per le altre lingue,
    dove il numero era la posizione fra le trenta voci)."""
    with open(SCELTE, encoding="utf-8") as f:
        return {s["chiave"]: s for s in json.load(f)["scelte"]}


def scelta_valida(voce, vecchie):
    """La scelta di Pietro per questa voce, se la voce è rimasta la stessa."""
    if voce["lingua"] == "IT":
        s = vecchie.get(voce["chiave"])
    else:
        s = vecchie.get("%s-%02d" % (voce["lingua"], voce["numero"]))
    if not s or norm(s.get("voce")) != norm(voce["voce"]):
        return None
    out = {"esito": s["esito"], "voce_allora": s["voce"], "quando": s.get("quando", "")}
    if s.get("file"):
        out.update(file=s["file"], licenza=s.get("licenza", ""),
                   autore=s.get("autore", ""), url=s.get("url", ""))
    return out


def applica_scelta(r, vecchie):
    s = scelta_valida(r, vecchie)
    r.pop("scelta_precedente", None)
    if not s:
        return
    if s.get("file"):
        s["tra_i_candidati"] = any(c["file"] == s["file"] for c in r["candidati"])
        if not s["tra_i_candidati"] and s.get("autore"):
            # la scelta di Pietro resta visibile anche se la ricerca nuova non
            # l'ha ritrovata: si aggiunge in coda, dichiarata
            r["candidati"].append({
                "file": s["file"], "titolo": re.sub(r"^File:", "", s["file"]),
                "url_pagina": s.get("url", ""), "url_file": "", "autore": s["autore"],
                "licenza": s.get("licenza", ""), "data": "", "larghezza": None,
                "altezza": None, "termine": "(scelta precedente)",
                "solo_scelta_precedente": True})
    r["scelta_precedente"] = s


# ---------------------------------------------------------------- uscita

def salva(percorso, anno, risultati):
    esito = {"versione": 1, "data": time.strftime("%Y-%m-%d"), "anno": anno,
             "nota": NOTA, "risultati": risultati}
    tmp = percorso + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(esito, f, ensure_ascii=False, indent=1)
    os.replace(tmp, percorso)  # mai un file a metà


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--anno", type=int, required=True)
    ap.add_argument("--rifai", action="store_true", help="ignora il file già prodotto")
    ap.add_argument("--solo-scelte", action="store_true", help="nessuna rete")
    ap.add_argument("--pausa", type=float, default=2.5)
    ap.add_argument("--max-minuti", type=float, default=0)
    a = ap.parse_args()
    if a.anno != 1:
        print("per ora solo l'anno 1: le bozze degli altri anni sono quelle in "
              "bozze_150/ ma non sono ancora rivedute", file=sys.stderr)
        return 2
    Passo.base = Passo.attuale = a.pausa
    uscita = os.path.join(D, "immagini_anno%d.json" % a.anno)
    voci = voci_anno(a.anno)
    vecchie = scelte_precedenti()

    fatti = {}
    if os.path.exists(uscita) and not a.rifai:
        with open(uscita, encoding="utf-8") as f:
            fatti = {r["chiave"]: r for r in json.load(f)["risultati"]}

    risultati = []
    fine = time.time() + a.max_minuti * 60 if a.max_minuti else None
    for i, v in enumerate(voci, 1):
        r = fatti.get(v["chiave"])
        # una voce già cercata vale solo se la voce e i termini sono gli stessi
        if r and r.get("voce") == v["voce"] and r.get("termini") == v["termini"] \
                and r.get("stato") == "cercata":
            applica_scelta(r, vecchie)
            risultati.append(r)
            continue
        if a.solo_scelte or (fine and time.time() > fine):
            r = dict(v, candidati=[], stato="da_cercare")
            applica_scelta(r, vecchie)
            risultati.append(r)
            continue
        cand, ok = cerca_voce(v["termini"],
                              fallback_da=2 if v["lingua"] == "IT" else None)
        r = dict(v, candidati=cand,
                 stato="cercata" if (ok or cand) else "da_cercare")
        if not ok and cand:
            r["nota_ricerca"] = "qualche termine non ha risposto: ripetere con --rifai se serve"
        applica_scelta(r, vecchie)
        risultati.append(r)
        print("%3d/%d %-11s %-38s %d candidati%s" % (
            i, len(voci), v["chiave"], v["voce"][:38], len(cand),
            "  [scelta precedente]" if r.get("scelta_precedente") else
            ("" if r["stato"] == "cercata" else "  [RETE: da ripetere]")), flush=True)
        salva(uscita, a.anno, risultati + [
            fatti.get(x["chiave"]) or dict(x, candidati=[], stato="da_cercare")
            for x in voci[i:]])
    salva(uscita, a.anno, risultati)

    cerc = [r for r in risultati if r["stato"] == "cercata"]
    con = sum(1 for r in cerc if r["candidati"])
    print("\nvoci %d, cercate %d, con candidati %d, senza %d, da ripetere %d, "
          "scelte precedenti valide %d" % (
              len(risultati), len(cerc), con, len(cerc) - con,
              len(risultati) - len(cerc),
              sum(1 for r in risultati if r.get("scelta_precedente"))))
    print("scritto:", os.path.relpath(uscita, RADICE))
    return 0 if len(cerc) == len(risultati) else 1


if __name__ == "__main__":
    sys.exit(main())
