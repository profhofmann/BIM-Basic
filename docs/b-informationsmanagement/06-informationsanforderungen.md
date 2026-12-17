---
title: Informationsanforderungen
teil: B
teil_titel: Ziele, Anwendungsfälle und Informationsmanagement
seite: 6
ue: 3
foundation: {termin: 1, praesenz: 45, selbststudium: 65, hinweis: "Übung 06 vollständig, Abschnitt Datenqualität und Klassifikation im Selbststudium"}
einleitung: >-
  Der Auftraggeber legt fest, welche Informationen er benötigt. ISO 19650 ordnet diese Anforderungen in einer Hierarchie
  von den Zielen der Organisation bis zum einzelnen Informationsaustausch. In Deutschland fasst der Auftraggeber sie in den
  Auftraggeber-Informationsanforderungen (AIA) zusammen.
lernziele:
  - lo: "3.1"
    text: begründen, warum der Auftraggeber seine Informationsanforderungen festlegen muss.
  - text: OIR, AIR, PIR und EIR unterscheiden und die AIA in diese Hierarchie einordnen.
  - text: die sieben Stufen der Datenqualität von Syntax bis fachlicher Nutzbarkeit erklären.
  - text: eine prüfbare Datenanforderung mit Klassifikation, Domain, Mindestfüllgrad und Prüfkriterium formulieren.
  - text: eine Anforderung der AIA einem Anwendungsfall zuordnen und als prüfbare Anforderung in Plannerly anlegen.
ablauf:
  - {start: 0, dauer: 5, titel: "Einstieg: Was soll geliefert werden?"}
  - {start: 5, dauer: 15, titel: "Warum der Auftraggeber Anforderungen festlegt"}
  - {start: 20, dauer: 15, titel: "Die Hierarchie der Informationsanforderungen"}
  - {start: 35, dauer: 10, titel: "AIA nach VDI 2552 Blatt 10"}
  - {start: 45, dauer: 30, titel: "Datenqualität und Klassifikation"}
  - {start: 75, dauer: 5, titel: "Praxisproblem: Anforderung ohne Prüfkriterium"}
  - {start: 80, dauer: 30, titel: "Übung 06", art: uebung}
  - {start: 110, dauer: 10, titel: "Quiz"}
unterlagen:
  - {titel: "Übungsblatt (PDF)", datei: "unterlagen/06-uebungsblatt.pdf"}
  - {titel: "Seite als PDF", datei: "unterlagen/06-seite.pdf"}
  - {titel: "Übungsmaterial", datei: "../material/index.html"}
quiz_zeit: 110
quiz:
  - lo: "3.1"
    frage: Welche Informationsanforderungen beschreiben, welche Informationen eine Organisation für ihre strategischen Ziele benötigt?
    antworten:
      - {text: "OIR", richtig: true, rueck: "Die Organisationsinformationsanforderungen stehen an der Spitze der Hierarchie."}
      - {text: "AIR", rueck: "Die AIR beziehen sich auf den Betrieb eines Assets."}
      - {text: "PIR", rueck: "Die PIR beziehen sich auf ein Projekt."}
      - {text: "EIR", rueck: "Die EIR beziehen sich auf einen einzelnen Auftrag und Informationsaustausch."}
  - lo: "3.1"
    frage: Welche Informationsanforderungen legen den Inhalt des Asset-Informationsmodells fest?
    antworten:
      - {text: "PIR", rueck: "Die PIR legen fest, was der Auftraggeber im Projekt für seine Entscheidungen benötigt."}
      - {text: "AIR", richtig: true, rueck: "Die AIR beschreiben die Informationen für den Betrieb und bestimmen damit das AIM."}
      - {text: "BAP", rueck: "Der BAP ist keine Anforderung des Auftraggebers, sondern die Antwort des Auftragnehmers."}
      - {text: "IDS", rueck: "Eine IDS kann Anforderungen maschinenlesbar abbilden, legt sie aber nicht fest."}
  - lo: "3.1"
    frage: Wer erstellt die AIA?
    antworten:
      - {text: "Der Auftraggeber, gegebenenfalls unterstützt durch ein BIM-Management", richtig: true, rueck: "Die AIA sind das Lastenheft des Auftraggebers."}
      - {text: "Die BIM-Gesamtkoordination des Auftragnehmers", rueck: "Die Gesamtkoordination führt den BAP."}
      - {text: "Der Softwarehersteller", rueck: "Software liefert höchstens Vorlagen."}
      - {text: "Die Bauaufsichtsbehörde", rueck: "Die Behörde stellt keine Informationsanforderungen im Sinne der ISO 19650."}
  - lo: "3.1"
    frage: Ein Auftraggeber fordert in den AIA „alle relevanten Informationen zu den Türen“. Welche Folge ist zu erwarten?
    antworten:
      - {text: "Die Auftragnehmer liefern genau die benötigten Informationen.", rueck: "„Relevant“ ist nicht bestimmt."}
      - {text: "Die Auftragnehmer können den Aufwand nicht kalkulieren, und die Lieferung lässt sich nicht prüfen.", richtig: true, rueck: "Eine Anforderung braucht Merkmale, Zeitpunkt und Prüfkriterium."}
      - {text: "Die Anforderung ist unwirksam.", rueck: "Die Anforderung ist Vertragsbestandteil, aber auslegungsbedürftig."}
      - {text: "Die AIA müssen ins Englische übersetzt werden.", rueck: "Die Sprache ist nicht das Problem."}
begriffe:
  - {begriff: "OIR", text: "Organizational Information Requirements, Organisationsinformationsanforderungen. Informationen, die eine Organisation für ihre strategischen Ziele benötigt."}
  - {begriff: "AIR", text: "Asset Information Requirements, Asset-Informationsanforderungen. Informationen für den Betrieb eines Assets. Sie bestimmen das AIM."}
  - {begriff: "PIR", text: "Project Information Requirements, Projektinformationsanforderungen. Informationen, die der Auftraggeber für Entscheidungen im Projekt benötigt."}
  - {begriff: "EIR", text: "Exchange Information Requirements, Austausch-Informationsanforderungen. Anforderungen an die Informationen eines einzelnen Auftrags."}
  - {begriff: "AIA", text: "Auftraggeber-Informationsanforderungen nach VDI 2552 Blatt 10. Lastenheft des Auftraggebers, entspricht weitgehend den EIR."}
quellen:
  - {text: "BIM 1, Vorlesung 05 Datenqualität, Klassifikation und prüfbare Informationsanforderungen (Folien 3 bis 11, 23, 24, 29, 32)"}
  - {text: "DIN EN ISO 19650-1:2019-08, Hierarchie der Informationsanforderungen und deutsche Benennungen", pruefen: "zu prüfen"}
  - {text: "VDI 2552 Blatt 10:2021-02 Auftraggeber-Informationsanforderungen (AIA) und BIM-Abwicklungspläne (BAP)", url: "https://vdi.de/richtlinien/details/vdi-2552-blatt-10-building-information-modeling-employers-information-requirements-eir-and-bim-execution-plan-bep"}
  - {text: "BIM für Bundesbauten: Arbeitshilfe Muster-AIA (Gliederung und Anwendungsfälle 000 bis 200), abgerufen am 10.12.2026", url: "https://fib-bund.de/Inhalt/Themen/BIM_fuer_Bundesbauten/BIM_AH_Muster-AIA.pdf"}
  - {text: "Plannerly Teaching Hub, Aufgabe „ISO 19650 Specialist“", url: "https://help.plannerly.com/en/article/teaching-hub", pruefen: "zu prüfen"}
  - {text: "Deck 035 Vertiefung ISO 19650 (Folien 12, 13) und Deck 060 AIA und BAP (Folien 8 bis 13)"}
---

## Einstieg: Was soll geliefert werden? {data-zeit="0" data-art="Einstieg"}

??? punkt "Ein Auftraggeber schreibt in den Vertrag: „Der Auftragnehmer liefert ein BIM-Modell.“"
    Das Architekturbüro liefert am Ende der Leistungsphase 3 ein Revit-Modell. Der Auftraggeber erwartet ein IFC-Modell mit Raumdaten für sein CAFM-System. Notieren Sie, welche Angaben im Vertrag gefehlt haben.

??? punkt "Es fehlten Zweck, Inhalt, Format, Zeitpunkt und Prüfkriterium."
    Ohne diese Angaben liefert jeder Auftragnehmer, was er für sinnvoll hält. Der Auftraggeber kann die Lieferung nicht zurückweisen, weil keine Anforderung verletzt ist. Diese Seite zeigt, wie der Auftraggeber seine Anforderungen von den Zielen bis zur einzelnen Lieferung ableitet.

## 1 Warum der Auftraggeber Anforderungen festlegt {data-zeit="5" data-art="Inhalt"}

??? punkt "Nur der Auftraggeber weiß, welche Informationen er für Entscheidungen und für den Betrieb benötigt."
    Ein Planungsbüro kennt die Prozesse des Gebäudemanagements nicht. Ein Landkreis, der ein CAFM-System betreibt, kennt die Merkmale, die er dort braucht. Legt der Auftraggeber diese Merkmale nicht fest, fehlen sie bei der Übergabe.

??? punkt "Mit festgelegten Anforderungen können die Auftragnehmer ihren Aufwand kalkulieren."
    VDI 2552 Blatt 10 verfolgt das Ziel, dass der Auftragnehmer den Aufwand für die geforderten Lieferungen kalkulieren kann (Deck 060). Ein Angebot auf „BIM-Modell“ ist ein geschätzter Preis für eine unbestimmte Leistung. Ein Angebot auf festgelegte Lieferungen lässt sich vergleichen.

??? punkt "Anforderungen sind die Grundlage jeder Prüfung."
    Eine Lieferung lässt sich nur gegen eine Anforderung prüfen. Fehlt die Anforderung, gibt es keinen Mangel. Die Prüfung von Modellen gegen Anforderungen behandeln die Seiten 08 und 12.

??? punkt "Voraussetzung ist eine BIM-Strategie des Auftraggebers."
    Deck 060, Folie 8: Eine BIM-Strategie des Auftraggebers ist zwingend erforderlich. Besteht nur der Wunsch „Wir würden jetzt gern auch mal BIM machen“, ist zuvor eine BIM-Strategie zu erarbeiten. Dazu gehören:

    - ein unternehmensspezifischer BIM-Implementierungsplan mit Roadmap,
    - realistische BIM-Ziele und wenige Anwendungsfälle für die Pilotphase,
    - in Folgeprojekten der Abgleich und die kontinuierliche Erweiterung von BIM-Zielen und Anwendungsfällen,
    - eine realistische Abstimmung mit dem Auftraggeber zu Planungszeiten, Honorierung und Erfüllung der BIM-Anforderungen,
    - der Abgleich der Meilensteine und regelmäßige Reviews im BIM-Kernteam,
    - die Dokumentation der gewonnenen Erkenntnisse und der Wissenstransfer in Folgeprojekte.

    Bei der Festlegung des Umfangs von AIA und BAP konzentriert sich der Auftraggeber zunächst auf Schwerpunkte, nach dem Grundsatz „start with low hanging fruits“ (Folie 14).

    Deck 060, Folie 6, ordnet die AIA der strategischen Leistungsphase 0 zu, also der Bedarfsplanung vor dem Projektbeginn. Dort wird festgelegt, was wann in welcher Detaillierung und in welchem Format geliefert werden soll. Die Bedarfsplanung wird als „methodische Ermittlung der Bedürfnisse von Bauherren und Nutzern, deren zielgerichtete Aufbereitung als Bedarf und dessen Umsetzung in bauliche Anforderungen“ verstanden und auf den gesamten Lebenszyklus ausgedehnt. Sie erfasst alle Rahmenbedingungen vor dem konkreten Projektbeginn.

    ![Der BIM-Referenzprozess ordnet AIA und BAP den Phasen des Projekts zu.](bilder/06-referenzprozess-stufenplan.jpg)

    Quelle: Stufenplan BIM, schematische Darstellung des BIM-Referenzprozesses, planen-bauen 4.0 GmbH.

??? punkt "Die AIA enthalten die Vorgaben des Auftraggebers an die BIM-Prozesse."
    Deck 060, Folie 9: In der Projektvorbereitung werden auf Basis des Nutzerbedarfs projektspezifische AIA entwickelt. Sie beschreiben die Vorgaben der Auftraggeberseite an die BIM-Prozesse. Die AIA enthalten zum Beispiel Vorgaben zum Koordinationsprozess, zum Informationsaustausch, zur Software, zu Kompetenz- und Schulungsanforderungen an die Projektbeteiligten, zu Rollen und Verantwortlichkeiten sowie zu Normen, Richtlinien und Standards. Die Projektsteuerung berücksichtigt die Anforderungen aus den AIA bei der Organisation des Projekts im Rahmen der Projektstrukturplanung.

    Achtung: Informationen und Daten werden nicht mehrfach in verschiedenen Dokumenten geführt, zum Beispiel zusätzlich im Projekthandbuch.

    Nach VDI 2552 Blatt 10 (Deck 060, Folie 13) beschreiben die AIA die Anforderungen des Auftraggebers an die Informationslieferungen des Auftragnehmers, mit denen die definierten BIM-Ziele und Anwendungsfälle erreicht werden. Die Informationen müssen zum festgelegten Zeitpunkt in der geforderten Qualität und Quantität zur gemeinschaftlichen Nutzung vorliegen.

## 2 Die Hierarchie der Informationsanforderungen {data-zeit="20" data-art="Inhalt"}

??? punkt "ISO 19650-1 unterscheidet vier Arten von Informationsanforderungen."
    ![Hierarchie der Informationsanforderungen nach ISO 19650-1](abb/06-anforderungen.svg){.abb .breit}

    | Kürzel | Englisch | Deutsch | Bezug |
    | --- | --- | --- | --- |
    | OIR | Organizational Information Requirements | Organisatorische Informationsanforderungen | Strategische Ziele der Organisation |
    | AIR | Asset Information Requirements | Asset-Informationsanforderungen | Betrieb eines Assets |
    | PIR | Project Information Requirements | Projekt-Informationsanforderungen | Entscheidungen im Projekt |
    | EIR | Exchange Information Requirements | Austausch-Informationsanforderungen | Einzelner Auftrag und Informationsaustausch |

    Die deutschen Benennungen folgen DIN EN ISO 19650-1:2019-08, Abschnitte 3.3.3 bis 3.3.6. Die Norm definiert eine Informationsanforderung als „Festlegung für was, wann, wie und für wen Informationen erstellt werden sollen“ (Abschnitt 3.3.2).

    BIM 1, Vorlesung 04, Folie 14, erläutert die Hierarchie mit Beispielen:

    | Ebene | Bedeutung | Beispiel |
    | --- | --- | --- |
    | OIR | Organisationsziele des Bauherrn | Kostensicherheit, Digitalisierung der Bewirtschaftung |
    | AIR | assetbezogene Anforderungen | Welche Daten werden für FM und CAFM dauerhaft gebraucht? |
    | PIR | projektbezogene Anforderungen | Mengenermittlung, Fachkoordination, Betriebsdokumentation |
    | EIR / AIA | Anforderungen an den Auftragnehmer | konkrete Lieferleistungen, LOIN, Formate, Termine; Vertragsbestandteil |

    Achtung: Die AIA sind nicht das AIM. Das AIM ist das Ergebnis nach der Übergabe. Die AIA sind auch nicht der BAP. Der BAP ist die Antwort des Auftragnehmers (Seite 07).

    Deck 035, Folie 13, ergänzt: Die EIR sind ein zentrales, vertragliches Dokument des Auftraggebers. Sie legen fest, welche Informationen, Datenmodelle und Standards die Projektbeteiligten während Planung, Bau und Betrieb liefern müssen. Die Kaskade von OIR über AIR und PIR bis EIR ist der rote Faden. Ohne sie werden AIA und BAP in der Praxis beliebig.

??? punkt "Die OIR stehen an der Spitze und speisen AIR und PIR."
    Ein Landkreis will seine Schulen über den Lebenszyklus wirtschaftlich betreiben. Daraus folgen AIR für den Betrieb jeder Schule. Für ein einzelnes Neubauprojekt folgen PIR, zum Beispiel die Kostenkontrolle zu jeder Leistungsphase.

??? punkt "Die AIR bestimmen das AIM, die EIR bestimmen die Lieferungen in das PIM."
    Die AIR legen fest, was im Asset-Informationsmodell stehen muss. Die EIR legen fest, was jeder Auftragnehmer zu welchem Zeitpunkt liefert. Die EIR enthalten deshalb Anteile aus AIR und PIR. Was der Betreiber benötigt, muss als Lieferung im Projekt gefordert werden.

??? punkt "Die Anforderungen entstehen aus den Anwendungsfällen von Seite 05."
    Der Anwendungsfall „Übergabe der Anlagendaten an das CAFM-System“ erzeugt AIR. Der Anwendungsfall „Kostenberechnung aus dem Modell“ erzeugt PIR. Beide werden in den EIR des jeweiligen Auftrags zu konkreten Lieferungen.

    BIM 1, Vorlesung 04, Folie 7, zeigt die Leitkette: AIA, BIM-Ziele, Anwendungsfälle, Prozess, Informationsanforderungen. Nach den Anwendungsfällen werden Prozesse beschrieben und definiert. Aus den Prozessen ergeben sich die Informationsanforderungen im Projekt. Die Kette stellt sicher, dass kein Element isoliert entsteht: Jede Informationsanforderung lässt sich auf einen Anwendungsfall zurückführen, jeder Anwendungsfall auf ein Ziel, jedes Ziel auf die AIA. Ohne diese Rückbindung entstehen beliebige Modellinhalte ohne Mehrwert (BIM 1, Vorlesung 04, Folie 5).

??? punkt "Ein Anwendungsfall beschreibt, wozu das Modell verwendet wird. Er ist kein Ziel, keine Softwarefunktion und kein Wunsch."
    BIM 1, Vorlesung 04, Folie 4: Ein BIM-Anwendungsfall beschreibt eine konkrete, abgegrenzte Aufgabe, für die BIM-Methoden und Modellinformationen gezielt eingesetzt werden. Er beantwortet die Frage: Wozu wird das Modell verwendet? Beispiele sind die Kollisionsprüfung zwischen Fachmodellen, die Mengenermittlung für die Kostenschätzung in Leistungsphase 3 und die Ableitung von Plänen aus dem Modell. Ein BIM-Anwendungsfall ist nicht ein BIM-Ziel, denn Ziele beschreiben ein angestrebtes Ergebnis und Anwendungsfälle den Weg dorthin. Er ist keine Softwarefunktion („wir nutzen Revit für …“) und kein allgemeiner Wunsch („bessere Qualität durch BIM“).

    | | BIM-Ziel | BIM-Anwendungsfall |
    | --- | --- | --- |
    | Fragestellung | Was wollen wir erreichen? | Womit erreichen wir es? |
    | Ebene | strategisch | operativ |
    | Beispiel | Kostensicherheit in Leistungsphase 2 bis 5 | AwF 100: Mengen- und Kostenermittlung |
    | Festgelegt in | AIA (Auftraggeber) | AIA und BAP |

    Das Ziel gibt die Richtung vor, der Anwendungsfall ist der konkrete Schritt zur Umsetzung. Ohne Ziel ist der Anwendungsfall beliebig, ohne Anwendungsfall bleibt das Ziel folgenlos (BIM 1, Vorlesung 04, Folie 5).

??? punkt "Aus jedem Anwendungsfall folgt eine Frage nach der benötigten Information."
    BIM 1, Vorlesung 04, Folie 8, übersetzt drei Anwendungsfälle der Muster-AIA in Fragen:

    | Anwendungsfall | Frage nach der Information |
    | --- | --- |
    | AwF 050 Koordination der Fachgewerke | Welche Geometrien je Fachmodell werden benötigt, damit Kollisionen erkannt werden können? |
    | AwF 100 Mengen- und Kostenermittlung | Welche Attribute an Wand, Decke und Stütze sind erforderlich für eine Kostenschätzung nach DIN 276 in Leistungsphase 3? |
    | AwF 200 Nutzung für den Betrieb | Welche Datensätze müssen übergeben werden, damit ein CAFM-System befüllt werden kann? |

    Zwischen Anwendungsfall und Informationsanforderung steht immer ein Prozess: wer macht was, wann, mit welchem Ergebnis. Ohne Prozess gibt es keine klare Verantwortung, und ohne klare Verantwortung keine prüfbaren Informationsanforderungen. Das Ergebnis eines Prozesses ist eine Information, zum Beispiel ein Modell, ein Bericht oder eine Tabelle. Dieses Ergebnis ist der Input für die Informationsanforderung (BIM 1, Vorlesung 04, Folie 9). Seite 05, Abschnitt 2a, beschreibt die Prozessmodellierung.

## 3 AIA nach VDI 2552 Blatt 10 {data-zeit="35" data-art="Inhalt"}

??? punkt "Die AIA sind das Lastenheft des Auftraggebers und werden Vertragsbestandteil."
    Die AIA enthalten Ziel-, Struktur- und Inhaltsvorgaben (Deck 060). Sie entsprechen in der Systematik der ISO 19650 weitgehend den EIR. Die AIA beschreiben, was geliefert wird. Wie das Projektteam liefert, beschreibt der BAP (Seite 07).

    ![Deckblatt der AIA-Vorlage der DEGES für die Objektplanung, Version 2.00.](bilder/06-aia-deges.png)

    Auch Auftraggeber der Infrastruktur veröffentlichen AIA-Vorlagen. Quelle: DEGES Deutsche Einheit Fernstraßenplanungs- und -bau GmbH, BIM-Auftraggeber-Informationsanforderungen (AIA) für Objektplanung, Version 2.00. <span class="pruefen">Jahr zu prüfen</span>

??? punkt "Eine vollständige Informationsanforderung hat sechs Merkmale."
    BIM 1, Vorlesung 04, Folie 12:

    | Merkmal | Frage |
    | --- | --- |
    | 1 Zweck | Wofür wird die Information gebraucht? Welche Entscheidung soll sie ermöglichen? |
    | 2 Empfänger | Wer nutzt sie? Wer trifft damit Entscheidungen: Auftraggeber, Planer, Prüfer, Betreiber? |
    | 3 Zeitpunkt | In welcher Leistungsphase wird sie benötigt? Zu welchem Meilenstein oder Data Drop? |
    | 4 Inhalt | Was genau muss bekannt sein? Welche Attribute, Geometrien, Dokumente? |
    | 5 Prüfbarkeit | Wie wird überprüft, ob die Anforderung erfüllt ist? Was ist das Abnahmekriterium? |
    | 6 Format | In welcher Form wird geliefert? IFC-Datei, BCF-Bericht, Tabelle, Dokument? |

    Formulieren Sie die Merkmale so präzise wie möglich (BIM 1, Vorlesung 04, Folie 13):

    | Merkmal | Unscharf formuliert | Präzise formuliert |
    | --- | --- | --- |
    | Inhalt | „Modell geliefert“ | „Wände mit den Attributen Nutzungszone und BGF, IFC-Klasse IfcWall“ |
    | Zeitpunkt | „Zu Planungsbeginn“ | „Data Drop D2, Ende Leistungsphase 3, spätestens 15 Tage vor dem Meilenstein“ |
    | Prüfbarkeit | „Qualität sicherstellen“ | „Kollisionsfreiheit vor Freigabe Leistungsphase 5, nachgewiesen per BCF-Report“ |

??? punkt "Die Muster-AIA des Bundes zeigt einen typischen Aufbau."
    | Kapitel | Inhalt |
    | --- | --- |
    | 2 | BIM-Ziele und Anwendungsfälle |
    | 3 | Bereitgestellte Grundlagen |
    | 4 | Digitale Liefergegenstände und Lieferzeitpunkte |
    | 5 | Organisation und Rollen |
    | 6 | Strategie der Zusammenarbeit mit CDE und BIM-Koordination |
    | 7 | Qualitätssicherung |
    | 8 | Modellstruktur und Modellinhalte mit Informationsbedarfstiefe, Koordinatensystem und Toleranzen |
    | 9 | Technologien, Datenschutz und Datensicherheit |

    Quelle: Arbeitshilfe Muster-AIA, BIM für Bundesbauten. Die Muster-AIA nummeriert 21 Anwendungsfälle von 000 bis 200, zum Beispiel 050 Koordination der Fachgewerke und 100 Mengen- und Kostenermittlung.

    ![Deckblatt der Arbeitshilfe Muster-AIA aus dem BIM-Handbuch für Bundesbauten.](bilder/06-muster-aia-bund.jpg)

    Quelle: BIM-Handbuch, Arbeitshilfe Muster-AIA, BIM für Bundesbauten, herausgegeben von Bundesministerien und Bundesbau. <span class="pruefen">Ausgabe und Jahr zu prüfen</span>

??? punkt "Eine gute AIA ist an fünf Kriterien zu erkennen."
    BIM 1, Vorlesung 04, Folien 15 und 16, untersucht die AIA eines Berufsschulzentrums als Fallbeispiel. Die AIA enthält BIM-Ziele in drei Phasen (Planung, Ausführung, Betrieb), Anwendungsfälle in den Stufen Basis und Erweitert mit AwF-Nummern, eine Rollenmatrix (Informationsmanagement, BIM-Management, BIM-Gesamtkoordination, BIM-Fachkoordination, BIM-Autor), eine LOIN-Tabelle mit Level 100 bis 500 als Anhang sowie CDE-Statuslogik, Data Drops und Lieferzeitpunkte. Kritisch fällt auf: Die Organisationsziele sind benannt, aber nicht alle prüfbar formuliert. Die Hierarchie von OIR über AIR zu PIR ist im Dokument nicht ausdrücklich sichtbar. Die Liste der Anwendungsfälle zeigt Breite, aber ohne vollständige Informationsanforderungen. Der LOIN steht im Anhang, die Rückbindung an die Anwendungsfälle ist offen.

    | Kriterium | Gutes Beispiel | Typisch schwach |
    | --- | --- | --- |
    | Phasenspezifische Ziele | getrennte Ziele für Planung, Ausführung und Betrieb | „BIM verbessert die Qualität“, ohne Phasenbezug und Messbarkeit |
    | Begründete Anwendungsfälle | AwF-Nummern mit Zuordnung zu Leistungsphasen | Liste „Kollisionsprüfung, Visualisierung“ ohne Begründung |
    | Verknüpfte Liefertermine | Data Drops mit Meilensteinen und Hol- oder Bringschuld | „Zu liefern in LP 3“, ohne konkreten Termin oder Übergabeprozess |
    | Rollen mit Aufgaben | jede Rolle mit Aufgabenprofil | „BIM-Manager verantwortlich“, ohne Abgrenzung zur Koordination |
    | LOIN je Anwendungsfall | LOIN-Tabelle je Anwendungsfall und Leistungsphase | generische LOD-Tabelle ohne Bezug zu Verwendungszwecken |

??? punkt "Fünf Fehler treten in AIA häufig auf."
    BIM 1, Vorlesung 04, Folie 17:

    - Anwendungsfälle ohne Bezug zu Zielen, zum Beispiel „AwF Visualisierung“ ohne definierten Empfänger oder Entscheidungszweck.
    - Informationsanforderungen ohne Prüfkriterium. Dann bleibt offen, wie das BIM-Management die Qualität abnehmen soll.
    - LOIN-Tabellen als Alibi-Anhang: ausgefüllt, aber nicht an Anwendungsfälle zurückgebunden.
    - Die AIA als einmaliges Dokument missverstanden, statt als Grundlage für einen BAP-Workshop und die Fortschreibung.
    - Verwechslung von AIA, AIM und BAP. Das sind drei verschiedene Dokumente mit verschiedener Funktion und Richtung.

??? punkt "Gute AIA lassen den Auftragnehmern Methodenfreiheit."
    Die AIA legen das Ergebnis fest, nicht das Werkzeug. „Alle digitalen Liefergegenstände sind in neutralen (nichtproprietären) Datenaustauschformaten zu übergeben“ ist eine Anforderung an das Ergebnis (Muster-AIA, Kapitel 4). Die Vorgabe einer bestimmten Modellierungssoftware schränkt den Wettbewerb ein.

??? punkt "In Plannerly wird eine Anforderung einmal angelegt und für Planung, Verantwortung und Prüfung genutzt."
    Das Modul Scope von Plannerly ordnet Bauteilen und Meilensteinen Anforderungen zu. Je Feld lassen sich Geometrie, Merkmale mit Prüfbedingung und Verantwortliche festlegen. Das Modul Verify prüft Modelle gegen diese Anforderungen. Plannerly ist proprietär. <span class="pruefen">Ob ein Export als IDS möglich ist, ist zu prüfen.</span>

??? punkt "Entscheidend ist nicht der Umfang einer Anforderung, sondern ihre Prüfbarkeit."
    BIM 1, Vorlesung 05, Folie 25, nennt das Ziel der Arbeit mit einem Werkzeug wie Plannerly. Ziel ist nicht, möglichst viele Texte einzugeben. Ziel ist:

    - einen BIM-Anwendungsfall in konkrete Informationsanforderungen zu überführen; aus dem Zweck werden Objekte, Eigenschaften, Klassifikationen und Prüfkriterien,
    - Datenanforderungen nachvollziehbar zu dokumentieren: Wer liefert was, wann und in welcher Qualität?
    - Anforderungen später prüfbar zu machen, über IDS, Modellchecker oder manuelle Qualitätssicherung.

    Folie 31 nennt sieben Kriterien, an denen eine dokumentierte Datenanforderung bewertet wird:

    | Kriterium | Prüffrage |
    | --- | --- |
    | Fachlicher Zweck | Ist klar beschrieben, wofür die Information benötigt wird? |
    | Objektbereich | Ist eindeutig definiert, für welche Objekte die Anforderung gilt? |
    | Klassifikation | Ist das Klassifikationssystem passend gewählt und korrekt beschrieben? |
    | Semantik | Sind Property und Property Domain nachvollziehbar festgelegt? |
    | Prüfbarkeit | Ist erkennbar, wie die Anforderung kontrolliert werden kann? |
    | Vollständigkeit | Ist der Mindestfüllgrad sinnvoll und überprüfbar formuliert? |
    | Begründung | Ist nachvollziehbar, warum die Information für den Anwendungsfall erforderlich ist? |

??? punkt "Sieben Merksätze fassen Datenqualität, Klassifikation und Anforderungen zusammen."
    BIM 1, Vorlesung 05, Folie 34:

    - Datenqualität: Gute BIM-Daten sind zweckbezogen, eindeutig und prüfbar.
    - Klassifikation: Klassifikation macht Objekte auswertbar.
    - bSDD: Der bSDD hilft, Begriffe und Eigenschaften eindeutig zu definieren.
    - IDM: Das IDM beschreibt den Informationsbedarf im Prozess.
    - IDS: Die IDS macht ausgewählte Anforderungen maschinenlesbar prüfbar.
    - IFC: IFC transportiert die Modell- und Attributdaten.
    - Plannerly: Plannerly unterstützt die strukturierte Erarbeitung und Dokumentation von Informationsanforderungen.

## 4 Datenqualität und Klassifikation {data-zeit="45" data-art="Inhalt"}

??? punkt "Vorhandene Daten sind nicht automatisch gute Daten."
    Ein Modell kann sich öffnen lassen und trotzdem unbrauchbar sein. Vier Mängel treten häufig auf (BIM 1, Vorlesung 05, Folie 3):

    | Mangel | Beispiel |
    | --- | --- |
    | Objekte sind falsch klassifiziert. | Eine Wand ist geometrisch sichtbar, lässt sich aber fachlich nicht als Wand, Innenwand oder Außenwand auswerten. |
    | Attribute fehlen oder heißen unterschiedlich. | „Kostengruppe“, „DIN276“, „KG“ und „Kosten-Code“ können dasselbe meinen. Für eine Maschine sind sie verschiedene Attribute. |
    | Beziehungen fehlen. | Ein Objekt ist vorhanden, aber keinem Geschoss, keinem Raum und keinem Bauteilsystem zugeordnet. |
    | Werte sind nicht prüfbar. | Ein Freitext wie „vermutlich Brandschutztür“ lässt sich nicht automatisch prüfen. |

??? punkt "Datenqualität ist zweckbezogen: Gefordert ist nicht möglichst viel, sondern Verwendbares."
    Daten sind hochwertig, wenn sie für den vereinbarten Anwendungsfall belastbar nutzbar sind. Dazu müssen vier Bedingungen erfüllt sein (BIM 1, Vorlesung 05, Folie 4):

    1. Die Information passt zum Zweck. Eine Visualisierung braucht andere Informationen als eine Kostenermittlung oder ein CAFM-System.
    2. Die Information ist verständlich. Objekt, Attribut und Wert lassen sich fachlich eindeutig interpretieren.
    3. Die Information ist prüfbar. Die Anforderung ist so formuliert, dass ein Mensch oder eine Software die Erfüllung kontrollieren kann.
    4. Die Information ist verlässlich. Sie wird vollständig, widerspruchsfrei und nachvollziehbar geliefert.

??? punkt "Qualität entsteht stufenweise, von technisch lesbar bis fachlich nutzbar."
    Die Pyramide der Qualitätskriterien ordnet sieben Stufen (BIM 1, Vorlesung 05, Folie 5). Jede Stufe setzt die darunterliegenden voraus.

    | Stufe | Prüffrage | Beispiel |
    | --- | --- | --- |
    | 1 Syntax | Kann die Datei technisch gelesen werden? | Die IFC-Datei lässt sich öffnen und ist nicht beschädigt. Eine lesbare Datei sagt noch nichts über fachliche Richtigkeit aus. |
    | 2 Schema | Entspricht die Information der geforderten Struktur? | Objekte liegen als IFC-Entitäten vor. Ein Merkmal steht im vereinbarten Property Set. Eine Zahl wird nicht als beliebiger Text geliefert. |
    | 3 Beziehungen | Sind die relevanten Relationen vorhanden? | Eine Tür gehört zu Wand, Raum, Geschoss und gegebenenfalls Brandabschnitt. Ohne Raum- oder Geschossbezug bleiben viele Filter und Prüfungen unvollständig. |
    | 4 Objektdefinition | Ist klar, was das Objekt fachlich ist? | Eine Wand ist als Wand modelliert und nicht als allgemeiner Volumenkörper. |
    | 5 Semantik | Ist die Bedeutung von Objekt, Attribut und Wert eindeutig? | FireRating, Feuerwiderstand und Brandschutzklasse meinen dasselbe. Ohne Definition ist nicht sicher, ob alle Beteiligten dasselbe meinen. |
    | 6 Klassifikation | Ist das Objekt einem Ordnungssystem zugeordnet? | Die Wand trägt eine Kostengruppe nach DIN 276. |
    | 7 Fachliche Nutzbarkeit | Kann die Information für den Anwendungsfall verwendet werden? | Die Mengen lassen sich für die Kostenermittlung auswerten. |

    Syntax und Schema sind die technische Grundlage. Sie sind notwendig, aber nicht ausreichend (BIM 1, Vorlesung 05, Folien 6 bis 8).

??? punkt "Klassifikation ordnet ein Objekt einem definierten Ordnungssystem zu."
    | Art | Beispiel |
    | --- | --- |
    | Kostenklassifikation | Zuordnung eines Bauteils zu einer Kostengruppe nach DIN 276 |
    | Raumklassifikation | Zuordnung von Räumen nach Nutzung oder Flächensystematik, zum Beispiel nach DIN 277 |
    | Bauteilklassifikation | Zuordnung als Wand, Tür, Fenster, Decke oder technisches System |
    | Produktklassifikation | Zuordnung technischer Produkte über Systeme wie ETIM oder eCl@ss |

    Klassifikation macht Objekte filterbar. Sie ermöglicht die Gliederung von Mengen und Kosten und automatisierte Prüfungen. Sie schafft Vergleichbarkeit über die Fachmodelle hinweg (BIM 1, Vorlesung 05, Folie 9).

??? punkt "Eine Klassifikationsanforderung wird mit Merkmal, Mindestfüllgrad und Folge eines Mangels formuliert."
    Beispiel aus BIM 1, Vorlesung 05, Folien 10 und 11, als Formulierung für die AIA:

    > Das Attribut „Kostengruppe nach DIN 276“ wird im Projekt als zentrales klassifizierendes Merkmal für die modellbasierte Mengenermittlung und Kostenstrukturierung verwendet. Es ist über alle beteiligten Fachmodelle hinweg einheitlich anzuwenden. Mindestens 90 % der mengenrelevanten Modellelemente müssen eine gültige Zuordnung zur Kostengruppe nach DIN 276 enthalten. Fehlende, ungültige oder uneinheitlich benannte Werte gelten als Datenmangel.

    Die Zuordnung lässt sich über die IFC-Entität und den PredefinedType plausibilisieren. Eine IfcWall mit passendem PredefinedType trägt eine Kostengruppe aus dem Bereich der Wände.

??? punkt "Eine prüfbare Datenanforderung besteht aus zehn Bestandteilen."
    | Bestandteil | Frage |
    | --- | --- |
    | Zweck | Wofür wird die Information benötigt? |
    | Objektbereich | Für welche Objekte gilt die Anforderung? |
    | IFC-Entität | Welche IFC-Klasse ist betroffen? |
    | Property | Welche Eigenschaft muss vorhanden sein? |
    | Property Domain | Wo ist die Bedeutung der Eigenschaft definiert? |
    | Classification Domain | Nach welchem Klassifikationssystem wird zugeordnet? |
    | Wertregel | Welche Werte sind erlaubt? |
    | Vollständigkeitsanforderung | Wie vollständig muss die Befüllung sein? |
    | Prüfmethode | Wie wird die Einhaltung kontrolliert? |
    | Verantwortlichkeit | Wer liefert und korrigiert die Information? |

    Quelle: BIM 1, Vorlesung 05, Folie 23. Property Domain und Classification Domain erläutert Seite 12.

??? punkt "Beispiel: Kostengruppe an Türen als vollständige Datenanforderung."
    | Bestandteil | Festlegung |
    | --- | --- |
    | Zweck | Türen sollen für Türlisten, Kostenstrukturierung und gegebenenfalls eine Brandschutzvorprüfung auswertbar sein. |
    | Objektbereich | Alle modellierten Türen im Architekturmodell |
    | IFC-Entität | IfcDoor |
    | Property | DIN276_Kostengruppe |
    | Property Domain | Projektspezifisches Property Set oder auf den bSDD verweisende Eigenschaft |
    | Classification Domain | DIN 276 |
    | Vollständigkeit | Mindestens 90 % aller Türen enthalten eine gültige Kostengruppe. |
    | Prüfkriterium | Fehlende, leere oder ungültige Werte gelten als Datenmangel. |
    | Plausibilisierung | IfcDoor und PredefinedType passen zur Objektdefinition. |
    | Akzeptanz | Das Modell wird angenommen, wenn der Mindestfüllgrad erreicht und die Werteliste eingehalten ist. |

    Quelle: BIM 1, Vorlesung 05, Folien 24 und 29.

??? punkt "Fünf typische Fehler machen eine Datenanforderung unprüfbar."
    | Fehler | Beispiel und Folge |
    | --- | --- |
    | Zu allgemein | „Alle Bauteile müssen korrekt modelliert sein.“ Objektbereich und Kriterien fehlen. |
    | Unklare Attribute | „Kosteninformation muss vorhanden sein.“ Attribut, Systematik und Werte bleiben offen. |
    | Keine Domain | Das Attribut ist benannt, aber nicht definiert. Seine Bedeutung bleibt mehrdeutig. |
    | Keine Klassifikationslogik | Werte werden eingetragen, aber keinem System zugeordnet. Eine einheitliche Auswertung ist nicht möglich. |
    | Keine Prüfkriterien | Es ist nicht festgelegt, wann eine Lieferung angenommen wird. Die Qualität bleibt subjektiv. |

    Quelle: BIM 1, Vorlesung 05, Folie 32.

## Beispiel aus der Baupraxis: Anforderung ohne Prüfkriterium {data-zeit="75" data-art="Beispiel"}

??? punkt praxis "Praxisproblem: Die AIA fordern „georeferenzierte Modelle“, und jede Fachplanung liefert in einer anderen Lage."
    **Befund.** Das Architekturmodell liegt im Projektbasispunkt, das Tragwerksmodell im Ursprung der Landeskoordinaten. Beide Fachplanungen verweisen auf die AIA und halten ihre Lieferung für richtig.

    **Ursache.** Die Anforderung nennt weder Koordinatensystem noch Bezugspunkt noch Toleranz. Ähnlich unbestimmt sind Sätze wie „Das Modell ist in angemessener Detaillierung zu liefern“ oder „Die Türen enthalten alle relevanten Merkmale“.

    **Abhilfe.** Die AIA nennen das Koordinatensystem, die Koordinaten des Projektbasispunkts und die Toleranz. Die Projektaufgabe in BIM 2 legt zum Beispiel EPSG:25832, die Koordinaten des Projektbasispunkts und 1 mm Toleranz fest.

??? punkt "Eine prüfbare Anforderung nennt Bauteil, Merkmal, Wertebereich und Zeitpunkt."
    „Ab Leistungsphase 5 trägt jede Tür (IfcDoor) das Merkmal FireRating mit einem der Werte T30, T90 oder leer.“ Diesen Satz kann eine Software prüfen, zum Beispiel Solibri mit einer IDS oder Plannerly im Modul Verify. Seite 12 behandelt die Prüfung mit IDS.

## Übung 06: Anforderungen ableiten und prüfbar formulieren {.uebung data-zeit="80" data-art="Übung" data-dauer="ca. 30 min, Partnerarbeit, Teil d am Rechner in Plannerly"}

Die Übung prüft Lernziel 3.1.

??? punkt "Material"
    Auszug aus den AIA eines Landkreises für den Neubau einer Grundschule:

    | Nr. | Anforderung |
    | --- | --- |
    | A1 | Die Fachmodelle ARC, TWP und TGA werden zu jedem Koordinationstermin in der CDE geteilt. Die BIM-Gesamtkoordination prüft die Modelle auf Kollisionen. |
    | A2 | Alle Räume tragen Raumnummer, Raumname, Nutzungsart nach DIN 277 und Bodenbelag. |
    | A3 | Die Modelle sind in angemessener Detaillierung zu liefern. |
    | A4 | Bauteile der Kostengruppen 330 bis 360 tragen die Kostengruppe nach DIN 276 als Merkmal. |
    | A5 | Wartungspflichtige Anlagen tragen Hersteller, Typ und Wartungsintervall in Monaten. |
    | A6 | Die Planung erfolgt in Revit 2025. |

    Die Anwendungsfälle des Projekts sind Kollisionsprüfung, Kostenberechnung aus dem Modell und Übergabe an das CAFM-System.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Ordnen Sie den Anforderungen A1, A2, A4 und A5 je einen Anwendungsfall zu. | Vier Zuordnungen |
| b | Ordnen Sie A2 und A5 der Art PIR oder AIR zu. Begründen Sie jede Zuordnung in einem Satz. | Zwei Zuordnungen mit Begründung |
| c | Beurteilen Sie A3 und A6. Formulieren Sie A3 so um, dass die Anforderung prüfbar ist. | Zwei Beurteilungen und ein Satz für A3 |
| d | Legen Sie in Plannerly im Modul Scope die Anforderung A5 für das Bauteil Lüftungsgerät zum Meilenstein Übergabe an. Hinterlegen Sie für das Wartungsintervall eine Prüfbedingung. | Bildschirmfoto der Scope-Zeile mit drei Merkmalen und Prüfbedingung |

Annahme für Teil d: Jede Person arbeitet mit einem kostenfreien Plannerly-Konto. Die Lehrperson stellt eine Projektvorlage bereit ([Übungsmaterial](../material/index.md)). Ohne Zugang bearbeiten Sie Teil d als Tabelle mit den Spalten Bauteil, Meilenstein, Merkmal, Prüfbedingung, Verantwortlich.

??? punkt loesung "Musterlösung"
    **Teil a**

    | Nr. | Anwendungsfall |
    | --- | --- |
    | A1 | Kollisionsprüfung |
    | A2 | Übergabe an das CAFM-System |
    | A4 | Kostenberechnung aus dem Modell |
    | A5 | Übergabe an das CAFM-System |

    A2 ist auch für die Kostenberechnung (Flächen nach DIN 277) richtig, wenn die Begründung das nennt.

    **Teil b**

    - A2: AIR. Raumnummer, Nutzungsart und Bodenbelag benötigt das Gebäudemanagement für Flächenverwaltung und Reinigung im Betrieb.
    - A5: AIR. Hersteller, Typ und Wartungsintervall benötigt der Betreiber für die Wartungsplanung.

    Wird A2 als PIR eingeordnet mit der Begründung „Flächennachweis in der Planung“, ist die Antwort ebenfalls richtig.

    **Teil c**

    - A3 ist nicht prüfbar, weil „angemessen“ nicht bestimmt ist.
    - A6 schreibt eine Software vor und verletzt die Methodenfreiheit. Die Anforderung betrifft das Werkzeug, nicht das Ergebnis.
    - Umformulierung A3, Beispiel: „Die Fachmodelle werden zum Ende der Leistungsphase 3 mit der Informationsbedarfstiefe nach Anhang LOIN, Spalte LPH 3, geliefert.“

    **Teil d**

    Die Scope-Zeile enthält das Bauteil Lüftungsgerät, den Meilenstein Übergabe und die Merkmale Hersteller (Text), Typ (Text) und Wartungsintervall (Zahl). Die Prüfbedingung für das Wartungsintervall lautet zum Beispiel „Number between 1 and 24“. Als Verantwortliche ist die ausführende TGA-Firma eingetragen.

    **Bewertung**

    | Teil | Punkte | Kriterium |
    | --- | --- | --- |
    | a | 4 | Je Zuordnung 1 Punkt |
    | b | 2 | Je Zuordnung mit Begründung 1 Punkt |
    | c | 4 | Je Beurteilung 1 Punkt, Umformulierung 2 Punkte |
    | d | 4 | 1 Punkt Bauteil und Meilenstein, 2 Punkte drei Merkmale, 1 Punkt Prüfbedingung |
    | Summe | 14 | Bestanden ab 8 Punkten |

    Häufiger Fehler in Teil c: Studierende halten A6 für sinnvoll, weil alle Büros Revit nutzen. Die Festlegung gehört höchstens als Vereinbarung in den BAP, nicht als Anforderung in die AIA.
