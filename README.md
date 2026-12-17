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
mkdocs serve                              # Gesamtfassung für Lehrende
mkdocs serve -f mkdocs-kurzform.yml       # Kurzform (drei Termine)
mkdocs serve -f mkdocs-langform.yml       # Langform (BIM 1, Semester)
```

## Schriften

IBM Plex Sans und IBM Plex Mono (SIL Open Font License 1.1, Bezug über Fontsource) liegen im Ordner `theme/fonts/` und werden von der Website selbst ausgeliefert.

## Website veröffentlichen

Die GitHub Action `.github/workflows/website.yml` baut bei jedem Push auf `main` oder `kurs-entwurf` die Kurzform und die Langform und veröffentlicht sie über GitHub Pages unter `/kurzform/` und `/langform/`. Die Stammadresse zeigt nur einen Hinweis auf den Link der Lehrperson. Die Studierenden öffnen die Website im Browser und brauchen kein GitHub-Konto. Einmalig ist unter Settings > Pages die Quelle „GitHub Actions“ einzustellen.

## Kurzform und Langform

Aus demselben Bestand entstehen zwei getrennte Websites. Studierende sehen jeweils nur ihre Kursform.

- Jede Themenseite trägt im Front Matter `ue` (Umfang in der Langform) und `foundation` (Termin, Präsenz- und Selbststudienminuten in der Kurzform, oder `freiwillig: true`).
- `mkdocs-kurzform.yml` und `mkdocs-langform.yml` setzen `extra.kursform` auf `kurz` oder `lang`. Der Hook macht dann `docs/kurzform.md` oder `docs/langform.md` zur Startseite und lässt die andere Übersicht weg. Die Langform enthält `docs/projekt/foundation.md` nicht.
- Ein Absatz mit der Zeile `{: .nur-kurz }` oder `{: .nur-lang }` direkt darunter erscheint nur in dieser Kursform.
- Die Gesamtfassung (`mkdocs.yml`) zeigt beide Übersichten und auf jeder Themenseite einen Umschalter. Sie ist für Lehrende gedacht.
