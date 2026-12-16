"""Sammelt interne Vermerke aus docs/ in einer Liste für Lehrende.

Erfasst werden Prüfvermerke (<span class="pruefen">), Prüfangaben an Quellen
(pruefen:) und Planungshinweise (foundation.hinweis). Die öffentlichen Seiten
zeigen diese Vermerke nicht (hooks/planblatt.py, _interne_vermerke).

Aufruf: python3 werkzeug/vorbehalte.py ZIELDATEI.md
"""
import glob
import os
import re
import sys

import yaml

SPAN = re.compile(r'<span class="pruefen">([^<]*)</span>')
KOPF = re.compile(r"^---\n(.*?)\n---\n", re.S)


def seiten(docs):
    for pfad in sorted(glob.glob(os.path.join(docs, "**", "*.md"), recursive=True)):
        if os.path.basename(pfad).startswith("_"):
            continue
        yield pfad


def main(ziel):
    docs = os.path.join(os.path.dirname(__file__), "..", "docs")
    zeilen = ["# Interne Vermerke der Kursseiten", "",
              "Automatisch erzeugt aus dem Branch kurs-entwurf (werkzeug/vorbehalte.py). "
              "Diese Vermerke erscheinen nicht auf den öffentlichen Seiten.", ""]
    gesamt = 0
    for pfad in seiten(docs):
        text = open(pfad, encoding="utf-8").read()
        rel = os.path.relpath(pfad, docs)
        eintraege = []
        kopf = KOPF.match(text)
        if kopf:
            try:
                meta = yaml.safe_load(kopf.group(1)) or {}
            except yaml.YAMLError:
                meta = {}
            f = meta.get("foundation")
            if isinstance(f, dict) and f.get("hinweis"):
                eintraege.append(f"Planungshinweis Kurzform: {f['hinweis']}")
            for q in meta.get("quellen") or []:
                if isinstance(q, dict) and q.get("pruefen"):
                    eintraege.append(f"Quelle „{q.get('text', '')}“: {q['pruefen']}")
        abschnitt = "Kopf"
        for zeile in text.splitlines():
            if zeile.startswith("## "):
                abschnitt = re.sub(r"\s*\{.*\}\s*$", "", zeile[3:])
            elif zeile.startswith('??? punkt'):
                pass
            for t in SPAN.finditer(zeile):
                eintraege.append(f"{abschnitt}: {t.group(1)}")
        if eintraege:
            zeilen += [f"## {rel}", ""] + [f"- {e}" for e in eintraege] + [""]
            gesamt += len(eintraege)
    zeilen.insert(4, f"Anzahl: {gesamt}\n")
    with open(ziel, "w", encoding="utf-8") as f:
        f.write("\n".join(zeilen))
    print(gesamt)


if __name__ == "__main__":
    main(sys.argv[1])
