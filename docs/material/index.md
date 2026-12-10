---
title: Übungsmaterial Seiten 02 bis 08
---
# Übungsmaterial Seiten 02 bis 08

Diese Seite beschreibt das Material, das die Übungen der Seiten 02 bis 08 voraussetzen. Kurs und Projektaufgabe verwenden dasselbe Lehrprojekt. Die IFC-Modelle erzeugt das Skript `werkzeug/material_02_08.py`. Dalux-Projekt, Plannerly-Projekt und Solibri-Prüfung richtet die Lehrperson nach den folgenden Angaben ein.

## Lehrprojekt

| Angabe | Festlegung |
| --- | --- |
| Projekt | Neubau einer Grundschule mit Sporthalle, Landkreis (fiktiv) |
| Projektkürzel | GS |
| Koordinatensystem | EPSG:25832 (ETRS89 / UTM Zone 32N), Höhen DHHN2016 |
| Projektbasispunkt | E 566 500,000 / N 5 517 800,000 / H 245,500 |
| Projektnullpunkt im Modell | Schnittpunkt Achse A/1, OK FFB EG = ±0,00 = 245,50 m ü. NHN |
| Prüfwürfel | 1 × 1 × 1 m von (−1, −1, 0) bis (0, 0, 1), IfcBuildingElementProxy, ObjectType Pruefwuerfel |
| Benennung | Projekt-Urheber-Bereich-Ebene-Typ-Disziplin-Nummer, zum Beispiel GS-ARC-ZZ-ZZ-M3-A-0001.ifc |
| Status und Revision | nur als Metadaten in der CDE, nicht im Dateinamen |

Die Benennung lehnt sich an ISO 19650-2 und den britischen nationalen Anhang an. <span class="pruefen">Für Deutschland zu prüfen</span>

## IFC-Modelle

Die Modelle sind Lehrmodelle mit stark vereinfachter Geometrie im Format IFC 4. Sie lassen sich in Dalux, Solibri und jedem IFC-Viewer öffnen.

| Datei | Inhalt | Verwendet in |
| --- | --- | --- |
| [GS-ARC-ZZ-ZZ-M3-A-0001.ifc](modelle/GS-ARC-ZZ-ZZ-M3-A-0001.ifc) | EG und 1. OG, Außen- und Flurwände, Decken, 16 Räume mit Raumnummer, Nutzungsart nach DIN 277 und Bodenbelag, 8 Türen, Prüfwürfel | Seite 02 Teil d, Seite 03, Seite 08 |
| [GS-TWP-ZZ-ZZ-M3-S-0001.ifc](modelle/GS-TWP-ZZ-ZZ-M3-S-0001.ifc) | Stützen, Decke über 1. OG, Unterzug Achse C–D mit 450 mm Höhe, Prüfwürfel | Seite 03, Seite 08 |
| [GS-TGA-ZZ-ZZ-M3-M-0001.ifc](modelle/GS-TGA-ZZ-ZZ-M3-M-0001.ifc) | Zuluftkanal 800 × 500 mm im 1. OG quer zum Unterzug, Lüftungsgerät RLT-01 mit Hersteller, Typ und Wartungsintervall, drei Brandschutzklappen, eine davon ohne Wartungsintervall, Prüfwürfel | Seite 03, Seite 06 |
| [fehlerbild-lage/GS-TGA-ZZ-ZZ-M3-M-0001.ifc](modelle/fehlerbild-lage/GS-TGA-ZZ-ZZ-M3-M-0001.ifc) | Wie das TGA-Modell, aber mit den Landeskoordinaten in den Bauteilkoordinaten und einer IfcMapConversion mit 0/0/0. Das Modell liegt rund 5.500 km vom Gebäude entfernt. | Seite 03 Praxisproblem, Seite 08 Übung |

Erwartete Befunde der Kollisionsprüfung mit dem richtigen TGA-Modell:

- Zuluftkanal gegen Unterzug Achse C–D: Überschneidung 350 mm in der Höhe (UK Unterzug +6,50, OK Kanal +6,85). Dies ist die Kollision aus Übung 03.
- Zuluftkanal gegen Flurwand und Brandschutzklappen gegen Flurwand: Wanddurchführungen ohne Aussparung. Diese Treffer gehören zur Schlitz- und Durchbruchsplanung und dürfen in der Vorführung als Ausblick genannt werden.

Mit dem TGA-Modell aus `fehlerbild-lage` meldet die Prüfung keine Kollision. Die Prüfwürfel von ARC und TGA liegen nicht deckungsgleich.

## Dalux-Übungsprojekt

Die Lehrperson legt je Gruppe ein Dalux-Projekt an. Die Studierenden erhalten Administratorrechte, weil nur Administratoren Dateibereiche, Status und Gruppen einrichten können. Grundlage ist die Dalux-Anleitung für Lehrende aus BIM 2 (-09.0-).

| Einstellung | Festlegung |
| --- | --- |
| Lizenz | Dalux Box Pro für den Dateibereich Shared files. Ohne Box Pro bildet ein Ordner 02_SHARED den Bereich nach. |
| Dateibereiche | Files (in Bearbeitung), Shared files (geteilt), Published files (veröffentlicht). Archivierte Stände bleiben als Versionen oder im Ordner 04_ARCHIVED. |
| Statuswerte | für Seite 02 vorbereitet, für Seite 08 legen die Studierenden sie selbst an: In Bearbeitung, Geteilt, Veröffentlicht, Archiviert |
| Ordner | 00_Eingang, 01_ARC, 02_TWP, 03_TGA, 04_KOORD, 05_Sicherheit |
| Benutzergruppen | Architektur, Tragwerksplanung, TGA-Planung, BIM-Gesamtkoordination, Auftraggeber |
| Fundstellen in Dalux | Status: Einstellung, Box, Funktionen hinzufügen, Status. Dateibereiche: Box, Dateibereiche. Weitergabe: Datei, Mehr, „Für geteilte Dateien freigeben“. |

Dateien für Seite 02, Teil d: Das Architekturmodell liegt in 01_ARC mit Revision P02, Status Geteilt und Verfasser Architekturbüro.

Dateien für Seite 08: Die sechs Dateien aus Übung 08 liegen in 00_Eingang. Datei 5 wird zuerst hochgeladen und anschließend durch Datei 1 als neue Version ersetzt. Die beiden PDF-Dateien sind [GS-KOO-ZZ-ZZ-MI-B-0002.pdf](dokumente/GS-KOO-ZZ-ZZ-MI-B-0002.pdf) und [GS-TGA-ZZ-ZZ-DR-E-0101.pdf](dokumente/GS-TGA-ZZ-ZZ-DR-E-0101.pdf).

## Plannerly-Projekt

Plannerly ist eine Webplattform für das Informationsmanagement. Einzelpersonen arbeiten mit einem kostenfreien Konto. Für Teamprojekte ist ein Education Workspace erforderlich. Plannerly bietet für Lehrende einen Teaching Hub mit der Aufgabe „ISO 19650 Specialist“. <span class="pruefen">Bedingungen und Import von Tabellen zu prüfen</span>

| Einstellung | Festlegung |
| --- | --- |
| Projekt | GS Grundschule (Lehrprojekt) |
| Rollen | AG, BIM-M AG, GK, ARC, TWP, TGA, Firma |
| Meilensteine im Modul Scope | LPH 3, LPH 5, Übergabe |
| Bauteile im Modul Scope | Raum, Tür, Wand, Unterzug, Lüftungsgerät, Brandschutzklappe |
| Vorlage Scope | [plannerly-scope.csv](plannerly/plannerly-scope.csv), Spalten Bauteil, Meilenstein, Merkmal, Datentyp, Prüfbedingung, Verantwortlich |
| Vorlage RACI | [plannerly-raci.csv](plannerly/plannerly-raci.csv), Matrix aus Übung 07 im Ausgangszustand |

Für Übung 06 ist die Zeile Lüftungsgerät, Meilenstein Übergabe in der Vorlage leer. Die Studierenden legen sie selbst an. Die Prüfung im Modul Verify gegen das TGA-Modell zeigt dann, dass das Lüftungsgerät alle drei Merkmale trägt. Ob Plannerly die Merkmalsnamen des Lehrmodells ohne Zuordnung erkennt, ist vor dem ersten Einsatz zu testen.

## Solibri-Vorführung (Seite 03)

1. Öffnen Sie in Solibri die Modelle ARC, TWP und TGA.
2. Ordnen Sie die Modelle den Disziplinen Architektur, Statik und Gebäudetechnik zu. Ohne Zuordnung prüft Solibri TGA nicht gegen Tragwerk.
3. Prüfen Sie zuerst die Lage im Dialog Modellpositionen und an den Prüfwürfeln.
4. Starten Sie die Prüfung mit einem Regelsatz für Überschneidungen zwischen Gebäudetechnik und Tragwerk. <span class="pruefen">Name des Regelsatzes in der eingesetzten Solibri-Version zu prüfen</span>
5. Zeigen Sie die Kollision Kanal–Unterzug und legen Sie dazu ein Thema mit Ansicht, Verantwortlichem und Frist an.
6. Ersetzen Sie das TGA-Modell durch die Fassung aus `fehlerbild-lage` und wiederholen Sie die Prüfung. Die Prüfung meldet keine Kollision.

Die Arbeitsanweisung Lageprüfung aus BIM 2 (-03.0-) beschreibt die Prüfung der Lage ausführlicher.

## Modelle neu erzeugen

```text
pip install ifcopenshell
python3 werkzeug/material_02_08.py
```
