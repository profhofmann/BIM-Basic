---
title: Begriffe und Informationsmodell
teil: A
teil_titel: Grundlagen
seite: 2
ue: 2
foundation: {termin: 1, praesenz: 35, selbststudium: 35, hinweis: "Übung 02 auf ca. 25 min gekürzt"}
einleitung: >-
  Ein Bauwerksmodell ist nur ein Teil dessen, was ISO 19650 als Informationsmodell bezeichnet. Dazu gehören auch Pläne,
  Protokolle, Listen und E-Mails. Diese Einheit führt die Begriffe Informationsmodell, Informationscontainer,
  Projektinformationsmodell und Asset-Informationsmodell ein und zeigt, welche Informationen bei der Übergabe in den Betrieb wechseln.
zeichnung: abb/02-pim-aim.svg
lernziele:
  - {lo: "1.4", text: "die zentralen Begriffe des Informationsmanagements nach ISO 19650-1 definieren."}
  - {lo: "1.6", text: "ein 3D-Modell von einem Informationsmodell unterscheiden."}
ablauf:
  - {start: 0, dauer: 5, titel: Einstieg}
  - {start: 5, dauer: 35, titel: Inhalt}
  - {start: 40, dauer: 10, titel: Beispiel}
  - {start: 50, dauer: 30, titel: Übung 02, art: uebung}
  - {start: 80, dauer: 10, titel: Quiz}
unterlagen:
  - {titel: "Übungsblatt (PDF)", datei: "unterlagen/02-uebungsblatt.pdf"}
  - {titel: "Seite als PDF", datei: "unterlagen/02-seite.pdf"}
  - {titel: "Übungsmaterial", datei: "../material/index.html"}
quiz_zeit: 80
quiz:
  - lo: "1.4"
    frage: Was bezeichnet ISO 19650-1 als Informationsmodell?
    antworten:
      - {text: "Das dreidimensionale Bauwerksmodell einer Fachplanung.", rueck: "Das ist ein Fachmodell und nur ein Teil des Informationsmodells."}
      - {text: "Einen Satz strukturierter und unstrukturierter Informationscontainer.", richtig: true, rueck: "Dazu gehören Modelle, Pläne, Listen und Dokumente."}
      - {text: "Die Datenbank einer BIM-Software.", rueck: "Die Datenbank ist ein Werkzeug, kein Begriff der Norm."}
      - {text: "Die Gesamtheit aller IFC-Dateien eines Projekts.", rueck: "Unstrukturierte Informationen wie Protokolle und PDF-Pläne fehlen in dieser Aufzählung."}
  - lo: "1.4"
    frage: Welches Beispiel ist ein Informationscontainer?
    antworten:
      - {text: "Eine Wand im Architekturmodell.", rueck: "Die Wand ist Inhalt eines Containers."}
      - {text: "Das Merkmal Feuerwiderstandsklasse.", rueck: "Ein Merkmal ist Inhalt eines Containers."}
      - {text: "Ein Ausführungsplan als PDF-Datei mit eindeutigem Namen.", richtig: true, rueck: "Die Datei ist benannt, gespeichert und abrufbar."}
      - {text: "Eine Besprechung auf der Baustelle.", rueck: "Erst das Protokoll der Besprechung ist ein Informationscontainer."}
  - lo: "1.4"
    frage: Welche Aussage zum Asset-Informationsmodell trifft zu?
    antworten:
      - {text: "Das AIM entsteht erst nach Ablauf aller Gewährleistungsfristen.", rueck: "Das AIM übernimmt bereits bei der Übergabe Informationen aus dem PIM."}
      - {text: "Das AIM unterstützt Betrieb und Instandhaltung eines Assets.", richtig: true, rueck: "Es wird im Betrieb fortgeschrieben."}
      - {text: "Das AIM ist eine Kopie des vollständigen PIM.", rueck: "Übernommen wird nur ein festgelegter Teil des PIM."}
      - {text: "Das AIM enthält nur Geometrie.", rueck: "Das AIM enthält vor allem Daten zu Anlagen, Räumen und Wartung."}
  - lo: "1.6"
    frage: Ein Architekturbüro übergibt ein detailliertes 3D-Modell ohne Raumnummern, Nutzungsarten und Materialangaben. Welche Aussage trifft zu?
    antworten:
      - {text: "Das Modell ist ein vollständiges Informationsmodell, weil die Geometrie vollständig ist.", rueck: "Ohne Merkmale lässt sich das Modell nicht auswerten."}
      - {text: "Das Modell erfüllt die Anforderungen an ein AIM, weil es den Ausführungsstand zeigt.", rueck: "Ohne Raum- und Anlagendaten fehlt dem Betreiber die Grundlage."}
      - {text: "Das Modell stellt das Gebäude dar, enthält aber kaum auswertbare Informationen.", richtig: true, rueck: "Das Modell lässt sich betrachten, aber nicht filtern oder auswerten."}
      - {text: "Das Modell ist für den Betrieb wertlos.", rueck: "Die Aussage ist zu absolut. Das Modell kann mit Merkmalen angereichert werden."}
  - lo: "1.6"
    frage: Welche Information gehört nicht zum Projektinformationsmodell?
    antworten:
      - {text: "Ein Protokoll der Planungsbesprechung.", rueck: "Das Protokoll entsteht in der Bereitstellungsphase."}
      - {text: "Ein Kollisionsbericht.", rueck: "Der Bericht entsteht in der Bereitstellungsphase."}
      - {text: "Die Wartungsrechnung aus dem dritten Betriebsjahr.", richtig: true, rueck: "Die Rechnung entsteht im Betrieb und gehört zum AIM."}
      - {text: "Ein Foto vom Baufortschritt.", rueck: "Das Foto entsteht in der Bereitstellungsphase."}
begriffe:
  - {begriff: Informationsmodell, text: "Satz strukturierter und unstrukturierter Informationscontainer (ISO 19650-1)."}
  - {begriff: Informationscontainer, text: "Benannte, dauerhaft gespeicherte Menge an Informationen, die sich aus einer Datei-, System- oder Anwendungsablage abrufen lässt."}
  - {begriff: Strukturierte Information, text: "Information, die eine Software auswerten kann, zum Beispiel Modell, Raumliste, Datenbank."}
  - {begriff: Unstrukturierte Information, text: "Information, die nur ein Mensch deutet, zum Beispiel PDF-Plan, Foto, Protokoll, E-Mail."}
  - {begriff: Metadaten, text: "Angaben über einen Informationscontainer, zum Beispiel Name, Revision, Status und Verfasser."}
  - {begriff: PIM, text: "Projektinformationsmodell (project information model). Informationsmodell der Bereitstellungsphase."}
  - {begriff: AIM, text: "Asset-Informationsmodell (asset information model). Informationsmodell der Betriebsphase."}
  - {begriff: Asset, text: "Gegenstand, der für eine Organisation einen Wert hat, zum Beispiel Gebäude, Brücke oder Lüftungsanlage."}
  - {begriff: Bereitstellungsphase, text: "Planung, Ausführung und Inbetriebnahme (delivery phase, Begriff nach DIN EN ISO 19650-1, 3.2.11)."}
  - {begriff: Betriebsphase, text: "Nutzung, Betrieb und Instandhaltung (operational phase)."}
  - {begriff: Auftraggeber, text: "Partei, die Informationen beauftragt und empfängt (appointing party)."}
  - {begriff: Auftragnehmer, text: "Partei, die Informationen liefert (appointed party). Der federführende Auftragnehmer (lead appointed party) bündelt die Lieferungen eines Teams."}
  - {begriff: CDE, text: "Common Data Environment, gemeinsame Datenumgebung. Vereinbarte Quelle für alle Informationscontainer eines Projekts (Seite 08)."}
quellen:
  - {text: "DIN EN ISO 19650-1:2019-08, Abschnitt 3 Begriffe", pruefen: "Wortlaut der deutschen Fassung zu prüfen"}
  - {text: "ISO 19650-1, Edition 2 als Entwurf (DIS), Entwurf DIN EN ISO 19650-1:2026-04", url: "https://www.iso.org/standard/89703.html"}
  - {text: "DIN EN ISO 19650-2:2019-08, deutsche Benennungen der Parteien", pruefen: "Benennungen appointing party, lead appointed party, appointed party zu prüfen"}
  - {text: "Dalux Support: Status metadata for files, abgerufen am 10.12.2026", url: "https://support.dalux.com/hc/en-us/articles/8130293824028-Status-metadata-for-files"}
  - {text: "buildingSMART: LOF-bSI-Basis-D, Version 4.1, Lernziele 1.4 und 1.6", url: "https://www.bht-berlin.de/fileadmin/oe/fsi/Dateien_BIM/Lernziele_Foundation.pdf"}
  - {text: "Deck 035 Vertiefung ISO 19650 (Folien 5, 6, 12, 13, 15)"}
---

## Einstieg: Was gehört zum Modell? {data-zeit="0" data-art="Einstieg"}

Ein Bürogebäude wird nach drei Jahren Planung und Bau an den Bauherrn übergeben. Der Bauherr erhält ein Bauwerksmodell, 400 Pläne als PDF, ein Raumbuch, die Wartungsanleitungen der Lüftungsanlage und einen Ordner mit Abnahmeprotokollen.

??? punkt "Arbeitsauftrag: notieren, welche dieser Bestandteile zum Modell zählen."
    Die meisten Studierenden nennen nur das Bauwerksmodell. Die Pläne, das Raumbuch und die Protokolle gelten als Beiwerk. Diese Einheit zeigt, dass ISO 19650 alle Bestandteile zu einem Informationsmodell zählt.

??? punkt "Ein Informationsmodell ist mehr als ein 3D-Modell."
    Das 3D-Modell ist ein Teil des Informationsmodells. Für den Betrieb sind Raumbuch und Wartungsanleitungen oft wichtiger als die Geometrie. Für die Klärung eines Streits über Mehrkosten zählt das Protokoll.

## 1 Informationsmodell {data-zeit="5" data-art="Inhalt"}

??? punkt "ISO 19650-1 beschreibt ein Informationsmodell als Satz strukturierter und unstrukturierter Informationscontainer."
    Ein Informationsmodell besteht aus Dateien, Datensätzen und Dokumenten. Die Geometrie eines Bauwerks ist darin eine Information unter vielen.

    Ein Koordinationsmodell ist ein Modell für die virtuelle Koordination verschiedener Disziplinen und Gewerke in den Phasen der Planung und des Bauens. Es führt multidisziplinäre Konstruktions- und Planungsdaten in einem zentralen Koordinations- oder Gesamtmodell zusammen. Zuständig ist die BIM-Gesamtkoordination (Deck 020, Folie 20, in Anlehnung an Dirk Hennings). Nicht jeder Beteiligte arbeitet im selben Modell (Deck 020, Folie 24).

    ![Das Koordinationsmodell setzt sich aus Fachmodellen zusammen. Ein Fachmodell kann aus mehreren Teilmodellen bestehen.](bilder/02-fachmodell-teilmodell.png)

    <span class="pruefen">Wortlaut der deutschen Fassung zu prüfen</span>

??? punkt "Strukturierte Information kann eine Software auswerten."
    Beispiele sind ein Bauwerksmodell mit Bauteileigenschaften, eine Raumliste als Tabelle und eine Datenbank mit Anlagendaten. Eine Software kann aus strukturierter Information Mengen ermitteln, Listen filtern und Prüfregeln anwenden.

    Deck 020, Folie 22, zeigt den Unterschied am Grundriss. In der 2D-Zeichnung ist eine Wand eine Linie. Im Bauwerksmodell ist dieselbe Wand ein Bauteil mit einer Liste von Eigenschaften, zum Beispiel Typ, Dicke, Material und Brandschutzanforderung. Deck 020, Folie 21, zeigt ein Raumbuch mit Informationsangaben je Raum. Auch das Raumbuch ist strukturierte Information, wenn jede Angabe in einer eigenen Spalte steht.

??? punkt "Unstrukturierte Information kann nur ein Mensch lesen und deuten."
    Beispiele sind ein Plan als PDF, ein Foto vom Baufortschritt, ein Besprechungsprotokoll und eine E-Mail. Auch diese Information gehört zum Informationsmodell, wenn das Projekt sie benötigt.

??? punkt "Viele Entscheidungen eines Projekts stehen in unstrukturierter Information."
    Abstimmungen stehen in E-Mails, Messenger-Nachrichten und Protokollen. Ein Projekt, das nur das 3D-Modell verwaltet, verliert diese Informationen. Informationsmanagement nach ISO 19650 regelt deshalb den Umgang mit allen Informationscontainern.

??? punkt "Informationsmanagement steuert den Fluss von den Anforderungen bis zu den Informationsmodellen."
    BIM 1, Vorlesung 01, Folie 9, zeigt die Kette in vier Schritten: 1. Informationsbesteller, 2. Anforderungen (AIA/AIR), 3. Informationsbereitsteller, 4. Informationsmodelle. Die Folie zitiert dazu: „Informationsmanagement unterscheidet sich fundamental von der reinen Informationserzeugung. Es ist die prozessuale Steuerung des Flusses von Anforderungen hin zu strukturierten Modellen.“

    Die ISO 19650 betrachtet BIM primär aus der Perspektive des Auftraggebers, um den gesamten Lebenszyklus eines Assets normgerecht abzubilden (BIM 1, Vorlesung 01, Folie 9). Seite 04 stellt die Normenreihe vor, Seite 06 die Anforderungen des Auftraggebers.

## 2 Informationscontainer {data-zeit="15" data-art="Inhalt"}

??? punkt "Ein Informationscontainer ist eine benannte, dauerhaft gespeicherte Menge an Informationen."
    Der Container lässt sich aus einer Datei-, System- oder Anwendungsablage abrufen. Beispiele sind eine IFC-Datei, ein Plan als PDF, eine Tabelle und ein Datensatz in einer Datenbank.

    <span class="pruefen">Definition sinngemäß nach ISO 19650-1, Wortlaut zu prüfen</span>

??? punkt "Metadaten zeigen, ob ein Container aktuell, geprüft und freigegeben ist."
    Metadaten sind Angaben über den Container, zum Beispiel eindeutiger Name, Revision, Status und Verfasser. In einer gemeinsamen Datenumgebung wie Dalux stehen diese Angaben an jeder Datei. Seite 08 behandelt Status und Revision ausführlich.

??? punkt "Der Name eines Containers folgt einem vereinbarten Schema."
    Der Name `GS-ARC-ZZ-02-M3-A-0001` bezeichnet ein Architekturmodell des 2. Obergeschosses einer Grundschule. Er enthält Projekt, Verfasser, Bereich, Geschoss, Containertyp, Fachplanung und laufende Nummer. Revision und Status stehen als Metadaten am Container und nicht im Namen.

    <span class="pruefen">Schema angelehnt an den britischen nationalen Anhang zu ISO 19650-2, für Deutschland zu prüfen</span>

## 3 Projektinformationsmodell und Asset-Informationsmodell {data-zeit="25" data-art="Inhalt"}

??? punkt "Das Projektinformationsmodell (PIM) ist das Informationsmodell der Bereitstellungsphase."
    Die Bereitstellungsphase umfasst Planung, Ausführung und Inbetriebnahme. Das PIM enthält alle Informationen, die das Projektteam dafür erzeugt und benötigt: Fachmodelle, Pläne, Kollisionsberichte, Terminpläne und Protokolle.

    ![Das 3D-Modell ist ein Teil des Projektinformationsmodells. Zum PIM gehören auch Pläne, Tabellen, Berichte und Dokumente.](bilder/02-3d-modell-pim.jpg)

??? punkt "Ein 3D-Modell ist nur ein möglicher Bestandteil des PIM, aber nicht das PIM selbst."
    Deck 035, Folie 5, definiert: „Das PIM (Projekt-Informationsmodell) ist die strukturierte Gesamtheit aller für die Planungs-, Bau- und Inbetriebnahmephase eines Projekts erforderlichen und erzeugten Informationen, die in Form von Informationscontainern organisiert und fortgeschrieben werden.“

    Das PIM umfasst neben 3D-Modellen auch 2D-Pläne, Listen, Protokolle, Termin- und Kostendaten sowie weitere Informationscontainer in einer klaren und sauberen Struktur. Die Folie fasst zusammen: Nicht jedes PIM ist nur ein Modell, aber jedes Modell kann Teil eines PIM sein.

??? punkt "PIM und AIM unterscheiden sich in Phase, Zweck, Zustand und Beteiligten."
    BIM 1, Vorlesung 01, Folien 12 bis 14, stellt die beiden Begriffe gegenüber.

    | Kriterium | PIM (Project Information Model) | AIM (Asset Information Model) |
    | --- | --- | --- |
    | Normative Definition | Informationsmodell für die Bereitstellungsphase (Planen und Bauen) nach ISO 19650-1, 3.3.10 | Informationsmodell für die Betriebsphase (Nutzung) nach ISO 19650-1, 3.3.9 |
    | Lebenszyklusphase | Bereitstellungsphase (Planung, Ausführung) | Betriebsphase (Nutzung, Erhaltung) |
    | Primärer Zweck | Unterstützt die Durchführung und Lieferung des Bauprojekts. Dient als Arbeitsgrundlage für Fachplaner und ausführende Firmen. | Unterstützt das Asset-Management und das Facility Management (FM). Repräsentiert den exakten As-built-Zustand des fertiggestellten Bauwerks. |
    | Primärer Fokus | Konstruktion, Machbarkeit, Baukoordination | Bewirtschaftung, Wartung, Facility Management |
    | Typische Inhalte | Detaillierte Projektgeometrie (Konstruktion), Zeitplanung (4D), Bauweisen, Kostenberechnungen. Das PIM wächst progressiv während der Planungs- und Bauphase (Work in Progress). | Wartungsanforderungen, Leistungsdaten, Zertifikate, Anlagenkennzeichnung für den Betrieb. Direkte Verknüpfung mit dem CAFM-Zielsystem des Betreibers. |
    | Modellzustand | Dynamisch, Work in Progress, progressiver Aufbau | Statischer, As-built, Repräsentation des Bestands |
    | Hauptakteure | Planer, Bauunternehmen, BIM-Gesamtkoordination | Eigentümer, Betreiber, Facility Manager |


??? punkt "Das Asset-Informationsmodell (AIM) ist das Informationsmodell der Betriebsphase."
    Ein Asset ist ein Gegenstand, der für eine Organisation einen Wert hat, zum Beispiel ein Gebäude, eine Brücke oder eine Lüftungsanlage. Das AIM enthält die Informationen für Betrieb, Wartung und spätere Umbauten.

??? punkt "Bei der Übergabe wird ein festgelegter Teil des PIM in das AIM übernommen."
    ![Kreislauf aus PIM und AIM: Bei der Übergabe fließt ein festgelegter Teil des PIM in das AIM. Bei einem Umbau liefert das AIM die Ausgangsdaten für ein neues PIM.](abb/02-pim-aim.svg){.abb}

    Welche Informationen übernommen werden, legt der Auftraggeber vorab fest (Seite 06). Ein Kollisionsbericht aus Leistungsphase 5 wird in der Regel nicht übernommen. Die Anlagendaten der Lüftungsanlage werden übernommen.

??? punkt "Bei der Übergabe wird das PIM gefiltert. Nur vertraglich geforderte Betriebsdaten fließen in das AIM."
    BIM 1, Vorlesung 01, Folie 15, zeigt die Datenverarbeitung im Gebäudebetrieb als Trichter. Das PIM wächst in der Planungs- und Bauphase durch unzählige bautechnische Details, zum Beispiel Hilfskonstruktionen und Schalungspläne. Bei der Übergabe (Handover) wird rigoros gefiltert. Es werden ausschließlich die vertraglich geforderten, betriebsrelevanten Daten aus dem PIM extrahiert und in das AIM überführt. Ziel ist die strenge Vermeidung von Datenmüll im FM-System.

    Deck 035, Folie 15, beschreibt den Lebenszyklus als Folge PIM, Übergabe und Abnahme, AIM. Die Projektphase regelt ISO 19650-2, die Betriebsphase ISO 19650-3. Mit dem Projektabschluss erfolgt eine kontrollierte Übergabe: Geprüfte Information wird übernommen und bildet die Grundlage des AIM. Das AIM wird im Betrieb fortgeschrieben. Es ist kein Endstand, sondern ein „lebendes“ Informationsmodell.

??? punkt "Zwei Irrtümer zu PIM und AIM sind in der Praxis verbreitet."
    BIM 1, Vorlesung 01, Folie 16, nennt zwei typische Missverständnisse.

    | Irrtum | Mythos | Fakt |
    | --- | --- | --- |
    | Software-Irrtum | PIM und AIM sind eigenständige Softwareprodukte. | PIM und AIM sind Informations-Zusammenstellungen (strukturierte Modelle und unstrukturierte Dokumente) auf einem CDE, völlig unabhängig von einer spezifischen Softwaremarke. |
    | Datenübergabe-Irrtum | Am Ende des Bauprojekts wird das gesamte PIM automatisch als 1:1-Kopie zum AIM. | Nur die in den AIR vertraglich spezifizierten und geforderten Betriebsdaten fließen ins AIM. Alles andere verbleibt im Langzeitarchiv des PIM. |

??? punkt "Bei einem Umbau liefert das AIM die Ausgangsdaten für ein neues PIM."
    Der Informationsfluss bildet einen Kreislauf über den Lebenszyklus. Je besser das AIM gepflegt ist, desto weniger Bestand muss vor einem Umbau neu erfasst werden.

## 4 Management vor Koordination {data-zeit="35" data-art="Inhalt"}

??? punkt "Wer koordiniert, ohne vorher Anforderungen festzulegen, erhält ein geometrisch perfektes, aber unbrauchbares Modell."
    BIM 1, Vorlesung 01, Folie 7, vergleicht zwei Szenarien.

    | Koordination ohne vorheriges Management | Management als Fundament |
    | --- | --- |
    | Es werden Kollisionen geprüft, die bautechnisch irrelevant sind. | OIR, PIR und AIR sind vorab klar definiert. |
    | Daten für den Betrieb fehlen, da sie nie bestellt wurden. | Die Koordination prüft gezielt nur die vertraglich geschuldeten Attribute. |
    | Resultat: ein geometrisch perfektes, aber informationstechnisch unbrauchbares Modell. | Resultat: ein effizienter Übergang in die Betriebsphase. |

??? punkt "Management ist das Fundament, Koordination ist der Aufbau."
    BIM 1, Vorlesung 01, Folie 8, beschreibt diese Logik als Gebäude. Das Fundament ist das Management: Zuerst wird definiert, was geliefert werden muss, in den Auftraggeber-Informationsanforderungen (AIA), im BIM-Abwicklungsplan (BAP) und in Richtlinien. Der Aufbau ist die Koordination: Danach wird geprüft, ob richtig geliefert wurde, mit Modellprüfung, Kollisionsprüfung (Clash Detection) und Issue Management. Das Management setzt die Regeln, die Koordination erzwingt deren Einhaltung.

??? punkt "Drei Kernaussagen fassen die Begriffe zusammen."
    BIM 1, Vorlesung 01, Folie 17:

    1. BIM-Basiswissen (openBIM, IFC, Rollen) ist die zwingende Voraussetzung, um Informationsmanagement nach ISO 19650 betreiben zu können.
    2. Management, also das Setzen von Regeln und Anforderungen, kommt logisch und zeitlich immer vor der Koordination, also der Modellprüfung.
    3. Das PIM dient der Bereitstellung (Planung und Errichtung). Das AIM dient dem Betrieb. Nur gefilterte, relevante Daten gehen vom PIM in das AIM über.

## Beispiel aus der Baupraxis: Die Brandschutzklappen im Labor {data-zeit="40" data-art="Beispiel"}

??? punkt "Das Facility Management einer Hochschule fragt nach den Wartungsintervallen aller Brandschutzklappen im neuen Laborgebäude."
    Im PIM liegen die Brandschutzklappen als Bauteile im TGA-Modell vor. Die Wartungsintervalle stehen in den Herstellerunterlagen als PDF.

??? punkt praxis "Praxisproblem: Der Betreiber erhält das vollständige Projektarchiv statt eines AIM."
    **Befund.** Bei der Übergabe erhält das Facility Management einen Ordner mit 30 GB Planständen, Modellen und Herstellerunterlagen. Die Wartungsintervalle der Brandschutzklappen müssen aus 200 PDF-Dateien herausgesucht werden.

    **Ursache.** Der Auftraggeber hat nicht festgelegt, welche Informationen das AIM enthalten muss. Das Projektteam hat deshalb alles übergeben, was im PIM lag.

    **Abhilfe.** Der Auftraggeber fordert die Wartungsintervalle als Merkmal jeder Brandschutzklappe. Die Übergabe wird gegen diese Anforderung geprüft.

## Übung 02: Informationen dem PIM und dem AIM zuordnen {.uebung data-zeit="50" data-art="Übung" data-dauer="ca. 30 min, Partnerarbeit, Teil d am Rechner in Dalux"}

Die Übung prüft die Lernziele 1.4 und 1.6.

??? punkt "Material: zehn Informationscontainer eines Laborneubaus"
    | Nr. | Informationscontainer |
    | --- | --- |
    | 1 | Architekturmodell Leistungsphase 5 als IFC-Datei |
    | 2 | Kollisionsbericht TGA gegen Tragwerk vom 14.03. |
    | 3 | Wartungsvertrag für die Aufzugsanlage |
    | 4 | Raumbuch mit Raumnummern, Flächen und Nutzungsarten |
    | 5 | E-Mail der Tragwerksplanung zur Verschiebung eines Deckendurchbruchs |
    | 6 | Revisionsunterlagen der Lüftungsanlage mit Herstellerangaben |
    | 7 | Bauzeitenplan des Generalunternehmers |
    | 8 | Wartungsprotokoll der Brandmeldeanlage aus dem zweiten Betriebsjahr |
    | 9 | Bestandsmodell nach Fertigstellung (Ausführungsstand) |
    | 10 | Foto des Baufortschritts vom Rohbau 1. OG |

    Für Teil d stellt die Lehrperson ein Übungsprojekt in Dalux mit aktivierten Statuswerten bereit ([Übungsmaterial](../material/index.md)). Ohne Zugang bearbeiten Sie Teil d an einem Bildschirmfoto der Dateiansicht.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Ordnen Sie jeden Informationscontainer einer Gruppe zu: nur PIM, PIM mit Übernahme in das AIM, erst im Betrieb im AIM. | Tabelle mit zehn Zuordnungen |
| b | Begründen Sie die Zuordnung der Container 4, 5 und 9 in je einem Satz. | Drei Begründungssätze |
| c | Kennzeichnen Sie jeden Informationscontainer als strukturiert oder unstrukturiert. | Zehn Kennzeichnungen |
| d | Öffnen Sie in Dalux die Datei des Architekturmodells. Notieren Sie Name, Revision, Status und Verfasser aus den Metadaten. | Vier Metadatenwerte |

??? punkt loesung "Musterlösung"
    **Teil a.**

    | Nr. | Gruppe |
    | --- | --- |
    | 1 | nur PIM |
    | 2 | nur PIM |
    | 3 | erst im Betrieb im AIM |
    | 4 | PIM mit Übernahme in das AIM |
    | 5 | nur PIM |
    | 6 | PIM mit Übernahme in das AIM |
    | 7 | nur PIM |
    | 8 | erst im Betrieb im AIM |
    | 9 | PIM mit Übernahme in das AIM |
    | 10 | nur PIM |

    Der Wartungsvertrag (3) kann auch während der Bereitstellungsphase abgeschlossen werden. Die Zuordnung „PIM mit Übernahme“ ist dann ebenfalls richtig, wenn die Begründung den Zeitpunkt nennt.

    **Teil b.** Container 4: Das Raumbuch entsteht in der Planung und enthält Raumnummern und Flächen, die der Betreiber für die Flächenverwaltung benötigt. Container 5: Die E-Mail dokumentiert eine Abstimmung der Planung, deren Ergebnis in die Fachmodelle eingeflossen ist. Container 9: Das Bestandsmodell bildet den ausgeführten Zustand ab und dient dem Betreiber als Grundlage für Betrieb und Umbau.

    **Teil c.** Strukturiert sind 1, 4, 7 und 9. Unstrukturiert sind 2, 3, 5, 6, 8 und 10. Der Kollisionsbericht (2) ist strukturiert, wenn er als BCF-Datei vorliegt. Beide Antworten sind richtig, wenn das Format genannt wird.

    **Teil d.** Die Werte hängen vom Übungsprojekt ab. Bewertet wird, ob alle vier Angaben aus den Metadaten stammen und nicht aus dem Dateinamen abgeleitet sind. Ergebnis im vorbereiteten Übungsprojekt: Name `GS-ARC-ZZ-ZZ-M3-A-0001.ifc`, Revision P02, Status Geteilt, Verfasser Architekturbüro.

    **Bewertung.** Teil a 5 Punkte (je zwei richtige Zuordnungen 1 Punkt), Teil b 3 Punkte, Teil c 2 Punkte (ab sieben richtigen 1 Punkt, ab neun 2 Punkte), Teil d 2 Punkte. Summe 12 Punkte, bestanden ab 7 Punkten.

    **Häufiger Fehler in Teil a.** Das Architekturmodell der Leistungsphase 5 wird dem AIM zugeordnet. In das AIM wird der ausgeführte Zustand übernommen, nicht ein Planungsstand.
