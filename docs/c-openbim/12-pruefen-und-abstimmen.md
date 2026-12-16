---
title: "Prüfen und Abstimmen: IDS, BCF und bSDD"
teil: C
teil_titel: openBIM
seite: 12
ue: 4
foundation: {termin: 3, praesenz: 60, selbststudium: 65, hinweis: "Übung 12 in Solibri auf ca. 45 min gekürzt, bSDD und Domains im Selbststudium"}
einleitung: >-
  Ein Modell ist erst brauchbar, wenn es die vereinbarten Informationen enthält und mit den Fachmodellen abgestimmt ist.
  Diese Einheit zeigt, wie Sie Anforderungen maschinenlesbar beschreiben und ein Modell dagegen prüfen.
  Sie übergeben einen Befund als BCF-Thema an die verantwortliche Rolle.
zeichnung: abb/12-pruefkreislauf.svg
lernziele:
  - {lo: "4.4", text: "Zweck und Nutzen von IDS beschreiben."}
  - {lo: "4.4", text: "eine IDS-Anforderung lesen und als Satz in der AIA formulieren."}
  - {lo: "4.6", text: "den Inhalt eines BCF-Themas benennen und ein BCF-Thema erstellen."}
  - {lo: "4.6", text: "erklären, wofür der bSDD genutzt wird, und ihn von IFC, IDS und AIA abgrenzen."}
  - {text: "Property Domain und Classification Domain an einem Beispiel unterscheiden."}
  - {lo: "3.3", text: "den Zusammenhang zwischen AIA, IDS, Prüfbericht und BCF darstellen."}
ablauf:
  - {start: 0, dauer: 10, titel: Einstieg}
  - {start: 10, dauer: 80, titel: Inhalt}
  - {start: 90, dauer: 55, titel: Übung 12, art: uebung}
  - {start: 145, dauer: 10, titel: Quiz}
unterlagen:
  - {titel: "IDS-Datei zur Übung", datei: "unterlagen/12-aussenwand.ids"}
quiz_zeit: 145
quiz:
  - lo: "4.4"
    frage: Was ist eine IDS?
    antworten:
      - {text: "Eine maschinenlesbare Datei, die festlegt, welche Informationen welche Bauteile in einem IFC-Modell tragen müssen.", richtig: true, rueck: "Prüfprogramme lesen die IDS und prüfen das Modell automatisch dagegen."}
      - {text: "Ein Viewer für IFC-Dateien.", rueck: "IDS ist ein Datenformat und kein Programm."}
      - {text: "Ein Austauschformat für Leistungsverzeichnisse.", rueck: "Leistungsverzeichnisse werden mit GAEB ausgetauscht."}
  - lo: "4.4"
    frage: Aus welchen zwei Teilen besteht eine Spezifikation in einer IDS?
    antworten:
      - {text: "Anwendbarkeit und Anforderungen", richtig: true, rueck: "Die Anwendbarkeit wählt die Bauteile aus. Die Anforderungen legen fest, was diese Bauteile enthalten müssen."}
      - {text: "Geometrie und Material", rueck: "Material kann Gegenstand einer Anforderung sein, ist aber nicht die Grundstruktur."}
      - {text: "Kopfzeile und Datenteil", rueck: "Das ist der Aufbau einer IFC-Datei."}
  - lo: "4.6"
    frage: Was enthält ein BCF-Thema?
    antworten:
      - {text: "Titel, Status, Zuständigkeit, Kommentare und eine Ansicht mit Kameraposition und Bauteilbezug", richtig: true, rueck: "Der Empfänger öffnet die Ansicht in seiner eigenen Software und sieht die betroffenen Bauteile."}
      - {text: "Das vollständige IFC-Modell", rueck: "BCF überträgt nur das Thema und verweist über die GlobalId auf Bauteile."}
      - {text: "Eine Kostenermittlung", rueck: "Kosten gehören nicht zum Inhalt eines BCF-Themas."}
  - lo: "4.6"
    frage: Wofür nutzt man den bSDD?
    antworten:
      - {text: "Um Klassen und Merkmale mit eindeutiger Definition und Kennung aus einem gemeinsamen Katalog zu verwenden.", richtig: true, rueck: "Alle Beteiligten beziehen sich damit auf dieselbe Definition eines Merkmals."}
      - {text: "Um IFC-Dateien zu speichern.", rueck: "Modelle liegen in der CDE. Der bSDD enthält Definitionen, keine Modelle."}
      - {text: "Um Kollisionen zu prüfen.", rueck: "Kollisionen prüft ein Prüfprogramm wie Solibri."}
  - lo: "3.3"
    frage: Ein BCF-Thema öffnet beim Empfänger die richtige Kameraposition, aber kein Bauteil ist ausgewählt. Was ist die wahrscheinlichste Ursache?
    antworten:
      - {text: "Die GlobalId der Bauteile hat sich zwischen den Modellfassungen geändert.", richtig: true, rueck: "BCF verweist über die GlobalId auf Bauteile. Neue Kennungen bei jedem Export brechen diesen Verweis."}
      - {text: "BCF speichert keine Bauteilauswahl.", rueck: "Eine Ansicht in BCF enthält Kamera, Bauteilauswahl und Sichtbarkeit."}
      - {text: "Der Empfänger nutzt ein anderes Betriebssystem.", rueck: "Das Betriebssystem hat keinen Einfluss auf den Bauteilbezug."}
begriffe:
  - {begriff: IDS, text: "Information Delivery Specification. Standard von buildingSMART für maschinenlesbare Informationsanforderungen an IFC-Modelle."}
  - {begriff: Anwendbarkeit, text: "Teil einer IDS-Spezifikation, der festlegt, für welche Bauteile eine Anforderung gilt."}
  - {begriff: Facette, text: "Baustein einer IDS-Spezifikation: Klasse, Attribut, Merkmal, Klassifikation, Material oder Zugehörigkeit."}
  - {begriff: BCF, text: "BIM Collaboration Format. Standard von buildingSMART für den Austausch von Abstimmungsthemen mit Ansicht und Bauteilbezug."}
  - {begriff: bSDD, text: "buildingSMART Data Dictionary. Online-Katalog mit Klassen und Merkmalen, jeweils mit Definition und eindeutiger Kennung."}
  - {begriff: Property Domain, text: "Bedeutungsraum einer Eigenschaft, zum Beispiel IFC Property Set, bSDD oder projektspezifisches Wörterbuch."}
  - {begriff: Classification Domain, text: "Bedeutungsraum einer Klassifikation, zum Beispiel DIN 276, DIN 277 oder Uniclass."}
  - {begriff: Prüfbericht, text: "Ergebnis einer Modellprüfung mit allen Befunden, ihrem Bauteilbezug und ihrer Bewertung."}
quellen:
  - {text: "buildingSMART International: Information Delivery Specification (IDS) 1.0", url: "https://technical.buildingsmart.org/projects/information-delivery-specification-ids/", pruefen: "Adresse und Datum der Verabschiedung zu prüfen"}
  - {text: "buildingSMART: IDS-Repository mit Dokumentation und Beispielen", url: "https://github.com/buildingSMART/IDS"}
  - {text: "buildingSMART: BCF-XML", url: "https://github.com/buildingSMART/BCF-XML", pruefen: "aktuelle Version zu prüfen"}
  - {text: "buildingSMART Data Dictionary", url: "https://search.bsdd.buildingsmart.org/"}
  - {text: "BIM 1, Vorlesung 05 Datenqualität, Klassifikation und prüfbare Informationsanforderungen (Folien 12 bis 22)"}
  - {text: "Deck 020 Basiswissen Koordination (Version 02.0)"}
---

## Einstieg: Die Prüfung per Augenschein {data-zeit="0" data-art="Einstieg"}

??? punkt "Die AIA verlangt an allen Außenwänden einen U-Wert. Das Modell hat 340 Außenwände."
    Eine Prüfung per Augenschein bedeutet, jede Wand anzuklicken und das Merkmal zu lesen. Das kostet Stunden und ist fehleranfällig. Bei jeder neuen Modellfassung beginnt die Prüfung von vorn.

??? punkt "Eine Anforderung in Textform kann kein Programm prüfen."
    Ein Satz in der AIA lässt Spielraum. Der Merkmalname kann „U-Wert“, „U_Wert“ oder „ThermalTransmittance“ lauten. Ein Prüfprogramm braucht einen eindeutigen Namen, eine Merkmalgruppe und einen zulässigen Wertebereich.

??? punkt "Diese Einheit verbindet Anforderung, Prüfung und Abstimmung zu einem Kreislauf."
    ![Kreislauf: Aus der AIA entsteht eine IDS. Die Prüfung vergleicht das IFC-Modell mit der IDS. Jeder Befund wird als BCF-Thema an die Autorensoftware zurückgegeben, dort korrigiert und als neue Modellfassung geliefert.](abb/12-pruefkreislauf.svg){.abb .breit}

    Die Anforderung steht in der AIA und als IDS-Datei. Das Prüfprogramm erzeugt einen Prüfbericht. Jeder Befund wird als BCF-Thema an die verantwortliche Rolle übergeben.

## 1 IDS: Anforderungen maschinenlesbar {data-zeit="10" data-art="Inhalt"}

??? punkt "Eine IDS ist eine XML-Datei mit Prüfregeln für IFC-Modelle."
    IDS steht für Information Delivery Specification. buildingSMART hat die Version 1.0 im Jahr 2024 als Standard verabschiedet. <span class="pruefen">Datum zu prüfen</span> Prüfprogramme wie Solibri lesen die IDS und prüfen ein Modell automatisch.

??? punkt "Jede Spezifikation besteht aus Anwendbarkeit und Anforderungen."
    Die Anwendbarkeit wählt die Bauteile aus, für die eine Regel gilt. Die Anforderungen legen fest, was diese Bauteile enthalten müssen. Beide Teile verwenden dieselben Bausteine, die Facetten. IDS kennt die Facetten Klasse, Attribut, Merkmal, Klassifikation, Material und Zugehörigkeit.

??? punkt "Der folgende Ausschnitt verlangt an allen Türen eine Brandschutzklasse."
    Die Anwendbarkeit wählt alle Objekte der Klasse IfcDoor aus. Die Anforderung verlangt das Merkmal FireRating in Pset_DoorCommon. Zulässig sind nur die Werte T30 und T90.

        <ids:specification ifcVersion="IFC4"
         name="Türen mit Brandschutzklasse">
         <ids:applicability minOccurs="1" maxOccurs="unbounded">
          <ids:entity>
           <ids:name>
            <ids:simpleValue>IFCDOOR</ids:simpleValue>
           </ids:name>
          </ids:entity>
         </ids:applicability>
         <ids:requirements>
          <ids:property dataType="IFCLABEL" cardinality="required">
           <ids:propertySet>
            <ids:simpleValue>Pset_DoorCommon</ids:simpleValue>
           </ids:propertySet>
           <ids:baseName>
            <ids:simpleValue>FireRating</ids:simpleValue>
           </ids:baseName>
           <ids:value>
            <xs:restriction base="xs:string">
             <xs:enumeration value="T30"/>
             <xs:enumeration value="T90"/>
            </xs:restriction>
           </ids:value>
          </ids:property>
         </ids:requirements>
        </ids:specification>

??? punkt "Die IDS macht einen Teil der AIA prüfbar, ersetzt sie aber nicht."
    Die AIA beschreibt Ziele, Anwendungsfälle, Rollen und Lieferzeitpunkte. Die IDS beschreibt nur die Informationen am Modell. Beide Dokumente verwenden dieselben Merkmalnamen. Weicht ein Name in der IDS von der AIA ab, prüft das Programm gegen eine andere Anforderung als vereinbart.

## 2 bSDD: Merkmale aus einem gemeinsamen Katalog {data-zeit="35" data-art="Inhalt"}

??? punkt "Der bSDD ist ein digitales Wörterbuch für Bauwerksinformationen."
    bSDD steht für buildingSMART Data Dictionary. Es beschreibt fünf Dinge (BIM 1, Vorlesung 05, Folie 12):

    | Inhalt | Beispiel |
    | --- | --- |
    | Klassen | Tür, Wand, Fenster, Material oder technisches System |
    | Eigenschaften | Feuerwiderstand, Breite, U-Wert, Kostengruppe |
    | Beziehungen | Welche Eigenschaften gehören zu welchen Klassen? |
    | Bedeutungen | Begriffe werden eindeutig beschrieben und über eine eigene Internetadresse referenzierbar. |
    | Übersetzungen und Synonyme | Unterschiedliche Begriffe verweisen auf dieselbe fachliche Bedeutung. |

    Merksatz: Der bSDD hilft, dass Menschen und Maschinen dieselbe Sprache sprechen. Der Katalog enthält die Klassen von IFC und die Klassifikationen und Merkmale verschiedener Herausgeber. Er ist unter search.bsdd.buildingsmart.org frei durchsuchbar.

??? punkt "Ohne gemeinsames Wörterbuch entstehen Medienbrüche und Prüfprobleme."
    | Problem ohne bSDD | Nutzen mit bSDD |
    | --- | --- |
    | Unterschiedliche Begriffe für dieselbe Sache: Feuerwiderstand, FireRating, Brandschutzklasse | Eindeutige Definitionen |
    | Gleiche Begriffe werden unterschiedlich verstanden: „Türbreite“ kann Rohbaumaß, lichtes Maß oder Nennmaß meinen. | Maschinenlesbare Referenzen |
    | Attribute werden in jedem Projekt neu erfunden. | Unterstützung mehrsprachiger Begriffe |
    | Software erkennt die Bedeutung nicht sicher. Gleich benannte Properties sind nicht automatisch gleichwertig. | Grundlage für einheitliche Informationsanforderungen und Verbindung zu IFC und IDS |

    Quelle: BIM 1, Vorlesung 05, Folie 13.

??? punkt "Der bSDD ist nicht IFC, nicht IDS und nicht AIA."
    | Begriff | Aufgabe | Art |
    | --- | --- | --- |
    | IFC | Transportiert Modell- und Attributdaten. | Datenschema und Austauschformat |
    | bSDD | Definiert die Bedeutung von Begriffen, Klassen und Eigenschaften. | Semantisches Wörterbuch |
    | IDS | Legt maschinenlesbar fest, welche Informationen ein Modell enthalten muss. | Technische Prüfspezifikation |
    | AIA | Beschreibt die Anforderungen des Auftraggebers an Informationslieferungen. | Projektbezogenes Anforderungsdokument |

    Merksatz: IFC transportiert die Daten, der bSDD erklärt die Bedeutung, die IDS prüft die Anforderungen, die AIA beschreiben den Bedarf (BIM 1, Vorlesung 05, Folie 14).

??? punkt "Eigenschaften und Ordnungssysteme brauchen jeweils einen definierten Bedeutungsraum."
    Die Property Domain ist der Bedeutungsraum einer Eigenschaft. Das kann ein IFC Property Set, der bSDD, ein projektspezifisches Wörterbuch oder ein nationales Merkmalsystem sein. Sie klärt, was zum Beispiel „FireRating“ oder „DIN276_Kostengruppe“ genau bedeutet.

    Die Classification Domain ist der Bedeutungsraum einer Klassifikation, zum Beispiel DIN 276, DIN 277, Uniclass, OmniClass, CoClass oder ETIM. Sie klärt, nach welchem System ein Objekt eingeordnet wird (BIM 1, Vorlesung 05, Folie 15).

    | | Beispiel 1: Feuerwiderstand einer Tür | Beispiel 2: Kostengruppe einer Wand |
    | --- | --- | --- |
    | Objekt | Tür, IfcDoor | Wand, IfcWall |
    | Property | Feuerwiderstandsklasse | DIN276_Kostengruppe |
    | Property Domain | bSDD oder definiertes Property Set | projektspezifisch oder auf den bSDD verweisend |
    | Classification Domain | | DIN 276 |
    | Zulässige Werte | zum Beispiel EI30, EI60, EI90 | gültige Kostengruppen |
    | Prüfung | Ist das Attribut vorhanden? Ist der Wert zulässig? Gilt die Anforderung nur für bestimmte Türtypen? | Ist eine gültige Kostengruppe vorhanden? Ist die Zuordnung plausibel? |

    Quelle: BIM 1, Vorlesung 05, Folie 16.

??? punkt "Nicht jedes Ordnungssystem ist ein Data Dictionary."
    | Art | Aufgabe | Beispiel |
    | --- | --- | --- |
    | Data Dictionary | Definiert Begriffe, Klassen, Eigenschaften und Beziehungen. | bSDD |
    | Datenschema | Definiert die technische Struktur von Daten. | IFC |
    | Klassifikationssystem | Ordnet Objekte in eine Systematik ein. | DIN 276, DIN 277, Uniclass, OmniClass |
    | Merkmalserver | Definiert Eigenschaften und Merkmale für Bauteile. | ASI-Merkmalserver |
    | Produktdatenstandard | Beschreibt Produktklassen und technische Merkmale. | ETIM, eCl@ss |
    | Prüfspezifikation | Beschreibt maschinenlesbar, was geprüft werden soll. | IDS |

    Quelle: BIM 1, Vorlesung 05, Folie 17.

??? punkt "Bekannte Data Dictionaries und Klassifikationssysteme im Überblick."
    | System | Inhalt und Einsatz |
    | --- | --- |
    | bSDD | Semantisches Wörterbuch von buildingSMART. Eindeutige Definition und Referenzierung von Klassen und Eigenschaften. |
    | IFC Property Sets | Standardisierte Eigenschaften im IFC-Umfeld für den Austausch modellbasierter Informationen |
    | DIN 276 | Kostenklassifikation für Kostenstrukturierung und Kostenermittlung |
    | DIN 277 | Flächen- und Raumsystematik für Flächenermittlung und Raumstruktur |
    | Uniclass | Britisches Klassifikationssystem für Bauwerke, Elemente, Systeme, Produkte und Aktivitäten |
    | OmniClass | Nordamerikanisches Klassifikationssystem mit Tabellen für Bauinformationen, Produkte, Räume und Leistungen |
    | ETIM | Produktdatenmodell für TGA und Elektrotechnik |
    | eCl@ss | Branchenübergreifende Produkt- und Merkmalsklassifikation, häufig für Produktdaten und Beschaffung |

    Die Übersicht dient der Orientierung und nicht der Detailprüfung (BIM 1, Vorlesung 05, Folie 18).

??? punkt "Ein Objekt trägt mehrere Zuordnungen. Erst die richtige Kombination erfüllt die Anforderungen."
    Beispiel Tür (BIM 1, Vorlesung 05, Folie 19):

    | System | Aufgabe an der Tür |
    | --- | --- |
    | IFC | IfcDoor als technische Objektklasse im Austauschformat |
    | PredefinedType | Nähere Typisierung innerhalb des IFC-Schemas |
    | bSDD | Eindeutige semantische Definition von Klasse und Eigenschaften |
    | DIN 276 | Kostenzuordnung für Kostenplanung und Mengenermittlung |
    | Projektspezifische Klassifikation | Türtyp, Brandschutzanforderung, Ausführungsvariante |
    | IDS | Prüft, ob die geforderten Informationen vorhanden und korrekt sind. |

??? punkt "IDM, IDS, bSDD und IFC haben vier verschiedene Aufgaben in einem Informationsmanagement."
    Das IDM beantwortet, wer eine Information benötigt, wann, wofür, wer sie liefert und in welchem Prozessschritt sie verwendet wird. Die IDS beantwortet, welche Objekte betroffen sind, welche Eigenschaften vorhanden sein müssen, welche Werte und Klassifikationen zulässig sind und wie geprüft wird (BIM 1, Vorlesung 05, Folien 20 und 21).

    | Baustein | Aufgabe | Frage |
    | --- | --- | --- |
    | IDM | Beschreibt den fachlichen Informationsbedarf im Prozess. | Wer braucht welche Information wann und wofür? |
    | IDS | Beschreibt die maschinenlesbare Datenanforderung. | Was muss im Modell vorhanden sein? |
    | bSDD | Definiert die Bedeutung der verwendeten Begriffe. | Was bedeutet das Objekt oder Attribut eindeutig? |
    | IFC | Transportiert Modell- und Attributdaten. | In welcher Struktur werden die Daten ausgetauscht? |
    | Prüfsoftware | Kontrolliert die Einhaltung. | Sind die Anforderungen erfüllt? |

    Merksatz: Das IDM beschreibt den Prozess, der bSDD definiert die Sprache, die IDS formuliert die Prüfanforderung, IFC transportiert die Daten (BIM 1, Vorlesung 05, Folie 22).

??? punkt "In den Übungen nutzen Sie den bSDD zum Nachschlagen."
    Sie suchen auf der Website des bSDD nach einem Merkmal wie ThermalTransmittance. Sie lesen Definition, Einheit und Datentyp ab. Diese Angaben übernehmen Sie in Ihre Anforderung.

## 3 BCF: Befunde übergeben {data-zeit="70" data-art="Inhalt"}

??? punkt "BCF überträgt Abstimmungsthemen zwischen Programmen verschiedener Hersteller."
    BCF steht für BIM Collaboration Format. Ein BCF-Thema enthält kein Modell. Es verweist über die GlobalId auf die betroffenen Bauteile. Der Empfänger öffnet das Thema in seiner eigenen Software und springt zur gespeicherten Ansicht.

    ![Ein Lüftungskanal durchdringt eine Stütze. Ein BCF-Thema hält diese Stelle mit Ansicht und betroffenen Bauteilen fest.](bilder/12-kollision-kanal-stuetze.png)

??? punkt "Ein BCF-Thema besteht aus Beschreibung, Zuständigkeit und Ansicht."
    | Bestandteil | Inhalt | Beispiel |
    | --- | --- | --- |
    | Titel | Kurzbeschreibung | Tür T-1.04 ohne Brandschutzklasse |
    | Status | Bearbeitungsstand | offen, in Bearbeitung, erledigt |
    | Zuständig | verantwortliche Rolle | Objektplanung |
    | Kommentare | Verlauf der Abstimmung | „Klasse T30 ergänzt, bitte prüfen“ |
    | Ansicht | Kamera, Bauteilauswahl, Bildschirmfoto | Blick auf Tür T-1.04 |

??? punkt "BCF wird als Datei oder über eine Schnittstelle ausgetauscht."
    Die Datei hat die Endung .bcfzip und wird über die CDE weitergegeben. Die Schnittstelle BCF API verbindet Programme direkt, sodass Themen ohne Dateiversand in allen angebundenen Programmen erscheinen. Solibri und Dalux unterstützen BCF. Revit benötigt dafür eine Erweiterung. <span class="pruefen">BCF-Unterstützung der eingesetzten Revit-Version zu prüfen</span>

??? punkt praxis "Praxisproblem: Befunde gehen als E-Mail mit Bildschirmfoto an zwölf Empfänger."
    **Befund.** Nach drei Prüfrunden weiß niemand, welche Kollisionen erledigt sind. Der Tragwerksplaner sucht die Stelle im Modell anhand eines Bildschirmfotos. Zwei Befunde wurden doppelt bearbeitet, einer gar nicht.

    **Ursache.** Die E-Mail hat keinen Bauteilbezug, keinen Status und keine eindeutige Zuständigkeit. Der Verlauf verteilt sich auf persönliche Postfächer.

    **Abhilfe.** Der BAP legt fest, dass Befunde als BCF-Thema mit Zuständigkeit über die CDE ausgetauscht werden. In Dalux oder Solibri sieht jeder Beteiligte den Stand aller Themen.

## Übung 12: Prüfen und Befund übergeben {.uebung data-zeit="90" data-art="Übung" data-dauer="ca. 55 min, Einzelarbeit"}

Die Übung prüft die Lernziele 4.4 und 4.6. Sie verwenden die IFC-Datei aus Übung 11 und die IDS-Datei aus den Unterlagen dieser Seite.

??? punkt "Material: IDS-Datei und Werkzeuge"
    Für Teil b nutzen Sie Solibri Office mit Hochschullizenz. Steht Solibri Office nicht zur Verfügung, verwenden Sie einen kostenfreien IDS-Prüfer. <span class="pruefen">Hochschullizenz Solibri und Alternative zu prüfen</span> Für Teil d nutzen Sie den Dalux-Viewer oder Solibri Anywhere. <span class="pruefen">IDS-Datei mit einem Prüfprogramm zu validieren</span>

    Kern der Datei 12-aussenwand.ids:

        <ids:applicability minOccurs="1" maxOccurs="unbounded">
         <ids:entity>
         <ids:name><ids:simpleValue>IFCWALL</ids:simpleValue></ids:name>
        </ids:entity>
         <ids:property dataType="IFCBOOLEAN">
          <ids:propertySet>
           <ids:simpleValue>Pset_WallCommon</ids:simpleValue>
          </ids:propertySet>
          <ids:baseName>
           <ids:simpleValue>IsExternal</ids:simpleValue>
          </ids:baseName>
          <ids:value>
           <ids:simpleValue>TRUE</ids:simpleValue>
          </ids:value>
         </ids:property>
        </ids:applicability>
        <ids:requirements>
         <ids:property cardinality="required"
          dataType="IFCTHERMALTRANSMITTANCEMEASURE">
          <ids:propertySet>
           <ids:simpleValue>Pset_WallCommon</ids:simpleValue>
          </ids:propertySet>
          <ids:baseName>
           <ids:simpleValue>ThermalTransmittance</ids:simpleValue>
          </ids:baseName>
          <ids:value>
           <xs:restriction base="xs:double">
            <xs:maxInclusive value="0.28"/>
           </xs:restriction>
          </ids:value>
         </ids:property>
        </ids:requirements>

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Formulieren Sie die Anforderung aus der IDS-Datei als einen Satz für die AIA. | Ein Satz mit Bauteilklasse, Merkmal und Wertebereich |
| b | Prüfen Sie das Modell in Solibri Office gegen die IDS-Datei. | Anzahl geprüfter Wände und Anzahl der Befunde |
| c | Erstellen Sie zu einem Befund ein BCF-Thema mit Titel, Zuständigkeit und Ansicht. Exportieren Sie es als .bcfzip. | Eine BCF-Datei mit einem Thema |
| d | Öffnen Sie die BCF-Datei in einem zweiten Programm. Prüfen Sie, ob Ansicht und Bauteilauswahl erhalten sind. | Aussage „erhalten“ oder „nicht erhalten“ mit Bildschirmfoto |
| e | Schlagen Sie ThermalTransmittance im bSDD nach. Notieren Sie Einheit und Datentyp. | Einheit und Datentyp |

??? punkt loesung "Musterlösung"
    **Teil a.** „Alle Außenwände (IfcWall mit IsExternal = wahr) tragen das Merkmal ThermalTransmittance in der Gruppe Pset_WallCommon mit einem Wert von höchstens 0,28 W/(m²K).“ Ein vollständiger Satz in der AIA nennt zusätzlich den Meilenstein, zum Beispiel „ab Ende Leistungsphase 3“.

    **Teil b.** Die Zahlen hängen vom Modell ab. Im Revit-Beispielprojekt wird der U-Wert in der Regel nicht als ThermalTransmittance exportiert. Erwartet wird deshalb, dass alle geprüften Außenwände als Befund erscheinen. Wird keine Wand geprüft, fehlt das Merkmal IsExternal. Auch das ist ein Befund.

    **Teil c.** Erwartetes Thema: Titel „Außenwände ohne U-Wert“, Zuständigkeit Objektplanung, Status offen, Ansicht mit ausgewählten Außenwänden. Die Datei hat die Endung .bcfzip.

    **Teil d.** In einem Programm mit BCF-Unterstützung bleiben Ansicht und Auswahl erhalten, weil BCF auf die GlobalId verweist. Ist die Auswahl leer, hat sich die GlobalId geändert oder das zweite Programm verwendet eine andere Modellfassung.

    **Teil e.** Die Einheit ist W/(m²K). Der Datentyp ist eine Gleitkommazahl (Real). <span class="pruefen">Angaben im bSDD zu prüfen</span>

    **Bewertung.** Teil a ergibt 3 Punkte, je 1 Punkt für Bauteilklasse, Merkmal und Wertebereich. Teil b, c und d ergeben je 2 Punkte. Teil e ergibt 1 Punkt. Die Übung ist ab 6 von 10 Punkten bestanden.

    **Häufiger Fehler in Teil a.** Studierende formulieren „Außenwände haben einen guten U-Wert“. Der Satz nennt weder Merkmalgruppe noch Grenzwert und ist deshalb nicht prüfbar.
