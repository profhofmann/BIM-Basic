---
title: buildingSMART und openBIM
teil: C
teil_titel: openBIM
seite: 10
ue: 2
foundation: {termin: 3, praesenz: 25, selbststudium: 60, hinweis: "Impuls in Präsenz, Übung 10 als Hausarbeit vor Termin 3, sie ist Voraussetzung für Übung 11"}
einleitung: >-
  Im Projekt arbeiten Büros mit unterschiedlicher Software zusammen.
  Diese Einheit erklärt, wer die offenen Standards für den Datenaustausch entwickelt und nach welchen Grundsätzen.
  Sie exportieren ein Modell als IFC und ordnen Projektkonstellationen nach offener und geschlossener Arbeitsweise ein.
zeichnung: abb/10-matrix.svg
lernziele:
  - {lo: "4.1", text: "beschreiben, was buildingSMART ist und welche Standards dort entwickelt werden."}
  - {lo: "4.2", text: "openBIM von einer Arbeitsweise mit proprietären Formaten abgrenzen und die Vorteile für Auftraggeber und Planer erläutern."}
  - {lo: "4.2", text: "Projektkonstellationen der Matrix aus Open BIM, Closed BIM, Little BIM und Big BIM zuordnen."}
ablauf:
  - {start: 0, dauer: 10, titel: Einstieg}
  - {start: 10, dauer: 40, titel: Inhalt}
  - {start: 50, dauer: 30, titel: Übung 10, art: uebung}
  - {start: 80, dauer: 10, titel: Quiz}
quiz_zeit: 80
quiz:
  - lo: "4.1"
    frage: Welche Aufgabe hat buildingSMART International?
    antworten:
      - {text: "buildingSMART entwickelt offene Standards für den Austausch von Bauwerksinformationen und zertifiziert Software und Personen.", richtig: true, rueck: "Zu den Standards gehören IFC, BCF, IDS und der bSDD."}
      - {text: "buildingSMART vertreibt eine eigene BIM-Software.", rueck: "buildingSMART ist herstellerneutral und vertreibt keine Autorensoftware."}
      - {text: "buildingSMART erlässt in Deutschland verbindliche Bauvorschriften.", rueck: "buildingSMART ist ein Verband. Verbindliche Vorschriften erlässt der Gesetzgeber."}
  - lo: "4.1"
    frage: Wer entwickelt IFC weiter?
    antworten:
      - {text: "buildingSMART International mit seinen Chaptern und Mitgliedern", richtig: true, rueck: "IFC wird anschließend als ISO 16739-1 veröffentlicht."}
      - {text: "Autodesk", rueck: "Autodesk ist Mitglied, entwickelt IFC aber nicht allein."}
      - {text: "Das Deutsche Institut für Normung", rueck: "DIN übernimmt die ISO-Norm, entwickelt IFC aber nicht."}
  - lo: "4.2"
    frage: Ein Architekturbüro modelliert in Revit und tauscht nur mit Fachplanern aus, die ebenfalls Revit nutzen. Welches Feld der Matrix trifft zu?
    antworten:
      - {text: "Closed BIM, Big BIM", richtig: true, rueck: "Mehrere Beteiligte arbeiten modellbasiert zusammen, aber nur mit dem Format eines Herstellers."}
      - {text: "Open BIM, Big BIM", rueck: "Dieses Feld setzt ein offenes Austauschformat wie IFC voraus."}
      - {text: "Closed BIM, Little BIM", rueck: "Little BIM beschreibt die Arbeit innerhalb eines Büros oder einer Disziplin."}
  - lo: "4.2"
    frage: Welchen Vorteil hat ein offenes Format für den Bauherrn?
    antworten:
      - {text: "Der Bauherr kann die Daten auch nach Jahrzehnten lesen und ist an keinen Softwarehersteller gebunden.", richtig: true, rueck: "Ein Gebäude wird länger betrieben, als eine Softwareversion gepflegt wird."}
      - {text: "Offene Formate sind immer kleiner als native Dateien.", rueck: "Die Dateigröße ist kein grundsätzlicher Vorteil offener Formate."}
      - {text: "Offene Formate machen eine Modellprüfung überflüssig.", rueck: "Auch IFC-Modelle müssen geprüft werden. Seite 12 zeigt das Vorgehen."}
begriffe:
  - {begriff: buildingSMART, text: "Internationale, herstellerneutrale Organisation, die offene Standards für Bauwerksinformationen entwickelt. In Deutschland vertreten durch buildingSMART Deutschland e. V."}
  - {begriff: openBIM, text: "Arbeitsweise, bei der die Beteiligten Modelle und Informationen über offene, herstellerneutrale Standards austauschen."}
  - {begriff: Closed BIM, text: "Arbeitsweise, bei der alle Beteiligten Software eines Herstellers und dessen natives Format nutzen."}
  - {begriff: Little BIM, text: "Modellbasierte Arbeit innerhalb eines Büros oder einer Disziplin."}
  - {begriff: Big BIM, text: "Modellbasierte Zusammenarbeit mehrerer Beteiligter über Disziplinen und Phasen hinweg."}
  - {begriff: natives Format, text: "Eigenes Dateiformat einer Software, zum Beispiel RVT für Revit oder PLN für Archicad."}
quellen:
  - {text: "buildingSMART International: openBIM-Definition und Grundsätze", url: "https://www.buildingsmart.org/about/openbim/openbim-definition/", pruefen: "Adresse und deutsche Fassung der Grundsätze zu prüfen"}
  - {text: "buildingSMART Deutschland e. V.", url: "https://www.buildingsmart.de/"}
  - {text: "buildingSMART International: Software-Zertifizierung", url: "https://www.buildingsmart.org/compliance/software-certification/", pruefen: "Adresse zu prüfen"}
  - {text: "Deck 020 Basiswissen Koordination (Version 02.0) und Deck 130 Offene Dateiformate (Version 02.0)"}
---

## Einstieg: Archicad trifft Revit {data-zeit="0" data-art="Einstieg"}

??? punkt "Das Architekturbüro modelliert in Archicad, die Tragwerksplanung arbeitet in Revit."
    Beide Programme speichern in eigenen Formaten. Archicad speichert PLN-Dateien, Revit speichert RVT-Dateien. Keines der beiden Programme liest das Format des anderen vollständig.

??? punkt "Ohne gemeinsames Format bleibt nur der Austausch über Pläne."
    Die Tragwerksplanung erhält dann PDF- oder DWG-Pläne und baut das Modell nach. Jeder Nachbau kostet Zeit und erzeugt Übertragungsfehler. Änderungen müssen in beiden Modellen von Hand nachgeführt werden.

??? punkt "Ein offenes Format überträgt Bauteile mit Geometrie und Merkmalen."
    Das offene Format für Bauwerksmodelle heißt IFC. Seite 11 behandelt IFC im Detail. Diese Seite klärt, wer IFC entwickelt und nach welchen Grundsätzen.

## 1 buildingSMART als Organisation {data-zeit="10" data-art="Inhalt"}

??? punkt "buildingSMART International ist eine herstellerneutrale Organisation für offene Standards im Bauwesen."
    Die Organisation entstand 1995 als International Alliance for Interoperability. <span class="pruefen">Gründungsjahr zu prüfen</span> Mitglieder sind Softwarehersteller, Planungsbüros, Bauunternehmen, öffentliche Auftraggeber und Hochschulen. Die Organisation verkauft keine Autorensoftware.

??? punkt "Nationale Chapter vertreten buildingSMART in den einzelnen Ländern."
    In Deutschland ist das der buildingSMART Deutschland e. V. Das Chapter organisiert Fachgruppen, übersetzt Dokumente und vertritt deutsche Anforderungen in der internationalen Arbeit. Der deutsche Lernzielkatalog für die Foundation-Prüfung entsteht in seinem Umfeld.

??? punkt "buildingSMART entwickelt Standards für Daten, Prozesse und Begriffe."
    Die Tabelle zeigt die Standards, die auf den Themenseiten vorkommen. IFC und IDM sind zusätzlich als ISO-Normen veröffentlicht.

    | Standard | Zweck | Seite |
    | --- | --- | --- |
    | IFC | Datenmodell und Dateiformat für Bauwerksmodelle (ISO 16739-1) | 11 |
    | MVD | Festgelegter Ausschnitt aus IFC für einen Austauschzweck | 11 |
    | IDS | Maschinenlesbare Informationsanforderung | 12 |
    | BCF | Austausch von Abstimmungsthemen mit Ansicht und Bauteilbezug | 12 |
    | bSDD | Online-Katalog für Klassen und Merkmale | 12 |
    | IDM | Methode zur Beschreibung von Austauschprozessen (ISO 29481) | 05 |

??? punkt "buildingSMART zertifiziert Software und Personen."
    Die Software-Zertifizierung prüft, ob ein Programm IFC nach einer bestimmten MVD korrekt exportiert oder importiert. Die Personenzertifizierung prüft Wissen auf den Stufen Foundation und Practitioner. Die Themenseiten bereiten auf die Foundation-Stufe vor.

## 2 openBIM und die Matrix {data-zeit="30" data-art="Inhalt"}

??? punkt "openBIM bedeutet Austausch über offene, herstellerneutrale Standards."
    Jeder Beteiligte wählt die Software, die zu seiner Aufgabe passt. Der Austausch erfolgt über IFC, BCF und IDS. buildingSMART beschreibt openBIM in sechs Grundsätzen. <span class="pruefen">Wortlaut der deutschen Fassung zu prüfen</span>

    | Grundsatz von buildingSMART, sinngemäß |
    | --- |
    | Interoperabilität ist Voraussetzung für die digitale Transformation. |
    | Offene und neutrale Standards ermöglichen Interoperabilität. |
    | Zuverlässiger Austausch braucht unabhängige Qualitätsmaßstäbe. |
    | Offene Formate verbessern die Zusammenarbeit. |
    | Freie Wahl der Technologie schafft Wert für alle Beteiligten. |
    | Langfristig nutzbare Datenstandards sichern die Daten über die Nutzungsdauer. |

??? punkt "Die Matrix unterscheidet die Art des Austauschs und die Zahl der modellbasiert arbeitenden Beteiligten."
    ![Matrix mit der waagrechten Achse Closed BIM und Open BIM und der senkrechten Achse Little BIM und Big BIM. Das Feld Open BIM und Big BIM ist hervorgehoben.](abb/10-matrix.svg){.abb}

    Die waagrechte Achse unterscheidet Closed BIM und Open BIM. Die senkrechte Achse unterscheidet Little BIM und Big BIM. Ein Projekt kann in der Entwurfsphase Little BIM sein und in der Ausführung Big BIM werden.

??? punkt "Proprietäre Formate gehören einem Hersteller, offene Formate sind allgemein zugänglich."
    Proprietär bedeutet „eigen“. Ein proprietäres Format hat der Hersteller nur für die eigene Software entworfen. Die Spezifikation ist nicht veröffentlicht oder lizenzpflichtig. Ein Beispiel ist das Revit-Format RVT. Ein offenes Format ist allgemein zugänglich, dokumentiert und veröffentlicht. Es ist damit nachprüfbar, für unterschiedliche Software nutzbar und lizenzfrei verfügbar. Ein Beispiel ist IFC (Deck 020, Folie 25).

    Closed BIM bezeichnet den modellbasierten Austausch mit proprietären, nativen Formaten zwischen Disziplinen, die alle dieselbe Software nutzen. Open BIM bezeichnet den modellbasierten Austausch mit offenen Formaten zwischen Disziplinen, die jeweils andere Software nutzen (Deck 020, Folie 26, nach BIM Standard der ffb GmbH).

??? punkt "Closed BIM bindet das Projekt an einen Hersteller."
    Innerhalb eines Büros mit einheitlicher Software verliert der Austausch über das native Format keine Informationen. Sobald ein Beteiligter andere Software nutzt, entsteht ein Bruch. Öffentliche Auftraggeber fordern deshalb in der Regel offene Formate. <span class="pruefen">vergaberechtliche Grundlage der Produktneutralität zu prüfen</span>

??? punkt "Ein offenes Format nützt dem Bauherrn über die gesamte Nutzungsdauer."
    Ein Gebäude wird 50 Jahre und länger betrieben. Native Dateien einer Softwareversion lassen sich nach wenigen Jahren oft nur eingeschränkt öffnen. Eine IFC-Datei bleibt lesbar, weil das Schema öffentlich dokumentiert ist.

??? punkt praxis "Praxisproblem: Die AIA verlangt die Abgabe als RVT-Datei."
    **Befund.** Ein Fachplaner mit Archicad kann sich nicht bewerben oder muss eine zweite Software anschaffen. Der Bauherr erhält Dateien, die er ohne Revit-Lizenz nicht öffnen kann.

    **Ursache.** Die AIA wurde aus einem Projekt übernommen, in dem alle Beteiligten Revit nutzten.

    **Abhilfe.** Die AIA verlangt IFC mit Version und MVD als Austauschformat. Native Dateien fordert sie höchstens zusätzlich zur Archivierung.

## Übung 10: Austauschweg prüfen und Konstellationen zuordnen {.uebung data-zeit="50" data-art="Übung" data-dauer="ca. 30 min, Einzelarbeit"}

Die Übung prüft Lernziel 4.2. Für Teil a nutzen Sie Revit, für Teil b Solibri Anywhere oder den Dalux-Viewer.

??? punkt "Material: Beispielprojekt und vier Konstellationen"
    Sie verwenden das mit Revit gelieferte Beispielprojekt Architektur. <span class="pruefen">Name des Beispielprojekts in der installierten Revit-Version zu prüfen</span> Solibri Anywhere und der Dalux-Viewer sind kostenfrei. <span class="pruefen">Lizenzbedingungen zu prüfen</span>

    1. Ein Einzelbüro modelliert ein Einfamilienhaus in Archicad und gibt nur Pläne als PDF heraus.
    2. Ein Generalplaner mit Architektur, Tragwerk und TGA arbeitet in drei Revit-Modellen, die über das native Format verknüpft sind.
    3. Eine Kommune verlangt die Abgabe als IFC. Die Architektur nutzt Archicad, das Tragwerk Revit, die TGA eine Fachsoftware. Die Kollisionsprüfung erfolgt in Solibri.
    4. Ein Tragwerksplaner erstellt aus seinem Revit-Modell eine IFC-Datei nur für die eigene Mengenermittlung in einem zweiten Programm.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Exportieren Sie das Beispielprojekt aus Revit als IFC 4 Reference View. | Eine IFC-Datei |
| b | Öffnen Sie die IFC-Datei in Solibri Anywhere oder im Dalux-Viewer. Beschreiben Sie ein Bauteil, dessen Darstellung oder Merkmale sich gegenüber Revit unterscheiden. | Ein Bauteil mit beschriebenem Unterschied |
| c | Ordnen Sie die vier Konstellationen der Matrix zu. | Vier Zuordnungen |
| d | Nennen Sie für Konstellation 3 den Vorteil für die Kommune als Bauherrin. | Ein Satz |

??? punkt loesung "Musterlösung"
    **Teil a.** In Revit wählen Sie Datei, Exportieren, IFC. In der Exporteinstellung wählen Sie IFC 4 Reference View. Ergebnis ist eine Datei mit der Endung .ifc.

    **Teil b.** Typische Unterschiede sind Geländer als Proxy-Elemente, abweichende Materialfarben und fehlende Familienparameter ohne IFC-Zuordnung. Jeder begründete Unterschied ist richtig. Der Unterschied zeigt, dass ein Export eingestellt und geprüft werden muss.

    **Teil c.**

    | Nr. | Zuordnung | Begründung |
    | --- | --- | --- |
    | 1 | Closed BIM, Little BIM | Ein Büro, ein natives Format, kein Modellaustausch |
    | 2 | Closed BIM, Big BIM | Mehrere Disziplinen, ein Hersteller |
    | 3 | Open BIM, Big BIM | Mehrere Disziplinen, Austausch über IFC |
    | 4 | Open BIM, Little BIM | Offenes Format innerhalb eines Büros |

    **Teil d.** Die Kommune kann die Modelle unabhängig von der Software der Planer prüfen und im Betrieb weiter nutzen.

    **Bewertung.** Teil a und Teil b ergeben je 2 Punkte. Teil c ergibt 4 Punkte. Teil d ergibt 1 Punkt. Die Übung ist ab 5 von 9 Punkten bestanden.

    **Häufiger Fehler in Teil c.** Studierende ordnen Konstellation 4 als Big BIM ein, weil zwei Programme beteiligt sind. Entscheidend ist die Zahl der Beteiligten, nicht die Zahl der Programme.
