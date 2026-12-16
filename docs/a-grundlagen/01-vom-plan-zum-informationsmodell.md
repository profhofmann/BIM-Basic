---
title: Vom Plan zum Informationsmodell
teil: A
teil_titel: Grundlagen
seite: 1
ue: 2
foundation: {termin: 1, praesenz: 25, selbststudium: 40, hinweis: "Einstieg, die fünf BIM-Faktoren und Übung 01 in Präsenz, Quiz im Selbststudium"}
einleitung: >-
  Eine CAD-Linie zeigt eine Wand. Ein Objekt im Bauwerksinformationsmodell ist eine Wand
  und kennt ihr Material, ihre Dicke und ihre Feuerwiderstandsklasse. Diese Einheit zeigt,
  wie es zu diesem Wechsel kam und was BIM nach VDI 2552 Blatt 2 bedeutet.
zeichnung: abb/01-linie-koerper-objekt.svg
lernziele:
  - {lo: "1.1", text: "Einflussfaktoren benennen, die zur Entwicklung von BIM geführt haben."}
  - {lo: "1.2", text: "BIM nach VDI 2552 Blatt 2 definieren."}
  - {lo: "2.1", text: "begründen, warum die Bauwirtschaft kollaborative Arbeitsweisen benötigt."}
ablauf:
  - {start: 0, dauer: 10, titel: Einstieg}
  - {start: 10, dauer: 40, titel: Inhalt}
  - {start: 50, dauer: 10, titel: Beispiel}
  - {start: 60, dauer: 15, titel: Übung 01, art: uebung}
  - {start: 75, dauer: 15, titel: Quiz}
unterlagen:
  - {titel: "Übungsblatt (PDF)", datei: "unterlagen/01-uebungsblatt.pdf"}
  - {titel: "Seite als PDF", datei: "unterlagen/01-seite.pdf"}
quiz_zeit: 75
quiz:
  - lo: "1.1"
    frage: Welche Entwicklung hat zur Verbreitung von BIM beigetragen?
    antworten:
      - {text: "Die Arbeitsproduktivität der Bauwirtschaft ist langsamer gestiegen als die der Gesamtwirtschaft.", richtig: true, rueck: "Der Rückstand der Produktivität ist ein zentraler Einflussfaktor."}
      - {text: "Die Zahl der Fachplanungen je Projekt ist gesunken.", rueck: "Die Zahl ist gestiegen, vor allem in der technischen Gebäudeausrüstung."}
      - {text: "Die Bauwirtschaft gehört zu den am stärksten digitalisierten Branchen.", rueck: "Im Branchenvergleich gehört sie zu den am wenigsten digitalisierten."}
      - {text: "CAD hat den Linien einer Zeichnung eine Bauteilbedeutung gegeben.", rueck: "CAD-Linien tragen keine Bauteilbedeutung."}
  - lo: "1.1"
    frage: Worin unterscheidet sich ein Bauteil im Bauwerksinformationsmodell von einer Linie in einer CAD-Zeichnung?
    antworten:
      - {text: "Das Bauteil wird dreidimensional dargestellt.", rueck: "Auch CAD 3D stellt Körper dar, ohne sie als Bauteile zu kennen."}
      - {text: "Das Bauteil trägt Eigenschaften, die eine Software auswerten kann.", richtig: true, rueck: "Aus den Eigenschaften leitet die Software Mengen, Listen und Pläne ab."}
      - {text: "Das Bauteil lässt sich als PDF ausgeben.", rueck: "Das gilt für jede Zeichnung."}
      - {text: "Das Bauteil ist farbig dargestellt.", rueck: "Die Darstellung sagt nichts über den Informationsgehalt aus."}
  - lo: "1.2"
    frage: Wie ordnet VDI 2552 Blatt 2 den Begriff BIM ein?
    antworten:
      - {text: "Als Software zur Bauwerksmodellierung.", rueck: "Software ist das Werkzeug, nicht die Methode."}
      - {text: "Als Dateiformat für den Modellaustausch.", rueck: "Das beschreibt IFC. Seite 11 behandelt dieses Format."}
      - {text: "Als Methodik für Planung, Ausführung und Betrieb von Bauwerken.", richtig: true, rueck: "Die Definition nennt außerdem den kollaborativen Ansatz und das gemeinsam genutzte Modell."}
      - {text: "Als Leistungsphase nach HOAI.", rueck: "Die HOAI kennt keine BIM-Leistungsphase."}
  - lo: "1.2"
    frage: Ein Planungsbüro modelliert ein Gebäude vollständig in 3D. Die Fachplaner erhalten weiterhin nur PDF-Pläne per E-Mail. Welche Aussage trifft nach VDI 2552 Blatt 2 zu?
    antworten:
      - {text: "Das Büro wendet BIM an, weil ein Bauwerksinformationsmodell vorliegt.", rueck: "Das Modell allein erfüllt die Definition nicht."}
      - {text: "Das Büro wendet BIM nicht vollständig an, weil das Modell nicht gemeinschaftlich genutzt wird.", richtig: true, rueck: "Die Definition verlangt die gemeinschaftliche Nutzung des Modells."}
      - {text: "Das Büro wendet BIM an, weil es eine BIM-Software einsetzt.", rueck: "Software ist kein Merkmal der Definition."}
      - {text: "Die Frage lässt sich erst im Betrieb beantworten.", rueck: "Die Definition gilt bereits für die Planung."}
  - lo: "2.1"
    frage: Warum benötigen Bauprojekte kollaborative Arbeitsweisen?
    antworten:
      - {text: "Weil jede Fachplanung auf Informationen anderer Beteiligter aufbaut und an jeder Übergabe Informationen verloren gehen können.", richtig: true, rueck: "Eine gemeinsame Datengrundlage verringert die Zahl der Übergaben."}
      - {text: "Weil die HOAI eine gemeinsame Software vorschreibt.", rueck: "Die HOAI regelt keine Software."}
      - {text: "Weil Bauprojekte üblicherweise von einem einzigen Unternehmen geplant und gebaut werden.", rueck: "Das Gegenteil trifft zu. Mehrere Unternehmen arbeiten auf Zeit zusammen."}
      - {text: "Weil E-Mail als Kommunikationsweg unzulässig ist.", rueck: "E-Mail ist zulässig, sichert aber keinen eindeutigen Informationsstand."}
  - frage: Ein Büro kauft eine neue Autorensoftware, legt aber keine Abläufe für Prüfung und Freigabe fest. Welcher BIM-Faktor nach VDI/BS-MT 2552 Blatt 8.1 bleibt dabei unberücksichtigt?
    antworten:
      - {text: "Prozesse", richtig: true, rueck: "Prüfung und Freigabe sind Abläufe. Die Software gehört zum Faktor Technologie."}
      - {text: "Technologie", rueck: "Die Software ist Teil der Technologie. Dieser Faktor ist berücksichtigt."}
      - {text: "Daten", rueck: "Der Faktor Daten betrifft die Informationen im Modell. Die Frage betrifft Abläufe."}
      - {text: "Keiner, Software genügt für die Einführung", rueck: "Blatt 8.1 bezieht die Basiskenntnisse auf alle fünf Faktoren."}
begriffe:
  - {begriff: Kollaboration, text: "Höchste Stufe der Zusammenarbeit. Die Beteiligten entwickeln Lösungen von Anfang an gemeinsam und digital gestützt. Sie setzt Kommunikation, Koordination und Kooperation voraus."}
  - {begriff: "BIM-Faktoren", text: "Fünf Bereiche nach VDI/BS-MT 2552 Blatt 8.1, die ein Projekt oder Unternehmen für BIM gestalten muss: Menschen, Prozesse, Daten, Technologie und Rahmenbedingungen."}
  - {begriff: CAD, text: "Computer-Aided Design. Rechnergestütztes Zeichnen und Konstruieren."}
  - {begriff: Bauwerksinformationsmodell, text: "Digitales Abbild eines Bauwerks aus Objekten mit Eigenschaften. Kurz: Modell."}
  - {begriff: Objekt, text: "Bauteil oder Raum im Modell, den die Software als solchen erkennt."}
  - {begriff: Eigenschaft, text: "Information an einem Objekt, zum Beispiel Material oder Dicke."}
  - {begriff: TGA, text: "Technische Gebäudeausrüstung, zum Beispiel Heizung, Lüftung und Elektro."}
  - {begriff: Fachmodell, text: "Modell einer Fachplanung, zum Beispiel Tragwerk oder TGA."}
  - {begriff: Koordinationsmodell, text: "Zusammenführung der Fachmodelle zur gemeinsamen Prüfung."}
  - {begriff: BIM-Koordination, text: "Rolle, die Fachmodelle zusammenführt und prüft."}
quellen:
  - {text: "VDI/BS-MT 2552 Blatt 8.1:2019-01 Building Information Modeling, Qualifikationen, Basiskenntnisse, Abschnitt 5 (fünf BIM-Faktoren)"}
  - {text: "Deck 020 Basiswissen Koordination, Version 02.0 (Folie 7 Definition Kollaboration, Folie 19 Pyramide der Zusammenarbeit)"}
  - {text: "DB Netz AG: Kollaboratives Arbeiten als Qualitätskriterium von BIM", url: "https://www1.deutschebahn.com/db-netz-bim/Standards/Kollaboratives-Arbeiten-als-Qualitaetskriterium-von-BIM-5536964", pruefen: "Erreichbarkeit der Seite zu prüfen"}
  - {text: "Deck 010 Einführungsvorlesung, Version 02.3 (Folie 18, Lernziele mit den fünf BIM-Faktoren in abweichender Benennung; Folien 47 und 48, Herleitung Tätigkeit, Modell, Methode)"}
  - {text: "VDI 2552 Blatt 2: Building Information Modeling, Begriffe", pruefen: "Ausgabestand und Wortlaut zu prüfen"}
  - {text: "DIN SPEC 91400: Building Information Modeling, Klassifikation nach STLB-Bau", pruefen: "Titel und Wortlaut zu prüfen"}
  - {text: "McKinsey Global Institute (2017): Reinventing Construction. A Route to Higher Productivity", pruefen: "Zahlen zu prüfen"}
  - {text: "BauInfoConsult (2025): BIM-Monitor", pruefen: "bibliografische Angaben zu ergänzen"}
  - {text: "van Nederveen, G. A.; Tolman, F. P. (1992): Modelling multiple views on buildings. Automation in Construction 1 (3)", pruefen: "zu prüfen"}
  - {text: "BMVI (2015): Stufenplan Digitales Planen und Bauen"}
  - {text: "buildingSMART: LOF-bSI-Basis-D, Version 4.1, Lernziele 1.1, 1.2 und 2.1", url: "https://www.bht-berlin.de/fileadmin/oe/fsi/Dateien_BIM/Lernziele_Foundation.pdf"}
---

## Einstieg: Welche Datei beantwortet die Frage? {data-zeit="0" data-art="Einstieg"}

Der Bauherr eines Bürogebäudes fragt nach der Nettoraumfläche aller Besprechungsräume im 2. Obergeschoss. Ihnen liegt der Grundriss als PDF vor. Außerdem liegt dasselbe Geschoss als Bauwerksinformationsmodell, kurz Modell, vor.

??? punkt "Im PDF lesen Sie jeden Flächenstempel einzeln ab und addieren von Hand."
    Sie suchen im Plan die Räume mit der Bezeichnung Besprechung. Sie lesen zwei Flächenstempel ab und addieren die Werte. Ob die Stempel zum aktuellen Planstand passen, erkennen Sie am PDF nicht.

    ![Grundriss des 2. Obergeschosses mit neun Räumen und Flächenstempeln. Die zwei Besprechungsräume sind hervorgehoben.](abb/01-grundriss.svg){.abb}

??? punkt "Im Modell filtern Sie die Räume nach ihrer Nutzung und lesen die Summe ab."
    Jeder Raum ist im Modell ein Objekt mit den Eigenschaften Nummer, Nutzung und Fläche. Die Software filtert die Raumliste nach der Nutzung Besprechung und bildet die Summe.

    | Nummer | Nutzung | Fläche |
    | --- | --- | --- |
    | 2.04 | Besprechung | 35,00 m² |
    | 2.07 | Besprechung | 22,50 m² |
    | Summe | 2 Räume | **57,50 m²** |

??? punkt "Der Unterschied liegt in der Herkunft der Zahl."
    Im PDF hat ein Mensch die Fläche eingetragen. Ändert sich eine Wand, bleibt der Stempel stehen, bis jemand ihn korrigiert. Im Modell berechnet die Software die Fläche aus der Raumgeometrie. Ändert sich eine Wand, ändert sich die Fläche in der Raumliste mit.

## 1 Vom Zeichenstift zum Informationsmodell {data-zeit="10" data-art="Inhalt"}

??? punkt "Eine Zeichnung stellt das Bauwerk durch Linien und Beschriftungen dar."
    Bauwerke wurden über Jahrhunderte mit Zeichnungen geplant. Zwei parallele Linien bedeuten eine Wand, weil die Beteiligten diese Lesart gelernt haben. Die Bedeutung einer Linie erkennt nur der Mensch, der den Plan liest.

??? punkt "CAD hat die Zeichnung digitalisiert, ihre Aussage blieb dieselbe."
    CAD (Computer-Aided Design) bezeichnet das rechnergestützte Zeichnen und Konstruieren. Die Software speichert Linien und später auch Körper. Sie erkennt darin keine Wand und keinen Raum.

??? punkt "Im Bauwerksinformationsmodell sind Bauteile und Räume Objekte mit Eigenschaften."
    Ein Objekt trägt Eigenschaften, zum Beispiel Material, Dicke oder Feuerwiderstandsklasse. Aus diesen Eigenschaften leitet die Software Mengen, Listen und Pläne ab. Der Plan ist damit ein Auszug aus dem Modell.

    | | CAD | Bauwerksinformationsmodell |
    | --- | --- | --- |
    | Wand | Linienpaar oder Körper | Objekt mit Eigenschaften |
    | Fläche | von Hand gemessen | aus der Geometrie berechnet |
    | Plan | Original | Auszug aus dem Modell |

??? punkt "Die Arbeitsmittel haben sich über Jahrzehnte überlagert."
    ![Zeitband von 1960 bis heute: Zeichenstift bis etwa 1995, CAD 2D ab 1990, CAD 3D von 1998 bis 2006, BIM als Werkzeug ab 2003, BIM als Methode ab 2007.](abb/01-zeitband.svg){.abb .breit}

    Die Zeiträume beschreiben die Verbreitung in Deutschland näherungsweise. Viele Büros arbeiten heute weiterhin mit CAD 2D. BIM begann als Werkzeug einzelner Büros und wurde erst später zur Methode für das gesamte Projekt.

## 2 Einflussfaktoren für die Entwicklung von BIM {data-zeit="20" data-art="Inhalt"}

??? punkt "Die Produktivität der Bauwirtschaft wächst langsamer als die der Gesamtwirtschaft."
    Die Bauwirtschaft trägt rund 6 % zur weltweiten Wirtschaftsleistung bei. Ihre Arbeitsproduktivität ist über Jahrzehnte deutlich langsamer gestiegen als die der Gesamtwirtschaft. Im Vergleich der Wirtschaftszweige gehört der Bau zu den am wenigsten digitalisierten Branchen.

    <span class="pruefen">Zahlen nach McKinsey Global Institute 2017, zu prüfen</span>

    ![Balkendiagramm: Die Arbeitsproduktivität wächst in der Bauwirtschaft um 1,0 Prozent je Jahr, in der Gesamtwirtschaft um 2,8 Prozent je Jahr.](abb/01-produktivitaet.svg){.abb}

??? punkt "Die Zahl der Fachplanungen je Projekt ist gestiegen."
    Vor allem die technische Gebäudeausrüstung (TGA) nimmt in heutigen Gebäuden mehr Raum ein als früher. Jede zusätzliche Fachplanung erhöht die Zahl der Stellen, an denen Informationen abgestimmt werden.

??? punkt "Planungsfehler sind teurer geworden."
    Baukosten und Zinsen sind gestiegen. Ein Fehler, der erst auf der Baustelle auffällt, verursacht Kosten für Umplanung und Verzug. Je früher ein Fehler erkannt wird, desto geringer ist der Aufwand für seine Behebung.

??? punkt "Öffentliche Auftraggeber und Betreiber fordern strukturierte Daten."
    Der Bund hat 2015 den Stufenplan Digitales Planen und Bauen veröffentlicht. Seite 13 behandelt die aktuellen Masterpläne. Betreiber benötigen die Daten des Bauwerks für die Bewirtschaftung. Seite 03 behandelt diesen Nutzen.

??? punkt "Die Idee ist älter als ihre Verbreitung."
    Das Grundkonzept existiert seit den 1970er-Jahren. Der Begriff Building Information Model erscheint 1992 in einem Aufsatz von van Nederveen und Tolman. 2007 kannten 12 % der deutschen Architekten und Ingenieure BIM. In Finnland waren es zur gleichen Zeit 60 %.

    <span class="pruefen">Zahlen aus Deck 010, Quellen zu prüfen</span>

    ![Balkendiagramm: 2007 kannten 12 Prozent der Architekten und Ingenieure in Deutschland BIM, in Finnland 60 Prozent. 2025 arbeiten rund 20 Prozent der deutschen Betriebe mit BIM, im Handwerk unter 10 Prozent.](abb/01-verbreitung.svg){.abb}

## 3 Was BIM ist {data-zeit="30" data-art="Inhalt"}

??? punkt "BIM steht für Building Information Modeling. Gemeint ist weder die Tätigkeit noch das Modell, sondern eine Methode."
    Die wörtliche Übersetzung führt in die Irre. Die Tabelle zeigt drei Lesarten der Abkürzung. Nur die dritte trifft, was die Normen und Richtlinien unter BIM verstehen.

    | Lesart | Übersetzung | Was damit gemeint wäre | Warum sie nicht genügt |
    | --- | --- | --- | --- |
    | Tätigkeit | Bauwerks-Informations-Modellierung | das Modellieren am Rechner | Modellieren allein ist Arbeit in einer Software. Zusammenarbeit und Nutzung der Daten fehlen. |
    | Gegenstand | Bauwerks-Informations-Modell | die Datei mit dem 3D-Modell | Ein Modell ist ein Ergebnis. Es sagt nicht, wer es wann wofür nutzt. |
    | Methode | Building Information Method | ein Vorgehen für Planung, Bau und Betrieb auf Grundlage eines gemeinsamen Modells | Diese Lesart umfasst Tätigkeit, Modell, Beteiligte und Prozesse. |

    Die Bezeichnung „Building Information Method“ ist keine offizielle Langform. Sie ist eine Merkhilfe aus der Vorlesung und fasst zusammen, was die Definitionen gemeinsam haben. Das deutsche Wort Bauwerk ist genauer als Gebäude, weil BIM auch für Brücken und Straßen angewendet wird.

??? punkt "VDI 2552 Blatt 2 definiert BIM als Methodik."
    > „<mark>Methodik</mark> zur Planung, zur Ausführung und zum Betrieb von Bauwerken mit einem <mark>kollaborativen Ansatz</mark> auf Grundlage eines <mark>digitalen Bauwerks-Informations-Modells</mark> zur <mark>gemeinschaftlichen Nutzung</mark>.“

    <span class="pruefen">Wortlaut nach Deck 010, am Normtext zu prüfen</span>

    Die Definition bestätigt die dritte Lesart. Sie enthält vier Merkmale. BIM ist ein Vorgehen. Die Beteiligten arbeiten zusammen. Grundlage ist ein digitales Modell. Alle Beteiligten nutzen dieses Modell gemeinsam.

??? punkt "BIM ist eine Methode. Software ist ihr Werkzeug."
    Die Richtlinie verwendet das Wort Methodik, gleichbedeutend mit BIM-Methode. Wer BIM einführt, verändert Abläufe und Zuständigkeiten im Projekt. Die Beschaffung einer Software reicht dafür nicht aus.

??? punkt "VDI/BS-MT 2552 Blatt 8.1 beschreibt BIM als System aus fünf BIM-Faktoren."
    Die Richtlinie legt fest, welche Basiskenntnisse eine Person für die Arbeit mit BIM benötigt. Sie bezieht alle Basiskenntnisse auf fünf BIM-Faktoren: Menschen, Prozesse, Daten, Technologie und Rahmenbedingungen. Die Faktoren wirken aufeinander und auf das Umfeld eines Projekts. Ein BIM-Faktor ist damit ein Bereich, den ein Projekt oder ein Unternehmen gestalten muss, damit die Methode funktioniert.

    | BIM-Faktor | Bedeutung | Beispiel aus dem Lehrprojekt Grundschule |
    | --- | --- | --- |
    | Menschen | Kenntnisse, Rollen und Zusammenarbeit der Beteiligten | Die BIM-Gesamtkoordination ist benannt und geschult. |
    | Prozesse | Abläufe, Übergaben und Freigaben | Jedes Fachmodell wird vor dem Teilen geprüft. |
    | Daten | Informationen im Modell und in den Dokumenten | Jeder Raum trägt Raumnummer und Nutzungsart. |
    | Technologie | Software, Hardware und gemeinsame Datenumgebung | Alle Beteiligten tauschen IFC über Dalux aus. |
    | Rahmenbedingungen | Normen, Verträge, Vergütung und Vorgaben des Auftraggebers | Die AIA sind Teil des Planervertrags. |

    Fehlt ein Faktor, wirkt sich das auf die anderen aus. Ein Büro mit guter Software, aber ohne festgelegte Abläufe liefert Modelle, die niemand prüft. Seite 13 verwendet die fünf Faktoren als Gliederung für die Einführung von BIM im Unternehmen.

    In Schulungsunterlagen und Prüfungsvorbereitungen finden Sie abweichende Aufzählungen mit anderen Namen oder sechs Faktoren. Maßgeblich sind die Faktoren nach Blatt 8.1.

## 4 Zusammenarbeit in Bauprojekten {data-zeit="40" data-art="Inhalt"}

??? punkt "Ein Bauprojekt wird von einer Projektorganisation auf Zeit umgesetzt."
    Bauherr, Architektur, Tragwerksplanung, TGA-Planung und ausführende Firmen gehören verschiedenen Unternehmen an. Sie arbeiten nur für die Dauer des Projekts zusammen. Jede Fachplanung baut auf Informationen der anderen auf.

??? punkt "An jeder Übergabe können Informationen verloren gehen oder veralten."
    In vielen Projekten werden Pläne als PDF per E-Mail verschickt und Abstimmungen per Messenger getroffen. Welcher Planstand gilt, steht dann in Postfächern und Chatverläufen. Bei fünf Beteiligten entstehen zehn Verbindungen.

    ![Fünf Projektbeteiligte, jeder ist mit jedem direkt verbunden. Es entstehen zehn Verbindungen.](abb/01-uebergaben.svg){.abb}

??? punkt "Zusammenarbeit lässt sich in vier Stufen beschreiben: Kommunikation, Koordination, Kooperation und Kollaboration."
    ![Pyramide mit vier Stufen. Unten Kommunikation, darüber Koordination, darüber Kooperation, an der Spitze Kollaboration.](abb/01-zusammenarbeit-stufen.svg "Eigene Darstellung nach DB Netz AG, Kollaboratives Arbeiten als Qualitätskriterium von BIM, und Deck 020, Folie 19"){.abb}

    Jede Stufe setzt die darunterliegenden voraus. Die Tabelle erläutert die Stufen am Lüftungsschacht aus dem Beispiel unten.

    | Stufe | Was die Beteiligten tun | Beispiel Lüftungsschacht |
    | --- | --- | --- |
    | Kommunikation | Sie tauschen Informationen aus. Jede Fachplanung arbeitet für sich. | Die TGA-Planung verschickt den geänderten Plan als PDF per E-Mail. |
    | Koordination | Sie stimmen ihre Teilergebnisse zu festen Zeitpunkten ab. | Die BIM-Koordination prüft die Fachmodelle wöchentlich auf Kollisionen. |
    | Kooperation | Sie verfolgen ein gemeinsames Ziel und teilen die Aufgaben auf. Jede Partei verantwortet ihren Teil. | TGA-Planung und Tragwerksplanung legen fest, wer Durchbrüche plant und wer sie freigibt. |
    | Kollaboration | Sie entwickeln Lösungen von Anfang an gemeinsam und digital gestützt. | Beide Fachplanungen legen die Schachtlage gemeinsam am Koordinationsmodell fest, bevor sie modellieren. |

    Die Deutsche Bahn beschreibt Kollaboration im BIM-Kontext als „synchronisierte, digital gestützte und koordinierte Zusammenarbeit, bei der die Beteiligten von Anfang an versuchen, gemeinsam Lösungen und Ziele zu entwickeln“. <span class="pruefen">Wortlaut nach Deck 020, Folie 7; Quelle online zu prüfen</span> Für Kollaboration sind Regeln zur Modellierung und zum Datenaustausch nötig. Diese Regeln stehen in Modellierungsrichtlinie, AIA und BAP.

??? punkt "BIM setzt eine gemeinsame, abgestimmte Datengrundlage voraus."
    Alle Beteiligten liefern ihre Informationen an eine gemeinsame Stelle und rufen sie dort ab. Die Regeln dafür legen Auftraggeber und Auftragnehmer fest. Die Seiten 06 bis 08 behandeln diese Regeln.

    ![Fünf Projektbeteiligte sind über eine gemeinsame Datengrundlage in der Mitte verbunden. Es entstehen fünf Verbindungen.](abb/01-datengrundlage.svg){.abb}

## Beispiel aus der Baupraxis: Der Lüftungsschacht {data-zeit="50" data-art="Beispiel"}

??? punkt "Die TGA-Planung verschiebt in Leistungsphase 5 einen Lüftungsschacht um 60 cm."
    Der Schacht mit 80 cm auf 60 cm rückt näher an einen Unterzug. Die neue Lage schneidet den Unterzug auf 25 cm Tiefe. Die TGA-Planung bemerkt das nicht, weil der Unterzug in ihrem Plan nicht dargestellt ist.

    ![Deckenaufsicht mit Unterzug. Der Schacht liegt zunächst frei neben dem Unterzug und wird um 60 cm in Richtung des Unterzugs verschoben.](abb/01-schacht.svg){.abb}

??? punkt praxis "Praxisproblem: Die Tragwerksplanung erfährt erst mit dem nächsten Planversand von der Änderung."
    **Befund.** Die Deckenaussparung im Schalplan liegt an der alten Stelle. Fällt der Widerspruch erst auf der Baustelle auf, ist die Decke bereits betoniert.

    **Ursache.** Im PDF-Prozess gibt es keinen gemeinsamen Stand. Jede Fachplanung arbeitet mit dem Plan, den sie zuletzt erhalten hat.

    **Abhilfe.** Die Fachplanungen stimmen ihre Stände in festen Abständen an einer gemeinsamen Stelle ab.

??? punkt "Im modellbasierten Prozess zeigt die nächste Prüfung die Kollision."
    Jede Fachplanung erstellt ein eigenes Fachmodell. Die BIM-Koordination ist die Rolle, die diese Fachmodelle regelmäßig in einem Koordinationsmodell zusammenführt und prüft. Die Kollision zwischen Schacht und Unterzug wird als Meldung an TGA-Planung und Tragwerksplanung adressiert.

    Auch in der 2D-Planung kann die Kollision auffallen, etwa wenn die Tragwerksplanung den TGA-Plan mit ihrem Schalplan überlagert. Das hängt aber davon ab, dass jemand zum richtigen Zeitpunkt den richtigen Plan prüft. Eine Eigenprüfung der Fachplanung am eigenen Modell und eine automatische Kollisionsprüfung zwischen den Fachmodellen gibt es im 2D-Prozess nicht.

    ![Deckenaufsicht mit Unterzug. Der neue Schacht überschneidet den Unterzug, die Überschneidung ist als Kollision markiert.](abb/01-kollision.svg){.abb}

## Übung 01: Definitionen von BIM vergleichen {.uebung data-zeit="60" data-art="Übung" data-dauer="ca. 15 min, Einzelarbeit"}

Die Übung prüft Lernziel 1.2. Als Hilfsmittel ist nur das Material zugelassen.

??? punkt "Material: zwei Definitionen von BIM"
    Definition A, VDI 2552 Blatt 2:

    > „Methodik zur Planung, zur Ausführung und zum Betrieb von Bauwerken mit einem kollaborativen Ansatz auf Grundlage eines digitalen Bauwerks-Informations-Modells zur gemeinschaftlichen Nutzung.“

    Definition B, DIN SPEC 91400:

    > „Bauwerksinformationsmodellierung ist eine Arbeitsweise, bei der das räumliche Bauteilgefüge in einem digitalen Bauwerksinformationsmodell erfasst wird, wobei die Räume und Bauteile der baulichen und technischen Anlagen durch ihre charakteristischen Eigenschaften und durch ihre Beziehungen untereinander beschrieben werden.“ Anmerkung: „BIM dient der Strukturierung, der Visualisierung, der Ableitung sowie dem Austausch von Gebäude-, Bauteil- und Anlageninformationen.“

    <span class="pruefen">Wortlaut beider Definitionen nach Deck 010, am Normtext zu prüfen</span>

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Nennen Sie für jede Definition den Oberbegriff, mit dem sie BIM einordnet. | Je ein Wort aus A und B |
| b | Nennen Sie drei Merkmale, die beide Definitionen enthalten. Belegen Sie jedes Merkmal mit einer Textstelle aus A und aus B. | Drei Merkmale mit je zwei Textstellen |
| c | Nennen Sie ein Merkmal, das nur Definition A enthält, und ein Merkmal, das nur Definition B enthält. | Zwei Merkmale mit Textstelle |

??? punkt loesung "Musterlösung"
    **Teil a.** Definition A ordnet BIM als „Methodik“ ein. Definition B ordnet BIM als „Arbeitsweise“ ein.

    **Teil b.** Gleichwertige Formulierungen sind zulässig, wenn die Textstelle stimmt.

    | Merkmal | Textstelle A | Textstelle B |
    | --- | --- | --- |
    | BIM ist ein Vorgehen, keine Software. | „Methodik“ | „Arbeitsweise“ |
    | Grundlage ist ein digitales Bauwerksinformationsmodell. | „auf Grundlage eines digitalen Bauwerks-Informations-Modells“ | „in einem digitalen Bauwerksinformationsmodell erfasst“ |
    | Mehrere Beteiligte nutzen die Informationen. | „zur gemeinschaftlichen Nutzung“ | „dem Austausch von Gebäude-, Bauteil- und Anlageninformationen“ |

    **Teil c.** Nur Definition A nennt den Lebenszyklus mit Planung, Ausführung und Betrieb. Ebenfalls richtig ist der „kollaborative Ansatz“. Nur Definition B beschreibt den Inhalt des Modells: Räume und Bauteile mit ihren Eigenschaften und Beziehungen. Ebenfalls richtig ist die Visualisierung als Zweck.

    **Bewertung.** Teil a ergibt 2 Punkte, je 1 Punkt für jeden Oberbegriff. Teil b ergibt 6 Punkte, je Merkmal 1 Punkt für das Merkmal und 1 Punkt für beide Textstellen. Teil c ergibt 2 Punkte. Die Übung ist ab 6 von 10 Punkten bestanden.

    **Häufiger Fehler in Teil b.** Studierende nennen „3D-Modell“ als gemeinsames Merkmal. Keine der beiden Definitionen fordert ausdrücklich eine dreidimensionale Geometrie. Definition B spricht vom „räumlichen Bauteilgefüge“, Definition A nur vom digitalen Modell.
