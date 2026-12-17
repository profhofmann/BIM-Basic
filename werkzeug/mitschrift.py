"""PDF zum Mitschreiben für jede Themenseite einer gebauten Kursform-Website.

Aufruf: python3 werkzeug/mitschrift.py site-kurzform
Schreibt neben jede Themenseite NAME.html die Datei NAME-mitschrift.pdf
(Druckansicht ?druck=mitschrift: alle Punkte offen, Notizspalte rechts).
Die Kursform-Websites enthalten weder Musterlösungen noch Prüfvermerke,
deshalb enthalten auch die PDFs keine. Voraussetzung: Google Chrome unter
CHROME oder /usr/bin/google-chrome.
"""
import os
import pathlib
import subprocess
import sys

chrome = os.environ.get("CHROME", "/usr/bin/google-chrome")
wurzel = pathlib.Path(sys.argv[1]).resolve()
anzahl = 0
for seite in sorted(wurzel.glob("*/*.html")):
    if 'class="themenseite' not in seite.read_text(encoding="utf-8"):
        continue
    ziel = seite.with_name(seite.stem + "-mitschrift.pdf")
    subprocess.run(
        [chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
         "--virtual-time-budget=5000", f"--print-to-pdf={ziel}",
         seite.as_uri() + "?druck=mitschrift"],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120,
    )
    if not ziel.exists() or ziel.stat().st_size < 1000:
        sys.exit(f"PDF fehlt oder ist leer: {ziel}")
    anzahl += 1
    print("geschrieben:", ziel.relative_to(wurzel))
print(anzahl, "PDFs")
