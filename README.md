# BIM Basic

Grundkurs Building Information Modeling nach dem Lernzielkatalog der buildingSMART Foundation. THWS, Prof. Christian Hofmann.

Der Kurs ist eine Website aus Markdown-Dateien. Jede Themenseite ist Skript und Vortragsunterlage zugleich.

## Aufbau

- `docs/` enthält die Themenseiten, je Kursteil ein Ordner.
- `docs/_vorlage.md` beschreibt den Aufbau einer Themenseite.
- `theme/` enthält die Vorlage „Kollisionsprüfung“ (HTML, CSS, JavaScript, Schriften). Das Bild der Startseite liegt in `theme/partials/startbild.html`.
- `hooks/planblatt.py` wandelt Abschnitte, Punkte und Zeichnungen in die Struktur der Vorlage um.
- `werkzeug/` enthält Hilfsprogramme, zum Beispiel für Zeichnungen und PDF-Ausgabe.

## Website lokal bauen

```text
pip install -r requirements.txt
mkdocs serve
```

## Schriften

IBM Plex Sans und IBM Plex Mono (SIL Open Font License 1.1, Bezug über Fontsource) liegen im Ordner `theme/fonts/` und werden von der Website selbst ausgeliefert.

## Website veröffentlichen

Die GitHub Action `.github/workflows/website.yml` baut die Website bei jedem Push auf `main` oder `kurs-entwurf` und veröffentlicht sie über GitHub Pages. Die Studierenden öffnen die Website im Browser und brauchen kein GitHub-Konto. Einmalig ist unter Settings > Pages die Quelle „GitHub Actions“ einzustellen.

## Zwei Kursfassungen

Jede Themenseite trägt im Front Matter `ue` (Umfang in BIM 1) und `foundation` (Termin, Präsenz- und Selbststudienminuten in der Foundation, oder `freiwillig: true`). Der Plankopf zeigt beide Angaben. Die Kursübersicht `docs/index.md` und die Projektaufgabe `docs/projekt/foundation.md` beschreiben die Foundation-Fassung.
