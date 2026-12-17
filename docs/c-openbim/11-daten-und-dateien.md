---
title: "Daten und Dateien: IFC, MVD, COBie und GAEB"
teil: C
teil_titel: openBIM
seite: 11
ue: 4
foundation: {termin: 3, praesenz: 70, selbststudium: 65, hinweis: "Inhalt vorab lesen, Übung 11 auf ca. 45 min gekürzt"}
einleitung: >-
  „Schicken Sie uns das IFC“ ist in vielen Projekten die einzige Vorgabe zum Datenaustausch.
  Diese Einheit zeigt, was eine IFC-Datei enthält und welche Angaben eine vollständige Vorgabe braucht.
  Sie untersuchen ein Modell im Viewer, korrigieren einen Export in Revit und ordnen COBie und GAEB ein.
zeichnung: abb/11-schema-datei.svg
lernziele:
  - {lo: "4.3", text: "IFC als offenes Datenmodell beschreiben und seine Vorteile für den Austausch benennen."}
  - {lo: "4.3", text: "Schema, Datei und MVD voneinander unterscheiden."}
  - {lo: "4.4", text: "Zweck und Nutzen einer MVD erklären."}
  - {lo: "4.3", text: "aus einer IFC-Datei Version, räumliche Struktur und Merkmale eines Bauteils auslesen."}
  - {lo: "4.3", text: "natives Format, IFC, COBie, GAEB und PDF nach Zweck und Inhalt abgrenzen."}
ablauf:
  - {start: 0, dauer: 10, titel: Einstieg}
  - {start: 10, dauer: 100, titel: Inhalt}
  - {start: 110, dauer: 60, titel: Übung 11, art: uebung}
  - {start: 170, dauer: 10, titel: Quiz}
quiz_zeit: 170
quiz:
  - lo: "4.3"
    frage: Was beschreibt das IFC-Schema?
    antworten:
      - {text: "Die Klassen, Attribute und Beziehungen, mit denen Bauwerksinformationen abgebildet werden.", richtig: true, rueck: "Das Schema ist das Datenmodell. Die Datei enthält die Daten eines Projekts nach diesem Schema."}
      - {text: "Die Dateiendung .ifc.", rueck: "Die Endung kennzeichnet die Datei, nicht das Schema."}
      - {text: "Die Darstellung des Modells im Viewer.", rueck: "Die Darstellung ist Aufgabe des Viewers. Das Schema legt den Inhalt fest."}
  - lo: "4.4"
    frage: Warum ist die Vorgabe „IFC-Export“ ohne weitere Angaben nicht ausreichend?
    antworten:
      - {text: "Es fehlen IFC-Version und MVD. Erst beide zusammen legen fest, welche Inhalte übertragen werden.", richtig: true, rueck: "Eine vollständige Vorgabe lautet zum Beispiel IFC 4 Reference View."}
      - {text: "Es fehlt die Angabe der Dateigröße.", rueck: "Die Dateigröße ist eine Folge des Inhalts, keine Vorgabe."}
      - {text: "IFC darf nur aus Archicad exportiert werden.", rueck: "Zahlreiche Programme exportieren IFC. buildingSMART zertifiziert Exporte verschiedener Hersteller."}
  - lo: "4.3"
    frage: In einer IFC-Datei erscheinen alle Wände als IfcBuildingElementProxy. Was ist die wahrscheinlichste Ursache?
    antworten:
      - {text: "Die Zuordnung der Kategorien zu IFC-Klassen in der Exporteinstellung ist falsch.", richtig: true, rueck: "Die Autorensoftware ordnet ihre Kategorien beim Export IFC-Klassen zu. Fehlt die Zuordnung, entsteht ein Proxy."}
      - {text: "IFC kennt keine Klasse für Wände.", rueck: "IFC enthält die Klasse IfcWall."}
      - {text: "Der Viewer kann Wände nicht darstellen.", rueck: "Die Klasse steht in der Datei. Der Viewer zeigt an, was dort steht."}
  - lo: "4.3"
    frage: Ist jede Excel-Mappe mit Raum- und Bauteillisten eine COBie-Datei?
    antworten:
      - {text: "Nein. COBie legt Tabellenblätter, Spalten und Pflichtangaben fest. Nur eine Mappe nach dieser Struktur ist COBie.", richtig: true, rueck: "Die Tabellenmappe ist nur eine Darstellungsform von COBie."}
      - {text: "Ja, sobald die Mappe Räume enthält.", rueck: "Räume allein genügen nicht. Entscheidend ist die festgelegte Struktur."}
      - {text: "Ja, wenn die Mappe aus Revit exportiert wurde.", rueck: "Die Herkunft ist ohne Bedeutung. Entscheidend ist die Struktur."}
  - lo: "4.3"
    frage: Wofür wird GAEB verwendet?
    antworten:
      - {text: "Für den Austausch von Leistungsverzeichnissen, Angeboten und Aufträgen zwischen AVA-Programmen.", richtig: true, rueck: "GAEB ist der deutsche Standard für Ausschreibung, Vergabe und Abrechnung."}
      - {text: "Für den Austausch von Bauwerksmodellen mit Geometrie.", rueck: "Bauwerksmodelle werden mit IFC ausgetauscht. GAEB enthält keine Bauteilgeometrie."}
      - {text: "Für Abstimmungsthemen zwischen Fachplanern.", rueck: "Abstimmungsthemen werden mit BCF ausgetauscht."}
begriffe:
  - {begriff: IFC, text: "Industry Foundation Classes. Offenes Datenmodell für Bauwerksinformationen von buildingSMART, veröffentlicht als ISO 16739-1."}
  - {begriff: Schema, text: "Festlegung der Klassen, Attribute und Beziehungen eines Datenmodells. Das IFC-Schema liegt in Versionen vor, zum Beispiel IFC 4 oder IFC 4.3."}
  - {begriff: MVD, text: "Model View Definition. Festgelegter Ausschnitt aus dem IFC-Schema für einen Austauschzweck, zum Beispiel Reference View."}
  - {begriff: Property Set, text: "Gruppe von Merkmalen an einem Objekt. Standardisierte Gruppen beginnen mit Pset_, zum Beispiel Pset_DoorCommon."}
  - {begriff: GlobalId, text: "Eindeutige Kennung jedes IFC-Objekts mit 22 Zeichen. Sie bleibt über Exporte hinweg erhalten, wenn die Autorensoftware sie korrekt führt."}
  - {begriff: COBie, text: "Construction Operations Building information exchange. Festgelegte Teilmenge von Informationen für die Übergabe an den Betrieb."}
  - {begriff: GAEB, text: "Austauschformat des Gemeinsamen Ausschusses Elektronik im Bauwesen für Leistungsverzeichnisse in Ausschreibung, Vergabe und Abrechnung."}
quellen:
  - {text: "Deck 130 Offene Dateiformate (Folien 8 bis 22), Deck 020 (Folien 28 bis 31), Deck 030 (Folie 19)"}
  - {text: "ISO 16739-1:2024 Industry Foundation Classes (IFC) for data sharing in the construction and facility management industries", pruefen: "Titel und Übernahme als DIN EN ISO zu prüfen"}
  - {text: "buildingSMART International: IFC 4.3 Dokumentation", url: "https://ifc43-docs.standards.buildingsmart.org/"}
  - {text: "buildingSMART International: Model View Definitions", url: "https://technical.buildingsmart.org/standards/ifc/mvd/", pruefen: "Stand der MVD für IFC 4.3 zu prüfen"}
  - {text: "GAEB Datenaustausch XML", url: "https://www.gaeb.de/", pruefen: "aktuelle Version zu prüfen"}
  - {text: "Baustein „Daten und Dateien“ aus Uebergabe-BIM-Basic.md, Stand 08.12.2026", pruefen: "Abgleich mit dem Baustein ausstehend"}
  - {text: "Deck 130 Offene Dateiformate GAEB, IFC, USD (Version 02.0)"}
---

## Einstieg: Eine Wand als Proxy {data-zeit="0" data-art="Einstieg"}

??? punkt "Die Tragwerksplanung meldet, dass im IFC-Modell der Architektur keine Wände vorhanden sind."
    Im Viewer sind die Wände sichtbar. Der Filter auf die Klasse IfcWall ergibt aber kein Ergebnis. Alle Wände stehen in der Klasse IfcBuildingElementProxy.

??? punkt "Ein Proxy ist ein Bauteil ohne fachliche Bedeutung."
    IFC verwendet die Klasse IfcBuildingElementProxy für Elemente, die keiner anderen Klasse zugeordnet sind. Die Geometrie ist vollständig, die Bedeutung fehlt. Mengenermittlung und Prüfregeln, die nach Wänden filtern, finden diese Elemente nicht.

??? punkt "Die Ursache liegt im Export und nicht in der Datei."
    Die Autorensoftware ordnet beim Export ihre Kategorien den IFC-Klassen zu. Ist diese Zuordnung falsch eingestellt, entsteht ein Proxy. Diese Einheit erklärt den Aufbau von IFC, damit Sie solche Fehler erkennen.

## 1 Schema, Datei und MVD {data-zeit="10" data-art="Inhalt"}

??? punkt "Das Schema legt fest, welche Klassen, Attribute und Beziehungen es gibt."
    ![Das Schema IFC 4 enthält alle Klassen. Die MVD Reference View wählt einen Ausschnitt. Die Datei enthält die Projektdaten nach diesem Ausschnitt.](abb/11-schema-datei.svg){.abb}

    Das IFC-Schema enthält Klassen wie IfcWall, IfcDoor und IfcSpace. Es legt zum Beispiel fest, dass eine Tür in einer Öffnung einer Wand sitzt. Verbreitete Versionen sind IFC 2x3, IFC 4 und IFC 4.3.

??? punkt "Die Datei enthält die Daten eines Projekts nach einem Schema."
    Eine IFC-Datei ist eine Textdatei mit der Endung .ifc. Jede Zeile beschreibt ein Objekt mit seinen Attributen. Die Kopfzeile nennt die verwendete Schemaversion. Neben .ifc gibt es die Varianten .ifcXML und .ifcZIP.

??? punkt "Die MVD legt fest, welcher Ausschnitt des Schemas für einen Austauschzweck übertragen wird."
    Das vollständige Schema ist für die meisten Austauschzwecke zu umfangreich. Die MVD Reference View überträgt Bauteile zur Koordination, ohne parametrische Weiterbearbeitung beim Empfänger. Die MVD Design Transfer View ist für die Weiterbearbeitung gedacht. <span class="pruefen">Stand der Austauschdefinitionen für IFC 4.3 zu prüfen</span>

??? punkt "Die MVD ist die technische Konkretisierung der fachlichen Austauschanforderung."
    Deck 130, Folie 17: Eine Model View Definition (MVD) beschreibt, welche Teilmenge des IFC-Schemas für einen konkreten Austauschfall benötigt wird. Neben dem Ausschnitt des Schemas enthält sie Implementierungs- und Prüfregeln, zum Beispiel als MVD Concepts, für eine eindeutige Interpretation. Das IDM beschreibt Prozesse und Austauschanforderungen fachlich und für Menschen lesbar (Seite 09). Die MVD ist die technische, regelbasierte Konkretisierung dieser Anforderungen als prüfbare IFC-Sicht. Beispiele:

    - IFC 2x3 Coordination View 2.0: Austausch für die Koordination der Fachmodelle Architektur, Tragwerk und TGA
    - IFC 4 Reference View: Übergabe zur Referenzierung und Koordination
    - IFC 4 Design Transfer View: Übergabe zur weiteren Bearbeitung

    <span class="pruefen">Hinweis zur Folie: Deck 130 F17 schreibt „Version IFC 2.0“ (gemeint Coordination View 2.0) und ordnet auch der Reference View die Weiterbearbeitung zu. Die Seite folgt der Abgrenzung von buildingSMART.</span>

??? punkt "Eine vollständige Austauschvorgabe nennt Version und MVD."
    Die Angabe „IFC 4 Reference View“ ist vollständig. Die Angabe „IFC“ ist es nicht. Merkmale, Klassifikation und Prüfregeln gehören zusätzlich in die AIA. Seite 12 zeigt, wie diese Anforderungen als IDS maschinenlesbar werden.

??? punkt "IFC ist als internationale Norm veröffentlicht."
    IFC (Industry Foundation Classes) ist ein offener Standard im Bauwesen zur digitalen Beschreibung von Gebäudemodellen. buildingSMART entwickelt ihn weiter. IFC 4 ist seit dem 26.10.2016 Europäische Norm (Deck 020, Folie 28; Deck 130, Folie 14). IFC 4.3 ist als ISO 16739-1:2024 veröffentlicht. <span class="pruefen">Deck 130 F14 nennt für IFC 4.3 „Dez. 2023“, Deck 030 F19 „seit Dez. 2024“; Erscheinungsdatum ISO 16739-1:2024 und DIN-Fassung zu prüfen</span> IFC 4.3 erweitert das Schema um Infrastruktur wie Straßen, Brücken und Bahnanlagen. Für den Hochbau sind IFC 4 und IFC 4.3 weitgehend gleich aufgebaut.

## 2 Aufbau eines IFC-Modells {data-zeit="40" data-art="Inhalt"}

??? punkt "Ein IFC-Modell ist räumlich gegliedert."
    Die oberste Ebene ist das Projekt. Darunter folgen Grundstück, Gebäude und Geschoss. Bauteile werden einem Geschoss zugeordnet. Fehlt diese Zuordnung, lassen sich Mengen nicht geschossweise auswerten.

    | Ebene | IFC-Klasse | Beispiel |
    | --- | --- | --- |
    | Projekt | IfcProject | Neubau Kita Lindenweg |
    | Grundstück | IfcSite | Flurstück 1234/5 |
    | Gebäude | IfcBuilding | Haus A |
    | Geschoss | IfcBuildingStorey | EG, 1. OG |
    | Raum | IfcSpace | Gruppenraum 1.04 |
    | Bauteil | IfcWall, IfcDoor, IfcSlab | Außenwand AW-01 |

??? punkt "Jedes Bauteil gehört zu einer Klasse und kann einen Typ haben."
    Die Klasse beschreibt die Art des Bauteils, zum Beispiel IfcDoor. Der Typ fasst gleiche Bauteile zusammen, zum Beispiel alle Türen T30 mit 1,01 m Breite. Merkmale am Typ gelten für alle Exemplare dieses Typs.

    ![Die Klasse IfcWindow erbt ihre Attribute über mehrere Stufen von der obersten Klasse IfcRoot.](bilder/11-vererbung-ifcwindow.png)

    Jede Klasse erbt die Attribute der Klassen über ihr. Deshalb besitzt ein Fenster wie jedes Objekt eine GlobalId. <span class="pruefen">IfcWindowStandardCase ist in IFC 4.3 nicht mehr enthalten, Abbildung zu prüfen</span>

??? punkt "Merkmale stehen in Gruppen, den Property Sets."
    buildingSMART definiert Standardgruppen mit dem Präfix Pset_. Die Gruppe Pset_DoorCommon enthält zum Beispiel FireRating und IsExternal. Projektbezogene Merkmale stehen in eigenen Gruppen, deren Namen die AIA festlegen sollte.

??? punkt "Mengen stehen in eigenen Gruppen, den Quantity Sets."
    Die Gruppe Qto_WallBaseQuantities enthält zum Beispiel Länge, Höhe und Nettofläche einer Wand. Die Autorensoftware berechnet diese Werte beim Export. NOVA AVA und andere AVA-Programme lesen diese Mengen für die Kostenermittlung auf Seite 16.

??? punkt "Die GlobalId macht jedes Objekt über Exporte hinweg wiedererkennbar."
    Jedes IFC-Objekt hat eine eindeutige Kennung mit 22 Zeichen. BCF-Themen und Prüfberichte verweisen über diese Kennung auf Bauteile. Vergibt die Autorensoftware bei jedem Export neue Kennungen, gehen diese Verweise verloren.

??? punkt "Ein IFC-Objekt besteht aus sechs Bausteinen, die auch die IDS prüft."
    BIM 2, Vorlesung 04, Folie 25, beschreibt die Bausteine für IFC4 (ISO 16739-1) in der Modellansicht Reference View:

    | Baustein | Beispiel | IDS-Facette |
    | --- | --- | --- |
    | Entität und PredefinedType | IFC-Klasse wie IfcDoor, IfcSpace, IfcBuildingElementProxy, Untertyp aus einer festen Liste wie DOOR, GATE oder PROVISIONFORVOID | Entity |
    | Attribute | fest im Schema: GlobalId, Name, Description, Tag, LongName bei IfcSpace, OverallHeight | Attribute |
    | Merkmale | in Property Sets, zum Beispiel Pset_DoorCommon.FireRating, oder in eigenen Property Sets | Property |
    | Klassifikation | Verweis auf ein System, zum Beispiel DIN 276, Kostengruppe 344 | Classification |
    | Material und Beziehungen | Materialzuordnung, Lage im Geschoss, Füllung einer Öffnung | Material, PartOf |

    Standard-Property-Sets mit dem Präfix Pset_ sind im Schema festgelegt und von jeder Software lesbar. Eigene Property Sets sind erlaubt, müssen aber im BAP vereinbart sein. Sonst sucht die Prüfung am falschen Ort. Auch der Datentyp gehört zur Anforderung: Eine Breite als IfcPositiveLengthMeasure ist eine Länge, als IfcReal ist sie nur eine Zahl. Steht der PredefinedType auf USERDEFINED, steht der eigentliche Typ im Attribut ObjectType (Notiz zur Folie).

??? punkt "Dieselbe Information kann an drei Orten stehen. Nur ein Ort ist vereinbart."
    BIM 2, Vorlesung 04, Folie 26, zeigt das am Feuerwiderstand einer Tür:

    | Ort | Beispiel | Folge |
    | --- | --- | --- |
    | im Namen | Name = „Brandschutztür T30 Halle/Flur“ | für Menschen lesbar, aber nicht auswertbar: keine Prüfung, kein Filter |
    | im Standard-Property-Set | Pset_DoorCommon.FireRating = „EI2 30-C5“ | von jeder Software gelesen, von Solibri, Dalux und IDS ohne Konfiguration gefunden |
    | im eigenen Property Set | eigenes Pset, Merkmal Feuerwiderstand = „EI2 30-C5“ | fachlich vorhanden, formal am falschen Ort; die IDS-Regel auf Pset_DoorCommon schlägt fehl |

    Wie ein Merkmal in das Property Set kommt, entscheidet das Export-Mapping der Autorensoftware. In Archicad ist das die Eigenschaften-Zuordnung beim IFC-Export, in Revit sind es gemeinsam genutzte Parameter und die IFC-Exportkonfiguration. Für die Koordination folgt daraus: Der vereinbarte Ort steht im BAP als Mapping-Tabelle und wird bei jeder Lieferung geprüft.

??? punkt "Die Mapping-Tabelle ordnet jeder Anforderung einen Ort im IFC-Modell zu."
    BIM 2, Vorlesung 04, Folien 27 und 28, zeigen Mapping-Tabellen als Vorschlag für den BAP. Jede Zeile nennt die Anforderung aus der AIA, die IFC-Klasse mit PredefinedType, den Ort im IFC-Modell, den Datentyp, den Wertebereich oder das Muster und den Meilenstein, ab dem die Information gilt. Auszug für Türen und Räume:

    | Anforderung | IFC-Klasse | Ort im IFC | Datentyp | Wertebereich |
    | --- | --- | --- | --- | --- |
    | Feuerwiderstand | IfcDoor | Pset_DoorCommon.FireRating | IfcLabel | nach DIN EN 13501-2, zum Beispiel EI2 30-C5, keine Schreibweise T30 nach DIN 4102 |
    | Rauchschutz | IfcDoor | Pset_DoorCommon.SmokeStop | IfcBoolean | TRUE oder FALSE |
    | Barrierefreiheit | IfcDoor | Pset_DoorCommon.HandicapAccessible | IfcBoolean | TRUE oder FALSE |
    | Raumnummer | IfcSpace | Attribut Name, zusätzlich Pset_SpaceCommon.Reference | IfcLabel | festes Muster |
    | Raumbezeichnung | IfcSpace | Attribut LongName | IfcLabel | frei, nicht leer |
    | Kostengruppe DIN 276 | alle Bauteile der KG 300 und 400 | IfcClassificationReference, System „DIN 276“ | Identification | dreistellig, zum Beispiel 344 |

    Für Durchbruchsanfragen im TGA-Modell nennt Folie 28 einen Platzhalter je Anfrage als IfcBuildingElementProxy mit PredefinedType PROVISIONFORVOID. Form und Abmessungen stehen im Standard-Property-Set Pset_ProvisionForVoid (Shape, Width, Height oder Diameter, Depth, System). Nummer, Status (angefragt, geprüft, freigegeben, abgelehnt) sowie Anfrage- und Freigabedatum haben keinen Standardort und stehen in einem vereinbarten eigenen Property Set. Das durchdrungene Bauteil ist im IFC-Modell nicht verknüpft. Eine Prüfung ermittelt es über die Geometrie.

??? punkt "IFC ist klar strukturiert, aber nicht trivial."
    Deck 130, Folie 16, zeigt eine Zeile aus einer IFC-Datei:

        #1765616= IFCPIPEFITTINGTYPE('3SSOJyIz9AnRgHIf6Uf0He',#41,'1D',$,$,$,(#1765615),'16025959',$,.NOTDEFINED.);

    Die Zeile beginnt mit einer Nummer, unter der andere Zeilen auf das Objekt verweisen. Es folgen die Klasse, hier ein Rohrformteil-Typ, und die Attribute in der Reihenfolge des Schemas: GlobalId, Verweis auf den Ersteller, Name und weitere Angaben. Ein `$` steht für ein leeres Attribut. Die Bedeutung jedes Attributs steht in der Dokumentation des Schemas. Ergänzung: Die Erläuterung der Zeile ist nicht Teil der Folie.

## 3 Export aus der Autorensoftware {data-zeit="70" data-art="Inhalt"}

??? punkt "Die Exporteinstellung entscheidet über die Qualität der IFC-Datei."
    In Revit legen Sie die Einstellung unter Datei, Exportieren, IFC fest. Dort wählen Sie Version und MVD und bestimmen, welche Merkmalgruppen und Mengen exportiert werden. Das Büro speichert eine geprüfte Einstellung als Vorlage.

    ![Der Dialog für die IFC-Exporteinstellung in Autodesk Revit. Auf der Registerkarte Allgemein stehen IFC-Version, Austauschanforderung und Koordinatenbasis.](bilder/11-revit-ifc-export.png)

    Das Feld Koordinatenbasis entscheidet über die Lage des Modells. Das Praxisproblem weiter unten zeigt die Folgen einer falschen Wahl. Bildschirmfoto: Autodesk Revit, Dialog IFC-Export.

??? punkt "Die Zuordnung von Kategorien zu IFC-Klassen wird in einer Tabelle gepflegt."
    Revit führt dafür eine Zuordnungstabelle für Kategorien. Einzelne Bauteile ordnen Sie über den Parameter IfcExportAs einer anderen Klasse zu. Das Proxy-Problem aus dem Einstieg lösen Sie an dieser Stelle.

??? punkt praxis "Praxisproblem: Das Architekturmodell liegt im Koordinationsmodell 300 km neben dem Tragwerksmodell."
    **Befund.** In Solibri oder Dalux erscheinen die Fachmodelle weit voneinander entfernt oder gegeneinander verdreht. Eine Kollisionsprüfung ist so nicht möglich.

    **Ursache.** Ein Büro exportiert bezogen auf den internen Ursprung von Revit, das andere bezogen auf Landeskoordinaten. Beide Exporte sind für sich korrekt, passen aber nicht zusammen.

    **Abhilfe.** Der BAP legt Projektnullpunkt, Koordinatensystem, Höhenbezug und Nordrichtung fest. Jedes Fachmodell enthält am Projektnullpunkt einen kleinen Kontrollkörper. In der Exporteinstellung wählen alle Büros dieselbe Koordinatenbasis und prüfen die Lage vor dem ersten Austausch.

??? punkt "Jeder Export wird vor dem Versand im Viewer geprüft."
    Prüfen Sie mindestens Version, Lage, Geschossstruktur und die Klassen der wichtigsten Bauteile. Ein kostenfreier Viewer wie Solibri Anywhere oder der Dalux-Viewer genügt dafür. Seite 12 zeigt die regelbasierte Prüfung.

??? punkt "Für den IFC-Austausch braucht es oft viel Erklärung."
    Deck 130, Folie 19: Am Beispiel von Revit umfasst ein Handbuch für den IFC-Austausch über 50 Seiten Erläuterung, davon etwa 10 Seiten zur grundsätzlichen Erläuterung von IFC. Deck 020, Folie 30, verweist auf ein kostenfreies Handbuch für den IFC-Austausch als Handreichung.

    Kostenfreie IFC-Viewer nach Deck 130, Folie 21, und Deck 020, Folie 31:

    - Autodesk Viewer (online ohne Installation): viewer.autodesk.com
    - BIMcollab Zoom: bimcollab.com
    - FZK Viewer des KIT: iai.kit.edu
    - Open IFC Viewer: openifcviewer.com
    - Solibri Anywhere: solibri.com

## 4 COBie, GAEB und die Abgrenzung der Formate {data-zeit="85" data-art="Inhalt"}

??? punkt "COBie übergibt die Informationen, die der Betrieb benötigt."
    COBie enthält Räume, Bauteiltypen, Komponenten, Systeme, Hersteller und Wartungsangaben. COBie ist als Teilmenge von IFC definiert. Häufig wird COBie als Tabellenmappe mit festgelegten Blättern übergeben. Nur eine Mappe mit dieser Struktur ist COBie.

??? punkt "GAEB ermöglicht den standardisierten Austausch von Leistungsverzeichnissen."
    Deck 130, Folien 8 bis 10: Der Gemeinsame Ausschuss Elektronik im Bauwesen (GAEB) hat seit 1966 die Aufgabe, die Rationalisierung im Bauwesen mittels Datenverarbeitung zu fördern. Die GAEB-Datei ermöglicht den elektronischen und standardisierten Austausch von Informationen im Bauprozess. Sie nutzt die Beschreibungssprache XML (eXtensible Markup Language), um komplexe Strukturen zu übertragen. Verschiedene Austauschphasen, zum Beispiel X83 und X84, sorgen dafür, dass alle Partner auf identische Daten zugreifen.

    Die Basisidee: Ein Leistungsverzeichnis enthält Positionen mit klar definierten Merkmalen, etwa Positionsnummern, Kurz- und Langtexten, Mengenansätzen und Einheitspreisen. Diese Informationen stehen in GAEB-Dateien, die jede GAEB-kompatible Software lesen kann. GAEB erleichtert so den durchgängigen Datenaustausch von der Planung über die Ausschreibung bis zur Abrechnung und Dokumentation. GAEB ist eng mit DIN-Normen verbunden, zum Beispiel mit DIN 276 für Kostengruppen. Die Vorteile sind:

    - Zeitersparnis und weniger Fehler, weil Daten nicht mehrfach erfasst werden
    - Vergleichbarkeit von Angeboten auf einheitlicher Grundlage
    - Transparenz und effiziente Kommunikation im Projekt

??? punkt "GAEB ist der Standard für Leistungsverzeichnisse."
    GAEB regelt den Austausch zwischen AVA-Programmen von der Ausschreibung bis zur Abrechnung. Jede Phase hat eine eigene Kennung, zum Beispiel X81 für das Leistungsverzeichnis und X84 für das Angebot. <span class="pruefen">aktuelle Version GAEB DA XML zu prüfen</span> GAEB enthält keine Bauteilgeometrie. NOVA AVA übernimmt Mengen aus dem IFC-Modell und gibt das Leistungsverzeichnis als GAEB-Datei aus.

??? punkt "Jedes Format hat einen eigenen Zweck."
    Ein Projekt benötigt in der Regel mehrere Formate nebeneinander. Die AIA legt fest, welches Format zu welchem Meilenstein geliefert wird.

    | Format | Inhalt | Zweck | Bearbeitbar beim Empfänger |
    | --- | --- | --- | --- |
    | natives Format (RVT, PLN) | Modell mit Parametrik | Arbeit im eigenen Büro | nur mit derselben Software |
    | IFC | Bauteile, Merkmale, Geometrie | Koordination, Prüfung, Übergabe | eingeschränkt |
    | COBie | Räume, Typen, Komponenten, Wartung | Übergabe an den Betrieb | als Tabelle |
    | GAEB | Leistungspositionen, Mengen, Preise | Ausschreibung, Vergabe, Abrechnung | in der AVA |
    | PDF | Pläne und Dokumente | verbindliche Dokumentation | nein |

??? punkt "Ob IFC durch neue Formate wie USD abgelöst wird, ist offen."
    Deck 130, Folie 22, stellt unter der Frage „Zukunft?“ zwei Beiträge gegenüber. Ein Fachartikel aus dem Jahr 2024 vertritt die These, IFC gehöre der Vergangenheit an und große CAD-Anbieter seien bereit, IFC zugunsten von USD aufzugeben. Ein Papier des Ingenieurbüros Arup fragt dagegen, ob USD und IFC Verwandte sind, die sich ergänzen. Ergänzung: USD steht für Universal Scene Description. Das Format stammt aus der Film- und Animationsbranche und beschreibt vor allem Geometrie, Materialien und Szenen. Bauteilbedeutung, Merkmale und Beziehungen, wie IFC sie definiert, deckt USD nicht in gleicher Weise ab. <span class="pruefen">Stand der Entwicklung zu prüfen</span>

## Übung 11: Ein IFC-Modell untersuchen {.uebung data-zeit="110" data-art="Übung" data-dauer="ca. 60 min, Einzelarbeit"}

Die Übung prüft die Lernziele 4.3 und 4.4.

??? punkt "Material: IFC-Datei, Viewer und Revit"
    Sie verwenden die IFC-Datei aus Übung 10. Sie öffnen die Datei in Solibri Anywhere oder im Dalux-Viewer. Für Teil a öffnen Sie die Datei zusätzlich in einem Texteditor. Für Teil d benötigen Sie Revit mit dem Beispielprojekt.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Ermitteln Sie aus der Kopfzeile der Datei die IFC-Version und die MVD. | Version und MVD |
| b | Ermitteln Sie im Viewer die Anzahl der Geschosse und deren Namen. | Anzahl und Liste der Geschossnamen |
| c | Wählen Sie eine Außentür. Notieren Sie Klasse, GlobalId und die Werte von FireRating und IsExternal aus Pset_DoorCommon. | Vier Angaben zu einer Tür |
| d | Ordnen Sie in Revit ein Geländer über IfcExportAs der Klasse IfcRailing zu. Exportieren Sie erneut und prüfen Sie die Klasse im Viewer. | Klasse vor und nach der Änderung |
| e | Begründen Sie, welches Format aus der Abgrenzungstabelle der Betreiber für die Wartungsplanung erhalten sollte. | Ein Format mit Begründung in zwei Sätzen |

??? punkt loesung "Musterlösung"
    **Teil a.** Die Kopfzeile enthält die Angabe FILE_SCHEMA. Bei einem Export nach IFC 4 Reference View lautet sie FILE_SCHEMA(('IFC4')). Die MVD steht in der Angabe FILE_DESCRIPTION, zum Beispiel ViewDefinition [ReferenceView_V1.2]. <span class="pruefen">Schreibweise im aktuellen Revit-Export zu prüfen</span>

    **Teil b.** Die Anzahl hängt vom Modell ab. Die Geschosse stehen im Modellbaum unter IfcBuilding. Richtig ist die vollständige Liste mit Namen. Englische Geschossnamen im Beispielprojekt sind kein Fehler der Bearbeitung. In einem deutschen Projekt regelt die Modellierungsrichtlinie die Benennung.

    **Teil c.** Erwartet werden die Klasse IfcDoor, eine GlobalId mit 22 Zeichen und die beiden Merkmalwerte. Ein leeres FireRating ist ein Befund und kein Fehler der Bearbeitung. Es zeigt, dass das Merkmal im Revit-Modell nicht gepflegt oder nicht zugeordnet ist.

    **Teil d.** Vor der Änderung erscheint das Geländer häufig als IfcBuildingElementProxy. Nach der Änderung erscheint es als IfcRailing. Der Vergleich beider Exporte im Viewer belegt die Wirkung der Einstellung.

    **Teil e.** Der Betreiber sollte COBie erhalten. COBie enthält Typen, Komponenten, Hersteller und Wartungsangaben in festgelegter Struktur und lässt sich in ein CAFM-System übernehmen.

    **Bewertung.** Teil a, b und e ergeben je 2 Punkte. Teil c ergibt 4 Punkte. Teil d ergibt 2 Punkte. Die Übung ist ab 7 von 12 Punkten bestanden.

    **Häufiger Fehler in Teil c.** Studierende lesen den Wert aus einer projektbezogenen Gruppe statt aus Pset_DoorCommon. Der Wert kann gleich lauten, die Prüfregel auf Seite 12 findet ihn aber nur in der vereinbarten Gruppe.
