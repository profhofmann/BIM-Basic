---
title: Projektaufgabe
---
# Projektaufgabe: Grundschule mit Sporthalle

Diese Seite beschreibt die vollständige Fassung für BIM 1.

Für die Foundation mit drei Terminen gilt die [Foundation-Fassung](foundation.md). Lehrprojekt, Rollen, Abgaberegeln und Störungen gelten für beide Fassungen.
{: .nur-kurz }

Die Projektaufgabe begleitet den Kurs von Block 1 bis Block 8. <span class="pruefen">Zuordnung der Blöcke zu den Semesterwochen von BIM 1 festzulegen</span> Sie wenden die Inhalte der Themenseiten an einem durchgehenden Lehrprojekt an. Jede Gruppe übernimmt dabei zwei Rollen. In der ersten Rolle stellt sie als Auftraggeber die Anforderungen auf. In der zweiten Rolle erfüllt sie als Auftragnehmer die Anforderungen einer anderen Gruppe.

Sie arbeiten mit fünf Werkzeugen, die auch in Projekten eingesetzt werden. Die Werkzeuge folgen aus den Aufgaben des Informationsmanagements. Die Bedienung einzelner Funktionen ist nicht Gegenstand der Bewertung.

## Lehrprojekt

Der Landkreis plant den Neubau einer Grundschule mit Sporthalle. Die Projektaufgabe bearbeitet den Klassentrakt mit Erdgeschoss und 1. Obergeschoss. Projekt und Auftraggeber sind fiktiv.

| Angabe | Festlegung |
| --- | --- |
| Projektkürzel | GS |
| Bauteil der Projektaufgabe | Klassentrakt, 24 × 12 m, EG und 1. OG |
| Achsraster | Achsen A bis E im Abstand von 6 m in x-Richtung, Achsen 1 bis 3 im Abstand von 6 m in y-Richtung |
| Geschosse | EG OK FFB ±0,00, 1. OG OK FFB +3,60, Decke über 1. OG OK +7,20 |
| Koordinatensystem | EPSG:25832 (ETRS89 / UTM Zone 32N), Höhen DHHN2016 |
| Projektbasispunkt | Schnittpunkt Achse A/1, OK FFB EG, E 566 500,000 / N 5 517 800,000 / H 245,500 |
| Prüfwürfel | 1 × 1 × 1 m von (−1, −1, 0) bis (0, 0, 1) im Projektkoordinatensystem |
| Fachmodelle der Lehrperson | Tragwerk (TWP) und Technische Gebäudeausrüstung (TGA), siehe [Übungsmaterial](../material/index.md) |

Das Raumprogramm des Klassentrakts umfasst 16 Räume. Jedes Achsfeld zwischen zwei Achsen in x-Richtung bildet auf jeder Seite der Flurwand einen Raum.

| Geschoss | Räume südlich der Flurwand (Achse 1 bis 2) | Räume nördlich der Flurwand (Achse 2 bis 3) |
| --- | --- | --- |
| EG | E.01, E.03, E.05, E.07: Verwaltung, NUF 2 | E.02, E.04, E.06, E.08: Klassenraum, NUF 5 |
| 1. OG | 1.01, 1.03, 1.05, 1.07: Klassenraum, NUF 5 | 1.02, 1.04, 1.06, 1.08: Klassenraum, NUF 5 |

Die Nutzungsarten folgen DIN 277. <span class="pruefen">Zuordnung der Nutzungsarten am Normtext zu prüfen</span>

## Gruppen und Rollen

Sie arbeiten in Gruppen mit vier Personen. Bei drei Personen übernimmt eine Person die Rollen 2 und 4. Die Lehrperson ordnet die Gruppen zu einem Ring: Gruppe 1 stellt die AIA für Gruppe 2 auf, Gruppe 2 für Gruppe 3, die letzte Gruppe für Gruppe 1. Die Gruppe, die Ihre AIA erhält, heißt im Folgenden Partnergruppe.

| Rolle | Verantwortung in der Gruppe | Federführung |
| --- | --- | --- |
| 1 BIM-Management Auftraggeber | Ziele, Anwendungsfälle, AIA, Antworten auf Rückfragen, Abnahme | Meilensteine 1 und 2, Abnahme in Meilenstein 6 |
| 2 BIM-Gesamtkoordination | BAP, RACI-Matrix, Lieferplan, Prüfung und Koordination | Meilensteine 3 und 5 |
| 3 BIM-Autorin oder BIM-Autor Architektur | Revit-Modell, IFC-Export, Eigenprüfung | Meilenstein 4 |
| 4 Informations- und Kostenmanagement | Dalux-Projekt, Statuswechsel, Mengen und Kosten | Einrichtung der CDE in Meilenstein 3, Kosten in Meilenstein 6 |

Federführung bedeutet, dass die Person das Ergebnis vorlegt und in der Abschlusspräsentation erläutert. Alle Mitglieder arbeiten an allen Meilensteinen mit.

## Werkzeuge

| Werkzeug | Aufgabe im Projekt | Kursseiten |
| --- | --- | --- |
| Plannerly | Ziele, Anwendungsfälle, AIA und BAP (Modul Docs), Informationsanforderungen je Bauteil (Modul Scope), Lieferplan (Modul File Manager), Prüfung gegen Anforderungen (Modul Verify) | 05, 06, 07, 09 |
| Dalux | CDE mit Statuswerten, Abgabe aller Ergebnisse, Modellansicht, Themen zur Abstimmung | 08, 12 |
| Revit | Architekturmodell, gemeinsame Koordinaten, IFC-Export | 09, 11 |
| Solibri Office | Lageprüfung, Prüfung gegen IDS, Kollisionsprüfung, BCF-Themen, Mengenauswertung | 03, 12, 16 |
| NOVA AVA | Kostenschätzung nach DIN 276 aus dem Modell | 16 |

Zugänge und Lizenzen stellt die Lehrperson bereit. <span class="pruefen">Hochschulzugang zu Solibri Office, Plannerly Education und NOVA AVA vor Semesterbeginn zu prüfen</span>

## Meilensteine

Jeder Meilenstein folgt auf die Kursblöcke, deren Inhalte er anwendet. Die Abgabe ist jeweils am Vortag des genannten Blocks um 18 Uhr fällig. Der Aufwand ist für die ganze Gruppe geschätzt.

| Meilenstein | Rolle der Gruppe | Kursseiten | Werkzeuge | Abgabe vor | Aufwand |
| --- | --- | --- | --- | --- | --- |
| [M1 Ziele und Anwendungsfälle](m1-ziele-und-anwendungsfaelle.md) | Auftraggeber | 03, 05 | Plannerly, Dalux | Block 3 | 6 h |
| [M2 Auftraggeber-Informationsanforderungen](m2-aia.md) | Auftraggeber | 06, 07, 09 | Plannerly | Block 4 | 10 h |
| [M3 BAP und CDE](m3-bap-und-cde.md) | Auftragnehmer und Auftraggeber | 07, 08, 09 | Plannerly, Dalux | Block 5 | 12 h |
| [M4 Modell und IFC-Export](m4-modell-und-ifc.md) | Auftragnehmer | 09, 10, 11 | Revit, Dalux | Block 6 | 16 h |
| [M5 Prüfung und Koordination](m5-pruefung-und-koordination.md) | Auftragnehmer | 03, 08, 12 | Solibri, Plannerly, Dalux | Block 7 | 12 h |
| [M6 Kosten, Übergabe und Abnahme](m6-kosten-uebergabe-abnahme.md) | Auftragnehmer und Auftraggeber | 02, 05, 16 | Solibri, NOVA AVA, Dalux | Block 8 | 12 h |
| Abschlusspräsentation | beide | alle | – | in Block 8 | 4 h |

Der Gesamtaufwand beträgt rund 72 Stunden je Gruppe, also rund 18 Stunden je Person. <span class="pruefen">Schätzung nach dem ersten Durchlauf an der tatsächlichen Bearbeitungszeit prüfen</span>

## Abgabe über die CDE

Für die Projektaufgabe gilt eine Spielregel: Was nicht in Dalux steht, ist nicht geschehen. Private Messenger sind für Projektinformationen ausgeschlossen.

Sie geben alle Ergebnisse in Ihrem Dalux-Projekt im Ordner 07_ABGABE ab. Eine Abgabe gilt als erfolgt, wenn die Datei den Status Geteilt trägt. Dateien in einem anderen Ordner, per E-Mail oder per Messenger gelten als nicht abgegeben.

Jede Datei folgt der Benennung aus dem BAP. Bis zur Freigabe des BAP in Meilenstein 3 gilt die Benennung des Lehrprojekts:

| Datei | Name |
| --- | --- |
| Ziele und Anwendungsfälle, AIA | GS-AG-ZZ-ZZ-SP-B-0001.pdf |
| Rückfragen zur AIA | GS-KOO-ZZ-ZZ-CO-B-0001.pdf |
| BAP | GS-KOO-ZZ-ZZ-SP-B-0002.pdf |
| Architekturmodell | GS-ARC-ZZ-ZZ-M3-A-0001.ifc |
| Prüfbericht | GS-KOO-ZZ-ZZ-RP-B-0001.pdf |
| Kostenschätzung | GS-ARC-ZZ-ZZ-CA-A-0001.pdf |
| Abnahmeprotokoll | GS-AG-ZZ-ZZ-RP-B-0002.pdf |

Die Typkürzel SP, CO, RP und CA lehnen sich an den britischen nationalen Anhang zu ISO 19650-2 an. <span class="pruefen">Für Deutschland zu prüfen</span>

## Störfälle

Im Projektverlauf treten Störungen auf, die in Projekten regelmäßig vorkommen. Die Lehrperson spielt dabei die Rolle der Fachplanung oder des Schulträgers. Sie erkennen eine Störung daran, dass eine Lieferung oder Nachricht nicht zu den Festlegungen im BAP passt.

Sie dokumentieren jede Störung im Störfallprotokoll. Das Protokoll ist Teil der Abgabe von Meilenstein 5 und Meilenstein 6.

| Nr. | Datum | Befund | Ursache | Abhilfe im Projekt | Regel für den BAP |
| --- | --- | --- | --- | --- | --- |
| S-01 | | Was ist aufgefallen und woran? | Warum ist es passiert? | Was haben Sie unternommen? | Welche Festlegung verhindert den Fehler künftig? |

## Bewertung

Die Bewertung richtet sich nach der [Bewertungsrubrik](bewertung.md). Sie umfasst 100 Punkte. Die Gruppe erhält eine gemeinsame Punktzahl. In der Abschlusspräsentation beantwortet jede Person eine Frage zu ihrer Rolle. Wie die Projektaufgabe in die Modulnote eingeht, regelt die Modulbeschreibung. <span class="pruefen">Gewichtung in der Modulbeschreibung zu prüfen</span>
