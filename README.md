# BIM Basic

Grundkurs Building Information Modeling nach dem Lernzielkatalog der buildingSMART Foundation. THWS, Prof. Christian Hofmann.

Der Kurs ist eine Website aus Markdown-Dateien. Jede Themenseite ist Skript und Vortragsunterlage zugleich.

## Aufbau

- `docs/` enthält die Themenseiten, je Kursteil ein Ordner.
- `docs/_vorlage.md` beschreibt den Aufbau einer Themenseite.
- `theme/` enthält die Planblatt-Vorlage (HTML, CSS, JavaScript, Schriften).
- `hooks/planblatt.py` wandelt Abschnitte, Punkte und Zeichnungen in die Struktur der Vorlage um.
- `werkzeug/` enthält Hilfsprogramme, zum Beispiel für Zeichnungen und PDF-Ausgabe.

## Website lokal bauen

```text
pip install -r requirements.txt
mkdocs serve
```

## Schriften

Barlow und Barlow Semi Condensed (SIL Open Font License 1.1) liegen im Ordner `theme/fonts/` und werden von der Website selbst ausgeliefert.
