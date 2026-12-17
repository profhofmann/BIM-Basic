---
title: Vorlage für Themenseiten
---
# Vorlage für Themenseiten

Jede Themenseite ist Skript und Vortragsunterlage zugleich. Die Schaltfläche „Vortrag starten“ zeigt die Seite Abschnitt für Abschnitt. Die Punkte eines Abschnitts klappen nacheinander auf. Separate Foliensätze entfallen.

Musterseite ist `docs/a-grundlagen/01-vom-plan-zum-informationsmodell.md`.

## Grundsätze

- Eine Überschrift der Ebene 2 beginnt einen Abschnitt. Im Vortrag ist ein Abschnitt eine Folie.
- Ein Punkt ist eine Aussage als ganzer Satz mit zwei bis vier Sätzen Erläuterung. Im Vortrag ist ein Punkt ein Schritt.
- Ein Abschnitt enthält drei bis fünf Punkte. Mehr Punkte passen im Vortrag nicht auf einen Bildschirm.
- Die Aussage eines Punkts ist der Satz, der auf einer Folie stünde. Die Erläuterung ist der Text, den Sie dazu sprechen.
- Es gelten die Sprachregeln des Kurses: Anrede „Sie“, vollständige Sätze, ein Gedanke je Satz, Fachbegriffe bei der ersten Nennung erklären.

## Dateien und Ordner

- Themenseiten heißen `NN-kurztitel.md` und liegen im Ordner ihres Kursteils: `a-grundlagen`, `b-informationsmanagement`, `c-openbim`, `d-organisation`, `e-anwendungen`, `f-pruefung`.
- Fotoreihe mit Jahreszahlen: Bilder liegen im Ordner `bilder` des Kursteils. Mehrere Bilder der Form `![Beschreibung](bilder/01-rechner-1961.jpg "1961"){.zeitbild}` stehen in einem Absatz, darunter folgt die Zeile `{: .bildreihe }`. Der Titel in Anführungszeichen erscheint als Bildunterschrift. Für jedes Foto muss die Quelle und das Nutzungsrecht geklärt sein, weil die Website öffentlich ist.
- Angezeigt wird die Nummer Teil.Seite.Abschnitt, zum Beispiel B.1.3. Die Seiten zählen je Teil neu. Der Hook bildet die Nummer aus `teil`, `seite` und `seite_label`. Im Quelltext bleiben die laufenden Nummern stehen: „Seite 05“, „Seiten 06 und 07“, „Übung 07a“ und „## 2 Titel“ werden beim Bauen umgeschrieben. Verweise auf Folien, Decks, AwF oder Abgaben bleiben unverändert.
- Die Navigation entsteht aus den Dateinamen. In `mkdocs.yml` wird kein `nav`-Abschnitt gepflegt.
- Zeichnungen liegen als SVG im Ordner `abb/` neben der Seite, Screenshots im Ordner `bilder/`, Dateien zum Herunterladen im Ordner `unterlagen/`.
- `mkdocs.yml`, `theme/` und `hooks/` gehören zur Vorlage. Änderungen daran wirken auf alle Seiten.

## Kopfdaten

Die Kopfdaten stehen als YAML am Anfang der Datei. Aus ihnen entstehen Plankopf, Ablaufleiste, Quiz, Legende und Quellenliste.

```yaml
---
title: Vom Plan zum Informationsmodell
teil: A
teil_titel: Grundlagen
seite: 1
ue: 2
foundation: {termin: 1, praesenz: 20, selbststudium: 35, hinweis: "Was in der Foundation in Präsenz bleibt und was ins Selbststudium geht"}
einleitung: >-
  Zwei bis drei Sätze, die sagen, worum es geht.
zeichnung: abb/01-linie-koerper-objekt.svg
lernziele:
  - {lo: "1.2", text: "BIM nach VDI 2552 Blatt 2 definieren."}
ablauf:
  - {start: 0, dauer: 10, titel: Einstieg}
  - {start: 10, dauer: 50, titel: Inhalt}
  - {start: 60, dauer: 15, titel: Übung 01, art: uebung}
  - {start: 75, dauer: 15, titel: Quiz}
unterlagen:
  - {titel: "Übungsblatt (PDF)", datei: "unterlagen/01-uebungsblatt.pdf"}
quiz_zeit: 75
quiz:
  - lo: "1.2"
    frage: Wie ordnet VDI 2552 Blatt 2 den Begriff BIM ein?
    antworten:
      - {text: "Als Software.", rueck: "Software ist das Werkzeug."}
      - {text: "Als Methodik.", richtig: true, rueck: "Die Definition nennt außerdem das gemeinsam genutzte Modell."}
begriffe:
  - {begriff: CAD, text: "Rechnergestütztes Zeichnen und Konstruieren."}
quellen:
  - {text: "VDI 2552 Blatt 2", pruefen: "Ausgabestand zu prüfen"}
  - {text: "LOF-bSI-Basis-D 4.1", url: "https://example.org"}
---
```

- `seite` macht die Datei zur Themenseite. Seiten ohne `seite` erscheinen als einfache Textseite.
- Der Text eines Lernziels steht im Infinitiv unter der Zeile „Am Ende dieser Einheit“ (Beispiel: „die vier Bausteine der BIM-Definition erklären“).
- Überschriften, Seitentitel und Beschriftungen enthalten keine persönliche Ansprache („Den Fehler finden“ statt „Finden Sie den Fehler“). Die Anrede „Sie“ steht nur im Fließtext und in Aufgaben. Das Feld `lo` nennt das Lernziel der buildingSMART Foundation und darf fehlen.
- Die Summe der Dauern im Ablauf entspricht `ue` mal 45 Minuten.
- Zeitangaben stehen nur im 5-Minuten-Raster und mit „ca.“. Die Website zeigt keine Startminuten. Teilaufgaben einer Übung erhalten keine eigene Zeit, nur die Übung als Ganzes in `data-dauer`.
- `foundation` nennt Termin, Präsenz- und Selbststudienzeit in der Foundation im 5-Minuten-Raster oder `freiwillig: true`.
- Jede Quizfrage hat genau eine Antwort mit `richtig: true`. Jede Antwort hat eine Rückmeldung in `rueck`.
- `zeichnung`, `unterlagen`, `begriffe` und `quellen` dürfen fehlen.

## Abschnitt

```markdown
## 1 Vom Zeichenstift zum Informationsmodell {data-zeit="10" data-art="Inhalt"}
```

`data-zeit` ist die Startminute des Abschnitts. `data-art` ist Einstieg, Inhalt, Beispiel oder Übung. Beide Angaben erscheinen am Blattrand. Unter der Überschrift darf ein kurzer Absatz stehen, der immer sichtbar ist.

## Punkt

```markdown
??? punkt "Im Bauwerksinformationsmodell sind Bauteile und Räume Objekte mit Eigenschaften."
    Ein Objekt trägt Eigenschaften, zum Beispiel Material oder Dicke.
    Aus diesen Eigenschaften leitet die Software Mengen und Pläne ab.
```

Der Inhalt eines Punkts ist um vier Leerzeichen eingerückt. Er darf Absätze, eine Tabelle, ein Zitat und eine Zeichnung enthalten.

## Praxisproblem

Ein Praxisproblem zeigt einen typischen Fehler aus Projekten und Werkzeugen, zum Beispiel ein Modell in falscher Lage. Es ist ein Punkt mit der Zusatzklasse `praxis`. Die Aussage beginnt mit „Praxisproblem:“. Der Inhalt folgt der Gliederung Befund, Ursache, Abhilfe.

```markdown
??? punkt praxis "Praxisproblem: Das Fachmodell der TGA liegt 300 km neben dem Architekturmodell."
    **Befund.** Im Koordinationsmodell erscheint das Fachmodell nicht am Gebäude.

    **Ursache.** Die Modelle verwenden unterschiedliche Projektnullpunkte.

    **Abhilfe.** Der BAP legt Projektnullpunkt und Koordinatensystem fest. Jede Fachplanung prüft die Lage vor der ersten Lieferung.
```

## Zeichnung

```markdown
    ![Alternativtext, der den Inhalt der Zeichnung in einem Satz beschreibt.](abb/01-grundriss.svg){.abb}
```

- Die Zeichnung steht als eigener Absatz. Die Vorlage bettet das SVG in die Seite ein. In einem Punkt steht sie rechts neben dem Text.
- `{.abb .breit}` setzt die Zeichnung über die volle Breite.
- Das SVG hat eine `viewBox` von etwa 520 Einheiten Breite (volle Breite: 960) und `font-size="14"`. Es enthält keine Leerzeilen.
- Die Kopfzeichnung (`zeichnung` in den Kopfdaten) hat eine `viewBox` von etwa 735 Einheiten Breite und 250 Einheiten Höhe. Eine breitere `viewBox` verkleinert Schrift und Linien im Titelfeld.
- Ein Lernziel ohne `lo` ist zulässig. Der Plankopf nennt jede LO-Nummer einmal.
- Das SVG verwendet die Klassen der Vorlage statt eigener Farben und Schriften: Linien `z-linie`, `z-duenn`, `z-dick`, `z-strich`, `z-hilfs`, `z-rot`. Flächen `f-papier`, `f-hauch`, `f-1`, `f-2`, `f-3`, `f-tusche`, `f-rot`, `f-rot-hell`. Text `z-fett`, `z-eng`, `z-klein`, `z-rot-t`, `z-weiss`.
- Rot kennzeichnet genau das, worauf die Aussage des Punkts zielt.
- Elemente mit `class="schritt"` erscheinen im Vortrag nacheinander.
- `werkzeug/zeichnungen_01.py` zeigt, wie die Zeichnungen der Musterseite erzeugt werden.

Screenshots aus Revit, Solibri, Dalux, Plannerly oder NOVA AVA werden als normales Bild eingefügt:

```markdown
    ![Solibri zeigt die Kollision zwischen Schacht und Unterzug.](bilder/08-solibri-kollision.png)
```

## Übung und Musterlösung

```markdown
## Übung 01: Definitionen von BIM vergleichen {.uebung data-zeit="60" data-art="Übung" data-dauer="ca. 15 min, Einzelarbeit"}

Die Übung prüft Lernziel 1.2.

??? punkt "Material: zwei Definitionen von BIM"
    Text des Materials.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Nennen Sie … | Je ein Wort aus A und B |

??? punkt loesung "Musterlösung"
    **Teil a.** Lösung zu Teil a.
```

- Jede Teilaufgabe beginnt mit einem Operator und hat genau ein prüfbares Ergebnis.
- Die Musterlösung folgt exakt den Teilaufgaben. Sie bleibt zugeklappt, bis sie angeklickt wird.
- Die Adresse der Seite mit dem Zusatz `?druck=uebung` zeigt das Übungsblatt ohne Musterlösung und mit Antwortfeldern. Der Zusatz `?druck=1` zeigt die ganze Seite mit allen Punkten aufgeklappt. Beide Ansichten lassen sich als PDF drucken.

## Prüfvermerk

Nicht verifizierte Normen, Zahlen und Quellen erhalten einen Prüfvermerk:

```markdown
<span class="pruefen">Wortlaut am Normtext zu prüfen</span>
```

Prüfvermerke, Prüfangaben an Quellen (`pruefen:`) und Planungshinweise (`foundation.hinweis`) sind interne Vermerke. Der Hook entfernt sie beim Bauen aus Kurzform und Langform. Die Gesamtfassung zeigt sie. Die Sammelliste für Lehrende erzeugt `python3 werkzeug/vorbehalte.py ZIEL.md`. Interne Hinweise an Lehrende, Planungsvorbehalte und Bearbeitungsvermerke stehen nie als normaler Text auf einer Seite, sondern immer als Prüfvermerk.

## Website bauen

```text
pip install -r requirements.txt
mkdocs serve
```

`mkdocs build` bricht ab, wenn ein Verweis oder eine Zeichnung fehlt.
