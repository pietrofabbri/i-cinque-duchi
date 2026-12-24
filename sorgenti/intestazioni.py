#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le intestazioni YAML dei documenti: si leggono davvero?

Un valore che contiene «: » (due punti e spazio) senza virgolette non e' YAML
valido: chi legge l'intestazione con un parser vero, come il grafo di `2b`, si
ferma o ricava un titolo sbagliato. I controlli di questo progetto cercano i
campi riga per riga e non se ne accorgono.

Uso:
    python3 sorgenti/intestazioni.py                  # controlla docs/*.md
    python3 sorgenti/intestazioni.py --correggi       # mette le virgolette dove servono
    python3 sorgenti/intestazioni.py --confronta REF  # il corpo e' quello del commit REF, byte per byte,
                                                      # e i valori dell'intestazione sono gli stessi
    python3 sorgenti/intestazioni.py --motore DIR     # legge i documenti con il motore di 2b (DIR = 2b/.github)
    python3 sorgenti/intestazioni.py --prova          # inietta i difetti e pretende di vederli

Serve PyYAML (`pip install pyyaml`); il gioco e la sua costruzione non lo usano.
"""
import glob
import os
import re
import subprocess
import sys

try:
    import yaml
except ImportError:
    raise SystemExit("serve PyYAML: pip install pyyaml")

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMPO = re.compile(r"^([^\s:#-][^:]*): (.*\S)\s*$")


def dividi(dati):
    """(intestazione, corpo) in byte. Il corpo comincia subito dopo la riga `---` di chiusura."""
    m = re.match(rb"---\n(.*?\n)---\n", dati, re.S)
    if not m:
        raise ValueError("nessuna intestazione")
    return m.group(1), dati[m.end():]


def campi_grezzi(intest):
    """[(campo, valore com'e' scritto)], doppioni compresi."""
    righe = intest.decode("utf-8").split("\n")
    return [(m.group(1), m.group(2)) for m in map(CAMPO.match, righe) if m]


def tra_virgolette(grezzo):
    """Vero se l'intero valore e' tra virgolette YAML (non se comincia soltanto con una)."""
    if grezzo[:1] not in "\"'":
        return False
    try:
        return isinstance(yaml.safe_load(grezzo), str)
    except yaml.YAMLError:
        return False


def scalare(grezzo):
    """Il testo che chi scrive intende: senza le virgolette, se ci sono."""
    return yaml.safe_load(grezzo) if tra_virgolette(grezzo) else grezzo


def difetti(intest):
    fuori = []
    try:
        yaml.safe_load(intest.decode("utf-8"))
    except yaml.YAMLError as e:
        riga = e.problem_mark.line + 2 if getattr(e, "problem_mark", None) else 0
        fuori.append("riga %d: YAML non valido (%s)" % (riga, getattr(e, "problem", e)))
    visti = set()
    for campo, grezzo in campi_grezzi(intest):
        if campo in visti:
            fuori.append("campo ripetuto: %s" % campo)
        visti.add(campo)
        if not tra_virgolette(grezzo) and da_virgolettare(grezzo):
            fuori.append("campo %s: YAML non ne ricava il testo scritto" % campo)
    return fuori


def da_virgolettare(grezzo):
    """Vero se YAML non restituisce il testo com'e'. Numeri e date vanno bene."""
    try:
        v = yaml.safe_load("x: " + grezzo)["x"]
    except yaml.YAMLError:
        return True
    return isinstance(v, (dict, list)) or v is None or (isinstance(v, str) and v != grezzo)


def virgolette(testo):
    if '"' not in testo and "\\" not in testo:
        return '"%s"' % testo
    return "'%s'" % testo.replace("'", "''")


def correggi(dati):
    intest, corpo = dividi(dati)
    righe = []
    for riga in intest.decode("utf-8").split("\n"):
        m = CAMPO.match(riga)
        if m and not tra_virgolette(m.group(2)) and da_virgolettare(m.group(2)):
            riga = "%s: %s" % (m.group(1), virgolette(m.group(2)))
        righe.append(riga)
    return b"---\n" + "\n".join(righe).encode("utf-8") + b"---\n" + corpo


def documenti():
    return sorted(glob.glob(os.path.join(RADICE, "docs", "*.md")))


def leggi(p):
    with open(p, "rb") as f:
        return f.read()


def controlla():
    rossi = 0
    for p in documenti():
        for d in difetti(dividi(leggi(p))[0]):
            rossi += 1
            print("   %s: %s" % (os.path.relpath(p, RADICE), d))
    print("== intestazioni: %d documenti, %d difetti" % (len(documenti()), rossi))
    return rossi


def confronta(ref):
    rossi = cambiati = 0
    elenco = subprocess.check_output(["git", "ls-tree", "--name-only", ref, "docs/"], cwd=RADICE, text=True).split("\n")
    elenco = [n for n in elenco if n.endswith(".md")]
    ora = [os.path.relpath(p, RADICE) for p in documenti()]
    if sorted(elenco) != ora:
        print("   l'elenco dei documenti e' cambiato: %s" % sorted(set(elenco) ^ set(ora)))
        rossi += 1
    for nome in sorted(set(elenco) & set(ora)):
        prima_i, prima_c = dividi(subprocess.check_output(["git", "show", "%s:%s" % (ref, nome)], cwd=RADICE))
        dopo_i, dopo_c = dividi(leggi(os.path.join(RADICE, nome)))
        cambiati += prima_i != dopo_i
        if prima_c != dopo_c:
            rossi += 1
            print("   %s: IL CORPO E' CAMBIATO" % nome)
        prima = [(k, scalare(v)) for k, v in campi_grezzi(prima_i)]
        dopo = [(k, scalare(v)) for k, v in campi_grezzi(dopo_i)]
        if prima != dopo:
            tolti = [c for c in prima if c not in dopo]
            aggiunti = [c for c in dopo if c not in prima]
            print("   %s: %d campi prima, %d dopo; valori spariti: %s; valori nuovi: %s"
                  % (nome, len(prima), len(dopo), tolti or "nessuno", aggiunti or "nessuno"))
    print("== confronto con %s: %d documenti, %d intestazioni toccate, %d corpi diversi o file mancanti"
          % (ref, len(elenco), cambiati, rossi))
    return rossi


def motore(cartella):
    sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.abspath(cartella))
    from kg.estrai import RE_FRONTMATTER, frontmatter
    rossi = 0
    for p in documenti():
        testo = leggi(p).decode("utf-8")
        meta, _, _ = frontmatter(testo)
        attesi = {k: scalare(v) for k, v in campi_grezzi(dividi(leggi(p))[0])}
        try:
            # Il motore ha un ripiego che nasconde l'errore: qui si pretende la lettura diretta.
            yaml.safe_load(RE_FRONTMATTER.match(testo).group(1))
            diretto = True
        except yaml.YAMLError:
            diretto = False
        if not diretto or meta.get("titolo") != attesi["titolo"] or not set(attesi) <= set(meta):
            rossi += 1
            print("   %s: letto male, titolo ricavato: %r" % (os.path.relpath(p, RADICE), meta.get("titolo")))
    print("== motore di 2b: %d documenti, %d letti male" % (len(documenti()), rossi))
    return rossi


def prova():
    corpo = b"\n# T\n\nnota: a: b\n---\nfine senza a capo"
    casi = [("due punti nel titolo", "titolo: \"Il\" gioco dell'Orco: prova\n", True),
            ("cancelletto", "titolo: prova\nfonte: la n. #3 e la #4\n", True),
            ("campo ripetuto", "titolo: a\ndata: 2026-01-01\ndata: 2026-01-02\n", False),
            ("graffa non chiusa", "titolo: {a\n", True)]
    for nome, intest, riparabile in casi:
        dati = b"---\n" + intest.encode() + b"---\n" + corpo
        assert difetti(dividi(dati)[0]), "difetto non visto: " + nome
        nuovo = correggi(dati)
        assert dividi(nuovo)[1] == corpo, "corpo toccato: " + nome
        prima = [(k, v) for k, v in campi_grezzi(intest.encode())]
        dopo = [(k, scalare(v)) for k, v in campi_grezzi(dividi(nuovo)[0])]
        assert prima == dopo, "valore cambiato: " + nome
        assert bool(difetti(dividi(nuovo)[0])) != riparabile, "correzione sbagliata: " + nome
        assert correggi(nuovo) == nuovo, "la seconda correzione cambia ancora: " + nome
        print("   visto: %s" % nome)
    assert not difetti(b'titolo: "a: b"\nversione: 0.3\ndata: 2026-10-01\n'), "falso allarme"
    print("== prova: %d difetti visti, nessun falso allarme" % len(casi))
    return 0


def main(arg):
    if arg[:1] == ["--prova"]:
        return prova()
    if arg[:1] == ["--confronta"] and len(arg) == 2:
        return confronta(arg[1])
    if arg[:1] == ["--motore"] and len(arg) == 2:
        return motore(arg[1])
    if arg[:1] == ["--correggi"]:
        for p in documenti():
            prima = leggi(p)
            dopo = correggi(prima)
            if dopo != prima:
                with open(p, "wb") as f:
                    f.write(dopo)
                print("   corretto: %s" % os.path.relpath(p, RADICE))
    elif arg:
        raise SystemExit(__doc__)
    return controlla()


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
