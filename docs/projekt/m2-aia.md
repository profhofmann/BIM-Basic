---
title: "M2 Auftraggeber-Informationsanforderungen"
---
# M2 Auftraggeber-Informationsanforderungen

Ihre Gruppe arbeitet weiter als BIM-Management des Auftraggebers. Sie leiten aus den Anwendungsfällen von Meilenstein 1 die Auftraggeber-Informationsanforderungen (AIA) ab. Die Partnergruppe erstellt auf Grundlage Ihrer AIA ihren BAP. Jede Lücke in Ihrer AIA wird damit zu einer Rückfrage oder zu einem Mangel bei der Abnahme. Der Meilenstein wendet die Seiten 06, 07 und 09 an.

| Angabe | Festlegung |
| --- | --- |
| Rolle | Auftraggeber, Federführung Rolle 1 |
| Werkzeuge | Plannerly (Module Docs und Scope), Dalux (Abgabe) |
| Abgabe | vor Block 4, Datei GS-AG-ZZ-ZZ-SP-B-0001.pdf mit Teil 1 und Teil 2, dazu der Export der Scope-Tabelle als CSV |
| Aufwand | rund 10 Stunden je Gruppe |

## Material

- Steckbriefe der Anwendungsfälle aus Meilenstein 1
- Vorlage der Scope-Tabelle [plannerly-scope.csv](../material/plannerly/plannerly-scope.csv)
- Projektdaten und Raumprogramm auf der [Übersichtsseite](index.md)
- Fachmodelle TWP und TGA zur Ansicht im [Übungsmaterial](../material/index.md)

## Aufgaben

| Teil | Aufgabe | Zeit | Erwartetes Ergebnis |
| --- | --- | --- | --- |
| a | Legen Sie in Plannerly im Modul Scope die Informationsanforderungen an das Architekturmodell fest. Jede Zeile nennt Bauteil, Meilenstein, Merkmal, Datentyp, Prüfbedingung und verantwortliche Rolle. | ca. 180 min | Scope-Tabelle mit mindestens 12 Zeilen, jede Zeile einem Anwendungsfall zugeordnet |
| b | Legen Sie die Anforderungen an den Datenaustausch fest: Format mit Version und Modellansicht (MVD), Projektbasispunkt mit Koordinatensystem, Prüfwürfel, Dateibenennung und Liefertermine je Meilenstein. | ca. 90 min | Kapitel Datenaustausch mit fünf Festlegungen |
| c | Legen Sie fest, welche Statuswerte die CDE führt und welche Rolle einen Informationscontainer zur Veröffentlichung freigibt. | ca. 45 min | Statusmodell mit vier Statuswerten und einer freigebenden Rolle |
| d | Legen Sie für jede Anforderung aus Teil a und b fest, wie Sie die Lieferung prüfen und wann Sie sie abnehmen. | ca. 90 min | Prüftabelle mit Prüfverfahren und Abnahmekriterium je Anforderung |
| e | Stellen Sie Teil 1 aus Meilenstein 1 und die Teile a bis d zu einem Dokument zusammen. Geben Sie das Dokument und den CSV-Export in Dalux ab. | ca. 45 min | AIA als PDF und Scope-Tabelle als CSV im Ordner 07_ABGABE mit Status Geteilt |

## Weitergabe an die Partnergruppe

Die Lehrperson übernimmt Ihre AIA aus Dalux und legt sie in den Ordner 00_Eingang der Partnergruppe. Die Lehrperson tritt dabei als Vergabestelle auf. Sie gibt die AIA so weiter, wie sie in einem Vergabeverfahren weitergegeben würde.

## Hinweise

- Eine Anforderung ist prüfbar, wenn das Prüfverfahren aus Teil d ein eindeutiges Ergebnis liefert. „Die Räume sind vollständig attribuiert“ ist nicht prüfbar. „Jeder IfcSpace trägt Pset_SpaceCommon.Reference, Wert nicht leer“ ist prüfbar.
- Eine LOD-Zahl ersetzt keine Anforderung. Seite 09 erklärt, warum LOIN Geometrie, Merkmale und Dokumentation getrennt festlegt.
- Nennen Sie in Teil b die Version so, wie sie in der Kopfzeile einer IFC-Datei steht, zum Beispiel IFC4. Seite 11 zeigt, wo die Version steht.
