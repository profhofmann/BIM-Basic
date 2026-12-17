---
title: Vom Plan zum Informationsmodell
teil: A
teil_titel: Grundlagen
seite: 1
ue: 2
foundation: {termin: 1, praesenz: 25, selbststudium: 40, hinweis: "Einstieg, vier Bausteine, fünf BIM-Faktoren und Übung 01 in Präsenz, Quiz im Selbststudium"}
einleitung: >-
  Eine CAD-Linie zeigt eine Wand. Ein Objekt im Bauwerksinformationsmodell ist eine Wand
  und kennt ihr Material, ihre Dicke und ihre Feuerwiderstandsklasse. Diese Einheit zeigt,
  wie es zu diesem Wechsel kam. Sie erfahren außerdem, welche vier Bausteine alle Definitionen
  von BIM gemeinsam haben: ein 3D-Bauwerksinformationsmodell, die Methode, die Kollaboration
  und den gesamten Lebenszyklus.
zeichnung: abb/01-linie-koerper-objekt.svg
lernziele:
  - {lo: "1.1", text: "Einflussfaktoren benennen, die zur Entwicklung von BIM geführt haben."}
  - {lo: "1.2", text: "BIM definieren und die vier Bausteine der Definition benennen."}
  - {lo: "2.1", text: "begründen, warum die Bauwirtschaft kollaborative Arbeitsweisen benötigt."}
ablauf:
  - {start: 0, dauer: 5, titel: Einstieg}
  - {start: 5, dauer: 50, titel: Inhalt}
  - {start: 55, dauer: 5, titel: Beispiel}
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
    frage: Welche vier Bausteine haben alle Definitionen von BIM gemeinsam?
    antworten:
      - {text: "3D-Bauwerksinformationsmodell, Methode, Kollaboration und gesamter Lebenszyklus", richtig: true, rueck: "Diese vier Bausteine fassen die Definitionen zusammen."}
      - {text: "3D-Modell, Software, Dateiformat IFC und Kollisionsprüfung", rueck: "Software, Dateiformat und Prüfung sind Werkzeuge und Anwendungen, keine Bausteine der Definition."}
      - {text: "Planung, Ausführung, Betrieb und Rückbau", rueck: "Das sind die Phasen des Lebenszyklus. Sie bilden zusammen einen Baustein."}
      - {text: "Menschen, Prozesse, Daten und Technologie", rueck: "Das sind vier der fünf BIM-Faktoren nach VDI/BS-MT 2552 Blatt 8.1."}
  - lo: "1.2"
    frage: Ein Planungsbüro modelliert ein Gebäude vollständig in 3D. Die Fachplaner erhalten weiterhin nur PDF-Pläne per E-Mail. Welche Aussage trifft zu?
    antworten:
      - {text: "Das Büro wendet BIM an, weil ein Bauwerksinformationsmodell vorliegt.", rueck: "Das Modell ist nur einer von vier Bausteinen."}
      - {text: "Das Büro wendet BIM nicht vollständig an, weil der Baustein Kollaboration fehlt.", richtig: true, rueck: "Die Beteiligten nutzen das Modell nicht gemeinsam."}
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
  - {begriff: "Bausteine von BIM", text: "Vier Gemeinsamkeiten aller Definitionen: 3D-Bauwerksinformationsmodell, Methode, Kollaboration und gesamter Lebenszyklus."}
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
  - {text: "Deck 010 Einführungsvorlesung, Version 02.3 (Folie 18 Lernziele mit den fünf BIM-Faktoren in abweichender Benennung; Folien 19 und 20 Historie; Folie 44 Bekanntheitsgrad; Folien 45 bis 48 Definitionen; Folie 49 Gemeinsamkeiten aller Definitionen; Folien 50 und 51 sechs Thesen)"}
  - {text: "Albrecht, M. (2015): Building Information Modeling (BIM) in der Planung von Bauleistungen. Hamburg: disserta Verlag"}
  - {text: "Wikipedia: Building Information Modeling", url: "https://de.wikipedia.org/wiki/Building_Information_Modeling", pruefen: "Wortlaut nach Deck 010, Folie 45; aktuelle Fassung kann abweichen"}
  - {text: "Hofstadler, C. (2025) und Verlag Dashöfer (2025): Umfragen zur BIM-Anwendung in Architekturbüros", pruefen: "bibliografische Angaben zu ergänzen"}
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

??? punkt "Im PDF wird jeder Flächenstempel einzeln abgelesen und von Hand addiert."
    Sie suchen im Plan die Räume mit der Bezeichnung Besprechung. Sie lesen zwei Flächenstempel ab und addieren die Werte. Ob die Stempel zum aktuellen Planstand passen, erkennen Sie am PDF nicht.

    ![Grundriss des 2. Obergeschosses mit neun Räumen und Flächenstempeln. Die zwei Besprechungsräume sind hervorgehoben.](abb/01-grundriss.svg){.abb}

??? punkt "Im Modell werden die Räume nach ihrer Nutzung gefiltert und die Summe abgelesen."
    Jeder Raum ist im Modell ein Objekt mit den Eigenschaften Nummer, Nutzung und Fläche. Die Software filtert die Raumliste nach der Nutzung Besprechung und bildet die Summe.

    | Nummer | Nutzung | Fläche |
    | --- | --- | --- |
    | 2.04 | Besprechung | 35,00 m² |
    | 2.07 | Besprechung | 22,50 m² |
    | Summe | 2 Räume | **57,50 m²** |

??? punkt "Der Unterschied liegt in der Herkunft der Zahl."
    Im PDF hat ein Mensch die Fläche eingetragen. Ändert sich eine Wand, bleibt der Stempel stehen, bis jemand ihn korrigiert. Im Modell berechnet die Software die Fläche aus der Raumgeometrie. Ändert sich eine Wand, ändert sich die Fläche in der Raumliste mit.

## 1 Vom Zeichenstift zum Informationsmodell {data-zeit="5" data-art="Inhalt"}

??? punkt "Eine Zeichnung stellt das Bauwerk durch Linien und Beschriftungen dar."
    Bauwerke wurden über Jahrhunderte mit Zeichnungen geplant. Zwei parallele Linien bedeuten eine Wand, weil die Beteiligten diese Lesart gelernt haben. Die Bedeutung einer Linie erkennt nur der Mensch, der den Plan liest.

??? punkt "CAD hat die Zeichnung digitalisiert, ihre Aussage blieb dieselbe."
    CAD (Computer-Aided Design) bezeichnet das rechnergestützte Zeichnen und Konstruieren. Die Software speichert Linien und später auch Körper. Sie erkennt darin keine Wand und keinen Raum.

??? punkt "Im Bauwerksinformationsmodell sind Bauteile und Räume Objekte mit Eigenschaften."
    Ein Objekt trägt Eigenschaften, zum Beispiel Material, Dicke oder Feuerwiderstandsklasse. Aus diesen Eigenschaften leitet die Software Mengen, Listen und Pläne ab. Der Plan ist damit ein Auszug aus dem Modell.

    Deck 010, Folie 53, nennt das „I“ in BIM: Aus dem digitalen Gebäude sollen Mengen, Massen und Parameter ausgewertet werden. Die Folie zeigt dazu ein Gebäudemodell, aus dem eine Bauteilliste entsteht.

    | | CAD | Bauwerksinformationsmodell |
    | --- | --- | --- |
    | Wand | Linienpaar oder Körper | Objekt mit Eigenschaften |
    | Fläche | von Hand gemessen | aus der Geometrie berechnet |
    | Plan | Original | Auszug aus dem Modell |

??? punkt "Die Arbeitsmittel haben sich über Jahrzehnte überlagert."
    ![Zeitband von 1960 bis heute: Zeichenstift bis etwa 1995, CAD 2D ab 1990, CAD 3D von 1998 bis 2006, BIM als 3D-Modell mit Datenbank ab 2003, BIM als durchgängiger Prozess ab 2007.](abb/01-zeitband.svg){.abb .breit}

    Die Zeiträume beschreiben die Verbreitung in Deutschland näherungsweise. Viele Büros arbeiten heute weiterhin mit CAD 2D. Ab etwa 2003 bedeutete BIM vor allem, in 3D zu modellieren, mit einer Datenbank im Hintergrund. Ab etwa 2007 verbreitete sich BIM als durchgängiger Prozess in allen Fachdisziplinen und über den gesamten Lebenszyklus des Bauwerks.

??? punkt "Bilder historischer Arbeitsplätze zeigen den Weg vom Zeichentisch zum CAD-Arbeitsplatz."
    Vor der Einführung von CAD entstanden Pläne in Zeichensälen an Zeichentischen. Jede Änderung bedeutete Radieren oder Neuzeichnen. 1963 stellte Ivan Sutherland am Massachusetts Institute of Technology das Programm Sketchpad vor. Mit einem Lichtgriffel zeichnete er direkt auf dem Bildschirm. Sketchpad gilt als Ursprung der grafischen Datenverarbeitung und damit des CAD. Ende der 1960er-Jahre arbeiteten Forschungseinrichtungen an grafischen Bildschirmkonsolen wie dem IBM 2250 mit Lichtgriffel und Funktionstasten. In den 1980er-Jahren brachte der Personal Computer CAD in die Planungsbüros. Bestandspläne wurden mit einem Digitalisiertablett in den Rechner übertragen.

    ![Architekten arbeiten in einem großen Zeichensaal an Zeichentischen.](https://upload.wikimedia.org/wikipedia/commons/thumb/c/cd/Architects_at_their_drafting_tables_at_the_Treasury_Department_Building_-_NARA_-_532294.jpg/960px-Architects_at_their_drafting_tables_at_the_Treasury_Department_Building_-_NARA_-_532294.jpg "Zeichensaal"){.zeitbild} ![Ivan Sutherland sitzt vor dem Bildschirm des Rechners TX-2 und zeichnet mit einem Lichtgriffel.](https://upload.wikimedia.org/wikipedia/commons/thumb/e/e1/SketchpadDissertation-Fig1-2.tif/lossy-page1-960px-SketchpadDissertation-Fig1-2.tif.jpg "1963"){.zeitbild} ![Eine Person arbeitet an einer Bildschirmkonsole IBM 2250 mit Lichtgriffel.](https://upload.wikimedia.org/wikipedia/commons/thumb/c/cd/HypertextEditingSystemConsoleBrownUniv1969.jpg/960px-HypertextEditingSystemConsoleBrownUniv1969.jpg "1969"){.zeitbild} ![Ein Mann digitalisiert an einem PC mit AutoCAD die Zeichnung eines Schulgebäudes.](https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Man_using_AutoCAD_%281987%29.jpg/960px-Man_using_AutoCAD_%281987%29.jpg "1987"){.zeitbild}
    {: .bildreihe }

    Bildquellen, alle über Wikimedia Commons: Zeichensaal im Gebäude des US-Finanzministeriums, undatiert, U.S. National Archives and Records Administration (NARA 532294), gemeinfrei. Ivan Sutherland am Sketchpad-System, 1963, Foto Ivan Sutherland, Scan Kerry Rodden, Lizenz CC BY-SA 3.0. Konsole IBM 2250 an der Brown University, 1969, Foto Gregory Lloyd, Lizenz CC BY 2.0. Digitalisierung einer Zeichnung mit AutoCAD auf einem PC, 1987, Anzeige von Evergreen Systems, gemeinfrei.

    Ergänzung: Die Bilder stammen nicht aus den Folien. Deck 010 zeigt eigene Bilder zu diesen Stationen, deren Nutzungsrechte für eine öffentliche Website nicht geklärt sind.

??? punkt "Die Stationen der Rechnerentwicklung zeigen, wie sich der Arbeitsplatz der Planung verändert hat."
    Deck 010, Folien 21 bis 29, zeigt die Entwicklung in Bildern. 1961 arbeiten Ingenieure an Großrechnern mit einem ersten Bildschirm. 1967 zeichnen sie mit einem Lichtgriffel direkt auf dem Bildschirm. 1976 kommen Digitizer und Stylus hinzu, mit denen sich Zeichnungen in den Rechner übertragen lassen. 1985 stehen Personal Computer in Schulungsräumen. 1990 und 1994 setzt sich der PC am Arbeitsplatz durch. 1999 arbeiten Planerinnen und Planer an mehreren Bildschirmen mit farbigen 3D-Modellen. 2005 sind leistungsfähige Workstations mit 3D-Modellen Standard im Büro. Etwa seit 2013 sind Pläne und Modelle auch mobil auf dem Tablet verfügbar.

??? punkt "Die Zukunft des Arbeitsplatzes zeichnet sich in Virtual Reality und Augmented Reality ab."
    Deck 010, Folien 30 bis 34, fragt: „Wie sieht die Zukunft aus?“ Die Folien zeigen Arbeitsplätze mit mehreren Bildschirmen, VR-Brillen mit Controllern, Begehungen eines Modells in einem Projektionsraum und Stadtmodelle in Augmented Reality. Folie 34 zeigt eine Vision aus dem Jahr 2009. Viele dieser Bilder sind heute in Projekten bereits umgesetzt, etwa die Begehung eines Modells mit einer VR-Brille. Seite 15 behandelt Visualisierung und VR ausführlich.

    Der Begriff Industrie 4.0 bündelt Schlagworte wie intelligente Systeme, Echtzeitdaten, cyber-physische Systeme, Internet der Dinge, Big Data, Smart Factory und Machine Learning (Deck 010, Folie 15). Am Bau sind diese Entwicklungen nur teilweise angekommen (Deck 010, Folie 20).

## 2 Digitalisierung der Baubranche {data-zeit="15" data-art="Inhalt"}

??? punkt "Digitalisierung bedeutet mehr als die Umwandlung analoger Informationen in digitale Formate."
    Deck 010, Folie 35, nennt drei Bedeutungen. Digitalisierung bedeutet die Umwandlung analoger Informationen in digitale Formate. Digitalisierung ist die automatische, maschinenlesbare Erfassung, Verarbeitung und Verbindung von Informationen. Digitalisierung beschreibt außerdem die Veränderungsprozesse der Gesellschaft auf der Basis digitaler Prozesse.

    Die Bauwirtschaft hat einen Anteil von 6 % am weltweiten Bruttoinlandsprodukt (BIP). Zur Digitalisierung gibt es nach Deck 010, Folie 35, keine Alternative, auch nicht für den Bau.

??? punkt "Die Digitalisierung hat ganze Branchen umgebaut. Für die Bauwirtschaft ist offen, wie ihre Unternehmenslandschaft künftig aussieht."
    Deck 010, Folie 36, stellt Unternehmen vor und nach der digitalen Revolution gegenüber. In der Musik standen früher Sony, Universal und EMI, heute stehen Spotify, Apple Music und Soundcloud. In den Medien folgten auf Zeitungen wie Bild, Frankfurter Allgemeine und Financial Times die Plattformen Twitter, Facebook, LinkedIn, Xing und Instagram. Im Reisen folgten auf TUI, Hilton und Thomas Cook die Plattformen Airbnb, Expedia und Kayak. In der Mobilität folgten auf Taxi und Sixt die Dienste Uber, car2go und DriveNow.

    Für die Bauwirtschaft nennt die Folie Vinci, Hilti, Würth, Knauf, Saint-Gobain, Cemex, Hochtief und Strabag. Die Frage der Folie lautet: „Wie wird die Unternehmenslandschaft künftig aussehen?“

??? punkt "Im Vergleich der Wirtschaftszweige gehört der Bau zu den am wenigsten digitalisierten Branchen."
    Deck 010, Folie 37, bewertet die Durchdringung der Digitalisierung auf einer Skala von 1 (größtenteils digitalisiert) bis 4 (ansatzweise digitalisiert). Der Mittelwert aller Branchen liegt bei 2,8.

    | Wirtschaftszweig | Bewertung |
    | --- | --- |
    | Telekommunikation | 1,82 |
    | Medien und Unterhaltung | 1,97 |
    | Informationstechnologie | 1,97 |
    | Automobilhersteller | 2,05 |
    | Elektronik und High Tech | 2,35 |
    | Dienstleister | 2,47 |
    | Logistik und Transport | 2,51 |
    | Maschinen- und Anlagenbau | 2,70 |
    | Handel | 2,90 |
    | Pharma und Medizingeräte | 3,01 |
    | Konsumgüter | 3,03 |
    | Versorger | 3,10 |
    | Automobilzulieferer | 3,12 |
    | Chemische Industrie | 3,21 |
    | Metall | 3,30 |
    | Bau | 3,33 |
    | Öl und Gas | 3,82 |

    Der Bau liegt auf dem vorletzten Platz. Die Folie hebt die Automobilhersteller als Vergleich hervor. Beide Branchen stellen Einzelstücke oder Serien aus vielen zugelieferten Teilen her, sind aber sehr unterschiedlich digitalisiert.

    <span class="pruefen">Quelle der Bewertung auf der Folie nicht angegeben, zu ergänzen</span>


??? punkt "Die Baubranche hat ein Produktivitätsproblem."
    Deck 010, Folie 38, zeigt die Entwicklung der Arbeitsproduktivität in Deutschland seit 1991. Gemessen wird die reale Bruttowertschöpfung je Erwerbstätigenstunde, das Jahr 1991 ist gleich 100 gesetzt. Das verarbeitende Gewerbe steigert seine Produktivität bis 2023 auf etwa das Doppelte. Die Gesamtwirtschaft erreicht etwa 145. Das Baugewerbe liegt seit Mitte der 1990er-Jahre unter dem Wert von 1991 und fällt zuletzt auf unter 80.

    Der rechte Teil der Folie zerlegt die Entwicklung im Baugewerbe in Phasen: Bauaufschwung, Baurezession, Bauaufschwung und Bauabschwung. Die Arbeitsproduktivität bleibt in allen Phasen nahezu unverändert. Sie steigt auch im Aufschwung nicht, weil reale Bruttowertschöpfung und Arbeitsstunden gemeinsam wachsen.

    Quelle der Folie: Hauptverband der Deutschen Bauindustrie, 21.11.2024, nach Daten des Statistischen Bundesamts.

    Ergänzung: Die Studie „Reinventing Construction“ des McKinsey Global Institute (2017) kommt weltweit zu einem ähnlichen Ergebnis. Die Arbeitsproduktivität wächst danach in der Bauwirtschaft um 1,0 % je Jahr, in der Gesamtwirtschaft um 2,8 % je Jahr.

    <span class="pruefen">Zahlen nach McKinsey Global Institute 2017, zu prüfen</span>

    ![Balkendiagramm: Die Arbeitsproduktivität wächst in der Bauwirtschaft um 1,0 Prozent je Jahr, in der Gesamtwirtschaft um 2,8 Prozent je Jahr.](abb/01-produktivitaet.svg){.abb}

## 3 Einflussfaktoren für die Entwicklung von BIM {data-zeit="20" data-art="Inhalt"}

??? punkt "Die Zahl der Fachplanungen je Projekt ist gestiegen."
    Vor allem die technische Gebäudeausrüstung (TGA) nimmt in heutigen Gebäuden mehr Raum ein als früher. Jede zusätzliche Fachplanung erhöht die Zahl der Stellen, an denen Informationen abgestimmt werden.

??? punkt "Planungsfehler sind teurer geworden."
    Deck 010, Folie 39, nennt Zinsen und Baukosten als Herausforderung. Die Bauzinsen sind 2022 innerhalb weniger Monate stark gestiegen. Der Baupreisindex für Wohngebäude steigt seit 2021 deutlich schneller als in den Jahren davor. Quelle der Folie: immobilienfinanzierung.de, Abruf 17.12.2025.

    Baukosten und Zinsen sind gestiegen. Ein Fehler, der erst auf der Baustelle auffällt, verursacht Kosten für Umplanung und Verzug. Je früher ein Fehler erkannt wird, desto geringer ist der Aufwand für seine Behebung.

??? punkt "Öffentliche Auftraggeber und Betreiber fordern strukturierte Daten."
    Der Bund hat 2015 den Stufenplan Digitales Planen und Bauen veröffentlicht. Seite 13 behandelt die aktuellen Masterpläne. Betreiber benötigen die Daten des Bauwerks für die Bewirtschaftung. Seite 03 behandelt diesen Nutzen.

??? punkt "Technische Systeme in Städten verändern sich unterschiedlich schnell. Gebäude gehören zu den langsamen Systemen."
    Deck 010, Folie 40, vergleicht die Veränderungsgeschwindigkeit technischer Systeme in Städten in Jahren. Informations- und Kommunikationstechnologien erneuern sich am schnellsten, danach folgen Automobil, Gebäudetechnik und Fassaden. Die Konstruktion von Gebäuden, Verkehrsstraßen und Abwasserinfrastruktur verändern sich in Zeiträumen von 50 bis 100 Jahren. Die Stadtstruktur verändert sich in mehr als 100 Jahren.

    Die Folie nennt dazu jährliche Erneuerungsraten: Kommunikation mit Wachstum von etwa 39 %, Automobil mit Neuzulassungen von etwa 6 %, Gebäude mit einer Sanierungsrate von etwa 2,4 %, Verkehrsstraßen mit Aus- und Neubau von etwa 1 % und Stadtstruktur mit Umbau von etwa 0,5 %. Ein Gebäude, das heute geplant wird, ist damit über Jahrzehnte in Betrieb. Die Informationen über dieses Gebäude müssen deshalb über einen langen Zeitraum nutzbar bleiben.

    <span class="pruefen">Prozentwerte nach Deck 010, Folie 40; Quelle auf der Folie nicht angegeben</span>

??? punkt "Die Idee ist älter als ihre Verbreitung."
    Das Grundkonzept existiert seit den 1970er-Jahren. Der Begriff Building Information Model erscheint 1992 in einem Aufsatz von van Nederveen und Tolman. 2007 kannten nur 12 % der deutschen Architekten und Ingenieure BIM (Fink 2008). In einer zeitgleichen Studie in Finnland waren es 60 % (VTT 2007). Damals herrschte große Skepsis, ob sich BIM durchsetzen würde.

    2018 hatten etwa 90 % schon einmal von BIM gehört. Etwa 60 % kannten BIM, und etwa 20 % setzten BIM in irgendeiner Form im Büro ein. Nach dem BIM-Monitor von BauInfoConsult (Mai 2025) arbeiten ca. 20 % der Betriebe mit BIM. 41,5 % haben bereits ein 3D-Gebäudemodell erstellt, die Qualität dieser Modelle ist unklar. In einer Umfrage aus dem Jahr 2025 gaben etwa 40 % der Architekturbüros an, BIM regelmäßig in Projekten anzuwenden (Hofstadler 2025; Dashöfer 2025). Die Nutzung stagniert seit zwei Jahren. Weniger als 10 % der ausführenden Handwerksbetriebe arbeiten mit BIM.

    <span class="pruefen">Zahlen aus Deck 010, Folie 44, Quellen zu prüfen</span>

    ![Balkendiagramm: 2007 kannten 12 Prozent der Architekten und Ingenieure in Deutschland BIM, in Finnland 60 Prozent. 2025 arbeiten rund 20 Prozent der deutschen Betriebe mit BIM, im Handwerk unter 10 Prozent.](abb/01-verbreitung.svg){.abb}

## 4 Was BIM ist {data-zeit="25" data-art="Inhalt"}

??? punkt "BIM steht für Building Information Modeling. Die wörtliche Übersetzung beschreibt eine Tätigkeit."
    Je nach Quelle unterscheiden sich die Definitionen von BIM. Die reine Übersetzung spricht von einer Tätigkeit. Auch die englischsprachigen Definitionen meinen aber keine Tätigkeit.

    | Übersetzung | Gemeint ist |
    | --- | --- |
    | Bauwerks-Informations-Modellierung | eine Tätigkeit |
    | Bauwerks-Informations-Modell | ein Objekt oder Gegenstand |

    Oft ist auch von einem Gebäude-Informations-Modell die Rede. Das ist nur richtig, wenn es sich um ein Gebäude handelt und nicht um eine Brücke oder ein anderes Bauwerk. Fachlich richtig ist daher der Begriff Bauwerk.

    BIM steht für die intelligente Nutzung von Informationen (Daten), um bessere und umweltfreundlichere Gebäude besser koordiniert und schneller zu errichten.

??? punkt "Die DIN SPEC 91400 definiert BIM prozessorientiert als Arbeitsweise."
    > „Bauwerksinformationsmodellierung ist eine Arbeitsweise, bei der das räumliche Bauteilgefüge in einem digitalen Bauwerksinformationsmodell erfasst wird, wobei die Räume und Bauteile der baulichen und technischen Anlagen durch ihre charakteristischen Eigenschaften und durch ihre Beziehungen untereinander beschrieben werden.“ Anmerkung 1 zum Begriff: „BIM dient der Strukturierung, der Visualisierung, der Ableitung sowie dem Austausch von Gebäude-, Bauteil- und Anlageninformationen.“

    Wikipedia beschreibt BIM ähnlich:

    > „Der Begriff Building Information Modeling (kurz: BIM; deutsch: Bauwerksdatenmodellierung) beschreibt eine Arbeitsmethode für die vernetzte Planung, den Bau und die Bewirtschaftung von Gebäuden und anderen Bauwerken mithilfe von Software. Dabei werden alle relevanten Bauwerksdaten digital modelliert, kombiniert und erfasst. Das Bauwerk ist als virtuelles Modell auch geometrisch visualisiert (Computermodell).“

    <span class="pruefen">Wortlaut nach Deck 010, Folie 45, am Normtext zu prüfen</span>

??? punkt "Albrecht definiert BIM modellorientiert als digitale Abbildung des Bauwerks."
    > „BIM ist die digitale Abbildung der physikalischen und funktionalen Eigenschaften eines Bauwerks von der Grundlagenermittlung bis zum Rückbau/Abriss. Als solches dient es als Informationsquelle und Datendrehscheibe für die Zusammenarbeit über den gesamten Lebenszyklus des Bauwerks.“ (Albrecht 2015)

    Auch ein KI-Sprachmodell liefert auf Anfrage eine Definition. ChatGPT beschreibt BIM als „computergestützten Prozess“, der Informationen über ein Gebäude oder eine Infrastruktur in einem digitalen Modell speichert und verarbeitet. Das Modell enthält danach geometrische Daten und technische Informationen. BIM wird in Planung, Bau und Betrieb eingesetzt.

??? punkt "VDI 2552 Blatt 2 definiert BIM als Methodik. Besser wäre daher: Building Information Method."
    > „<mark>Methodik</mark> zur Planung, zur Ausführung und zum Betrieb von Bauwerken mit einem <mark>kollaborativen Ansatz</mark> auf Grundlage eines <mark>digitalen Bauwerks-Informations-Modells</mark> zur <mark>gemeinschaftlichen Nutzung</mark>.“

    <span class="pruefen">Wortlaut nach Deck 010, Folie 48, am Normtext zu prüfen</span>

    Die Richtlinie spricht weder von einer Tätigkeit noch von einem Gegenstand. Sie spricht von einer Methodik. Treffender wäre daher die Langform Building Information Method. Diese Langform ist keine offizielle Bezeichnung, sie verdeutlicht aber, was BIM ist.

??? punkt "Alle Definitionen haben vier Bausteine gemeinsam: Modell, Methode, Kollaboration und Lebenszyklus."
    ![Der Begriff BIM mit vier Bausteinen darunter: 3D-Bauwerksinformationsmodell, Methode oder Arbeitsweise, Kollaboration oder Zusammenarbeit, Lebenszyklus von der Planung bis zum Rückbau.](abb/01-bausteine.svg "Eigene Darstellung nach Deck 010, Folie 49"){.abb}

    | Baustein | Bedeutung |
    | --- | --- |
    | 3D-Bauwerksinformationsmodell | Grundlage ist ein digitales Modell des Bauwerks aus Objekten mit Eigenschaften. |
    | Methode | BIM ist eine Methode oder Arbeitsweise, keine Software. |
    | Kollaboration | Die Beteiligten arbeiten nach einem kooperativen Ansatz zusammen und nutzen das Modell gemeinsam. |
    | Gesamter Lebenszyklus | BIM betrachtet das Bauwerk von der Planung über Bau und Betrieb bis zum Rückbau. |

    Erst alle vier Bausteine zusammen ergeben BIM. Ein Büro, das ein Gebäude in 3D modelliert und Pläne als PDF verschickt, erfüllt nur den ersten Baustein.

??? punkt "Drei Säulen tragen BIM: Methodik statt Software, Informationsaustausch und Lebenszyklus."
    BIM 1, Vorlesung 01, Folie 5, stellt die Bausteine als drei Säulen dar.

    | Säule | Aussage der Folie |
    | --- | --- |
    | Methodik, nicht Software | BIM ist eine kollaborative Arbeitsmethodik. Software ist nur das ausführende Werkzeug. |
    | Informationsaustausch | Der Wert von BIM entsteht durch definierte und standardisierte Informations-Austauschanforderungen (AIA). |
    | Lebenszyklus | Der Blickwinkel weitet sich von der reinen Planung hin zur Nutzung und Bewirtschaftung des Bauwerks. |

    Die Säulen fassen die vier Bausteine aus Deck 010, Folie 49, zusammen. Die Kollaboration steckt in der Säule Methodik, das Bauwerksinformationsmodell ist Gegenstand des Informationsaustauschs.

??? punkt "Sechs Thesen zur BIM-Methode im Planungsbüro"
    <ol class="thesen">
    <li><strong>Methode, keine Software</strong><span>Building Information Modeling ist eine Methode und keine Software. Die Einführung, Umsetzung und Förderung von BIM ist daher keine IT-Aufgabe, sondern eine Managementaufgabe.</span></li>
    <li><strong>Unabhängig vom Projektvolumen</strong><span>Die BIM-Methode lässt sich unabhängig vom Projektvolumen anwenden. Sie ist daher in absehbarer Zeit für die meisten Architekten und Ingenieure relevant, die an der Planung beteiligt sind.</span></li>
    <li><strong>Keine Zusatzleistung</strong><span>Die Anwendung der BIM-Methode bei originären Planungsleistungen ist keine Zusatzleistung. Sie ist eine Grundsatzentscheidung für eine bestimmte Planungsmethode mit weitreichenden Folgen.</span></li>
    <li><strong>Neue Leistungen</strong><span>Die BIM-Methode enthält neue, zusätzliche Leistungen, zum Beispiel die BIM-Koordination des Planungsteams zur kollisionsfreien Planung. Diese Leistungen weichen von den traditionellen Leistungsbildern ab. Sie schaffen einen erheblichen Mehrwert im Projekt und erhöhen die Einflussnahme derjenigen, die diese Aufgabe übernehmen.</span></li>
    <li><strong>Neue Aufwandsverteilung</strong><span>Die BIM-Methode erzwingt eine neue Bewertung der Aufwandsverteilung zwischen den Fachdisziplinen im Planungsteam und zwischen den Leistungsphasen.</span></li>
    <li><strong>Neue Verträge und Vergütung</strong><span>Die Anwendung der BIM-Methode erfordert neue Vertrags- und Vergütungsregelungen. Die HOAI bildet Planungsleistungen nach der BIM-Methode nicht ab. Seite 07a behandelt die rechtlichen Aspekte.</span></li>
    </ol>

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

## 5 Zusammenarbeit in Bauprojekten {data-zeit="45" data-art="Inhalt"}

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

## Beispiel aus der Baupraxis: Der Lüftungsschacht {data-zeit="55" data-art="Beispiel"}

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

## Übung 01: Definitionen von BIM auf die vier Bausteine prüfen {.uebung data-zeit="60" data-art="Übung" data-dauer="ca. 15 min, Einzelarbeit"}

Die Übung prüft Lernziel 1.2. Als Hilfsmittel ist nur das Material zugelassen.

??? punkt "Material: drei Definitionen von BIM"
    Definition A, VDI 2552 Blatt 2:

    > „Methodik zur Planung, zur Ausführung und zum Betrieb von Bauwerken mit einem kollaborativen Ansatz auf Grundlage eines digitalen Bauwerks-Informations-Modells zur gemeinschaftlichen Nutzung.“

    Definition B, DIN SPEC 91400:

    > „Bauwerksinformationsmodellierung ist eine Arbeitsweise, bei der das räumliche Bauteilgefüge in einem digitalen Bauwerksinformationsmodell erfasst wird, wobei die Räume und Bauteile der baulichen und technischen Anlagen durch ihre charakteristischen Eigenschaften und durch ihre Beziehungen untereinander beschrieben werden.“ Anmerkung: „BIM dient der Strukturierung, der Visualisierung, der Ableitung sowie dem Austausch von Gebäude-, Bauteil- und Anlageninformationen.“

    Definition C, Albrecht 2015:

    > „BIM ist die digitale Abbildung der physikalischen und funktionalen Eigenschaften eines Bauwerks von der Grundlagenermittlung bis zum Rückbau/Abriss. Als solches dient es als Informationsquelle und Datendrehscheibe für die Zusammenarbeit über den gesamten Lebenszyklus des Bauwerks.“

    <span class="pruefen">Wortlaut der Definitionen A und B nach Deck 010, am Normtext zu prüfen</span>

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Prüfen Sie für jede Definition, ob sie die vier Bausteine enthält. Belegen Sie jeden enthaltenen Baustein mit einer Textstelle. Kennzeichnen Sie Bausteine, die nur indirekt oder gar nicht vorkommen. | Tabelle mit drei Definitionen und vier Bausteinen |
| b | Formulieren Sie eine eigene Definition von BIM in einem Satz, die alle vier Bausteine enthält. | Ein Satz |

??? punkt loesung "Musterlösung"
    **Teil a.** Gleichwertige Textstellen sind zulässig.

    | Baustein | A, VDI 2552 Blatt 2 | B, DIN SPEC 91400 | C, Albrecht 2015 |
    | --- | --- | --- | --- |
    | 3D-Bauwerksinformationsmodell | enthalten: „digitalen Bauwerks-Informations-Modells“ | enthalten: „räumliche Bauteilgefüge in einem digitalen Bauwerksinformationsmodell“ | enthalten: „digitale Abbildung der physikalischen und funktionalen Eigenschaften eines Bauwerks“ |
    | Methode | enthalten: „Methodik“ | enthalten: „Arbeitsweise“ | fehlt |
    | Kollaboration | enthalten: „kollaborativen Ansatz“, „gemeinschaftlichen Nutzung“ | indirekt: „Austausch von Gebäude-, Bauteil- und Anlageninformationen“ | enthalten: „Datendrehscheibe für die Zusammenarbeit“ |
    | Gesamter Lebenszyklus | enthalten: „Planung“, „Ausführung“, „Betrieb“ | fehlt | enthalten: „von der Grundlagenermittlung bis zum Rückbau/Abriss“ |

    Nur Definition A enthält alle vier Bausteine. Die prozessorientierte Definition B lässt den Lebenszyklus offen. Die modellorientierte Definition C beschreibt BIM als Abbildung und nicht als Methode. Erst die Zusammenschau der Definitionen ergibt die vier Bausteine.

    **Teil b.** Ein möglicher Satz lautet: „BIM ist eine Methode, bei der alle Beteiligten über den gesamten Lebenszyklus eines Bauwerks gemeinsam mit einem digitalen 3D-Bauwerksinformationsmodell arbeiten.“ Andere Formulierungen sind richtig, wenn sie alle vier Bausteine enthalten.

    **Bewertung.** Teil a ergibt 12 Punkte, je 1 Punkt für jedes richtig eingeordnete Feld mit passender Textstelle. Teil b ergibt 4 Punkte, je 1 Punkt für jeden enthaltenen Baustein. Die Übung ist ab 10 von 16 Punkten bestanden.

    **Häufige Fehler.** Studierende werten „Arbeitsweise“ in Definition B nicht als Methode. Methode und Arbeitsweise sind hier gleichbedeutend. Außerdem werten Studierende den „Austausch“ in Definition B als vollwertige Kollaboration. Austausch entspricht aber der Stufe Kommunikation aus Abschnitt 5. Er ist deshalb nur ein indirekter Hinweis auf Zusammenarbeit.
