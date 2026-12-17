---
title: Begleitende Übung
---
# Begleitende Übung: Kosten einer Grundschule aus dem Modell

Die begleitende Übung verbindet die Inhalte der drei Termine an einem Beispielprojekt. Sie besteht aus zwei Schritten. Jeder Schritt beginnt im Termin und wird zu Hause fertiggestellt. Der zweite Schritt baut auf dem Ergebnis des ersten auf. Die Übung wird nicht bewertet.

Sie verfolgen einen Anwendungsfall vom Ziel des Bauherrn bis zum Ergebnis. Der Anwendungsfall ist die Kostenermittlung aus dem Modell. In Schritt 1 legen Sie fest, welche Informationen der Auftraggeber für diesen Anwendungsfall benötigt. In Schritt 2 prüfen Sie, ob das Modell diese Informationen liefert, und erzeugen eine Kostenschätzung in NOVA AVA.

Sie arbeiten in Gruppen mit zwei bis vier Personen. Sie richten keine Projekte ein. Die Lehrperson stellt einen eingerichteten Projektraum in Dalux, eine Vorlage für die AIA, eine Vorlage für den BAP und ein fertiges IFC-Modell bereit. <span class="pruefen">Dalux-Projektraum, AIA-Vorlage und BAP-Vorlage vor Termin 1 bereitzustellen; NOVA-AVA-Zugang und Kostenelementkatalog vor Termin 2</span>

## Ablauf

<ol class="abgabenleiste">
<li class="termin"><strong>Termin 1</strong><span>Einführung in die Übung, Start von Schritt 1</span></li>
<li class="abgabe"><strong>Schritt 1</strong><span>Vom Ziel zur Anforderung</span><span class="klein">zu Hause ca. 2 h</span></li>
<li class="termin"><strong>Termin 2</strong><span>Besprechung von Schritt 1, Start von Schritt 2</span></li>
<li class="abgabe"><strong>Schritt 2</strong><span>Von der Anforderung zur Kostenschätzung</span><span class="klein">zu Hause ca. 3 h</span></li>
<li class="termin"><strong>Termin 3</strong><span>Besprechung von Schritt 2</span></li>
</ol>

Sie legen das Ergebnis jedes Schritts vor dem folgenden Termin in Dalux im Ordner 07_ABGABE ab und setzen den Status Geteilt. Die Besprechung im Termin dauert ca. 15 min.

## Beispielprojekt

Der Landkreis plant den Neubau einer Grundschule. Die Übung betrachtet den Klassentrakt mit Erdgeschoss und 1. Obergeschoss. Projekt und Auftraggeber sind fiktiv.

| Angabe | Festlegung |
| --- | --- |
| Projektkürzel | GS |
| Klassentrakt | 24 × 12 m, Erdgeschoss und 1. Obergeschoss, Achsraster 6 m |
| Brutto-Grundfläche | 576 m² (zwei Geschosse zu je 288 m²) |
| Räume | 16 Räume, davon 12 Klassenräume und 4 Verwaltungsräume |
| Modell | Architekturmodell als IFC-Datei [GS-ARC-ZZ-ZZ-M3-A-0001.ifc](../material/modelle/GS-ARC-ZZ-ZZ-M3-A-0001.ifc) |

Der Schulträger nennt als Organisationsziel: Die Kosten der Kostengruppen 300 und 400 überschreiten die Kostenberechnung um höchstens 5 %.

## Schritt 1: Vom Ziel zur Anforderung

Sie arbeiten als BIM-Management des Auftraggebers. Sie übersetzen das Kostenziel des Schulträgers in ein BIM-Ziel und in Informationsanforderungen an das Modell. Der Schritt wendet die Seiten 03, 05 und 06 an. Sie beginnen in Termin 1 und stellen den Schritt zu Hause fertig. Der Aufwand zu Hause beträgt ca. 2 h.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Formulieren Sie zum Organisationsziel des Schulträgers ein BIM-Ziel mit einem KPI. Der KPI nennt Messgröße, Zielwert, Messzeitpunkt und Messverfahren. | Ein BIM-Ziel mit vollständigem KPI |
| b | Beschreiben Sie den Anwendungsfall Kostenermittlung aus dem Modell als Steckbrief. Der Steckbrief nennt Zweck, Leistungsphase, Beteiligte, benötigte Informationen und Ergebnis. | Ein Steckbrief mit fünf Angaben |
| c | Ergänzen Sie in der AIA-Vorlage rund acht Informationsanforderungen für diesen Anwendungsfall. Jede Anforderung nennt Bauteil, Merkmal oder Menge und eine Prüfbedingung. | AIA mit rund acht prüfbaren Anforderungen in Dalux, Status Geteilt |

Eine Anforderung ist prüfbar, wenn die Prüfung ein eindeutiges Ergebnis liefert. „Die Wände sind vollständig attribuiert“ ist nicht prüfbar. „Jede IfcWall trägt Pset_WallCommon.IsExternal, Wert wahr oder falsch“ ist prüfbar.

## Schritt 2: Von der Anforderung zur Kostenschätzung

Sie arbeiten als Auftragnehmer. Sie legen fest, wie die Anforderungen aus Schritt 1 erfüllt werden. Dann prüfen Sie das gestellte Modell und erzeugen daraus eine Kostenschätzung. Der Schritt wendet die Seiten 07, 08, 09 und 16 an. Sie beginnen in Termin 2 und stellen den Schritt zu Hause fertig. Der Aufwand zu Hause beträgt ca. 3 h.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Legen Sie in der BAP-Vorlage zu jeder Anforderung aus Schritt 1 fest, wer sie liefert, zu welchem Zeitpunkt und in welchem Format. | BAP mit einer Festlegung je Anforderung |
| b | Öffnen Sie das IFC-Modell im Dalux-Viewer. Prüfen Sie für jede Anforderung, ob das Modell die Information enthält. | Befundliste mit dem Ergebnis erfüllt oder nicht erfüllt je Anforderung |
| c | Laden Sie das IFC-Modell in NOVA AVA. Ordnen Sie den Bauteilen der Kostengruppen 330, 340 und 350 Kostenelemente aus dem Katalog zu und erzeugen Sie eine Kostenschätzung nach DIN 276 bis zur zweiten Ebene. | Kostenschätzung als PDF |
| d | Berechnen Sie den Kennwert der Kostengruppe 300 in €/m² BGF und vergleichen Sie ihn mit dem Referenzwert, den die Lehrperson in Termin 2 nennt. Nennen Sie die Kosten der Kostengruppe 300, die das Modell nicht liefert. | Kennwert mit Plausibilitätsaussage in drei bis fünf Sätzen und Liste der fehlenden Kosten |

Die Kostenschätzung ist nur so vollständig wie die Informationen im Modell. Fehlt eine Information, die Sie in Schritt 1 gefordert haben, halten Sie das in Teil b fest. Teil c zeigt dann, welche Auswirkung die Lücke auf die Kostenschätzung hat.
