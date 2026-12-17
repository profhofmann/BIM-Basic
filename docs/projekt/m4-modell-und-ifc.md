---
title: "M4 Modell und IFC-Export"
---
# M4 Modell und IFC-Export

Ihre Gruppe arbeitet als Auftragnehmer für die Architektur. Sie erstellen das Architekturmodell des Klassentrakts nach Ihrem BAP und liefern es als IFC-Datei in die CDE. Die Fachmodelle für Tragwerk und TGA liefert die Lehrperson als Fachplanung. Der Meilenstein wendet die Seiten 09, 10 und 11 an.

| Angabe | Festlegung |
| --- | --- |
| Rolle | Auftragnehmer, Federführung Rolle 3 |
| Werkzeuge | Revit, Dalux (Modellansicht, CDE und Abgabe) |
| Abgabe | vor Block 6, Architekturmodell als IFC-Datei und Eigenprüfprotokoll |
| Aufwand | rund 16 Stunden je Gruppe |

## Material

- Ihr BAP mit Modellierungsrichtlinie aus Meilenstein 3
- Achsraster, Geschosse und Raumprogramm auf der [Übersichtsseite](index.md)
- Tragwerksmodell GS-TWP-ZZ-ZZ-M3-S-0001.ifc als Referenz für Achsen, Stützen und Decken im [Übungsmaterial](../material/index.md)

## Umfang des Modells

| Bauteil | Umfang |
| --- | --- |
| Außenwände | 30 cm, Außenkante auf den äußeren Achsen, je Geschoss |
| Flurwand | 20 cm, mittig auf Achse 2, je Geschoss |
| Trennwände | 12,5 cm, auf den Achsen B, C und D zwischen Außenwand und Flurwand, je Geschoss |
| Decken | 25 cm, OK auf Höhe der nächsten Geschossebene |
| Türen | eine Tür je Raum in der Flurwand |
| Räume | 16 Räume nach Raumprogramm mit Raumnummer und Nutzungsart |
| Prüfwürfel | Allgemeines Modell 1 × 1 × 1 m nach Festlegung im BAP |

Fenster, Treppen und Ausbau sind nicht Teil der Aufgabe.

## Aufgaben

| Teil | Aufgabe | Zeit | Erwartetes Ergebnis |
| --- | --- | --- | --- |
| a | Richten Sie das Revit-Projekt nach der Modellierungsrichtlinie ein: Achsen, Ebenen, Projektbasispunkt auf Achse A/1 und gemeinsame Koordinaten mit den Werten des Projektbasispunkts. | ca. 120 min | Bildschirmfoto mit den Koordinaten des Projektbasispunkts und des Prüfwürfels |
| b | Modellieren Sie die Bauteile nach der Tabelle „Umfang des Modells“. | ca. 360 min | Revit-Modell mit allen Bauteilen und 16 Räumen |
| c | Belegen Sie die Merkmale, die Ihr BAP für den Meilenstein LPH 5 festlegt. | ca. 120 min | Merkmale an allen betroffenen Bauteilen |
| d | Exportieren Sie das Modell als IFC-Datei mit den Einstellungen aus Ihrem BAP. Speichern Sie die Exporteinstellung als benannte Einstellung. | ca. 60 min | IFC-Datei mit Namen nach BAP und gespeicherte Exporteinstellung |
| e | Prüfen Sie die IFC-Datei selbst, bevor Sie sie teilen. Prüfen Sie Version und MVD in der Kopfzeile, die Geschosse, die Lage des Prüfwürfels gegenüber dem Tragwerksmodell und drei Merkmale als Stichprobe. | ca. 60 min | Eigenprüfprotokoll mit vier Prüfpunkten und Ergebnis je Prüfpunkt |
| f | Laden Sie die IFC-Datei in Dalux hoch. Setzen Sie Revision und Status nach Ihrem BAP. | ca. 30 min | Informationscontainer in Dalux mit Revision P01 und Status Geteilt |

## Hinweise zu Revit

Die Menüpfade gelten für Revit 2025 und können in anderen Versionen abweichen. <span class="pruefen">Menüpfade in der eingesetzten Revit-Version zu prüfen</span>

- Gemeinsame Koordinaten weisen Sie über Verwalten, Koordinaten, „Koordinaten an Punkt angeben“ zu. Wählen Sie dafür den Schnittpunkt der Achsen A und 1 auf Ebene EG.
- Im IFC-Export legt die Option Koordinatenbasis fest, auf welchen Punkt Revit die Bauteilkoordinaten bezieht. Wählen Sie den Projekt-Basispunkt. Revit schreibt die Landeskoordinaten dann in die Georeferenzierung der Datei und nicht in die Bauteile.
- Die Einstellung „Gemeinsam genutzte Koordinaten“ ist der häufigste Exportfehler. Die Bauteile tragen dann Koordinaten in Millionenhöhe. Das Modell liegt in anderen Programmen weit vom Gebäude entfernt. <span class="pruefen">Verhalten der Exportoptionen in der eingesetzten Revit-Version zu prüfen</span>
- Basismengen schreibt Revit nur, wenn die Option „Basismengen exportieren“ aktiv ist. Ohne Basismengen fehlen in Meilenstein 6 die Mengen für die Kostenschätzung.
- Eigene Eigenschaftssätze wie GS_Raum exportieren Sie über eine Zuordnungsdatei für benutzerdefinierte Eigenschaftssätze.
- Revit rechnet intern in Fuß. Prüfen Sie nach dem Export, ob die IFC-Datei als Längeneinheit Meter oder Millimeter angibt.
