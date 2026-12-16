---
title: CDE, Informationsaustausch und Informationssicherheit
teil: B
teil_titel: Ziele, Anwendungsfälle und Informationsmanagement
seite: 8
ue: 3
foundation: {termin: 2, praesenz: 70, selbststudium: 65, hinweis: "Übung 08 in Dalux vollständig, Informationssicherheit als Lektüre"}
einleitung: >-
  Die gemeinsame Datenumgebung (CDE) ist die vereinbarte Quelle für alle Informationscontainer eines Projekts. Über Status,
  Revision und Freigabe regelt sie, welcher Stand gilt. Diese Seite zeigt den Statusablauf nach ISO 19650, die Prüfung vor
  dem Statuswechsel und den Umgang mit schutzbedürftigen Informationen. Die Übung findet in Dalux statt.
lernziele:
  - lo: "3.3"
    text: begründen, warum Informationen in einem Projekt konsistent und über einen vereinbarten Ablauf ausgetauscht werden.
  - lo: "3.4"
    text: Kernelemente und Vorteile einer CDE benennen und einen Statusablauf in Dalux anwenden.
  - lo: "5.5"
    text: beschreiben, wie Anforderungen an die Informationssicherheit das Informationsmanagement beeinflussen.
ablauf:
  - {start: 0, dauer: 5, titel: "Einstieg: Das Modell kam per Mail"}
  - {start: 5, dauer: 20, titel: "Die gemeinsame Datenumgebung"}
  - {start: 25, dauer: 20, titel: "Status, Revision und Freigabe"}
  - {start: 45, dauer: 10, titel: "Prüfung vor dem Statuswechsel"}
  - {start: 55, dauer: 15, titel: "Informationssicherheit"}
  - {start: 70, dauer: 10, titel: "Praxisproblem: Das Modell in falscher Lage"}
  - {start: 80, dauer: 45, titel: "Übung 08", art: uebung}
  - {start: 125, dauer: 10, titel: "Quiz"}
unterlagen:
  - {titel: "Übungsblatt (PDF)", datei: "unterlagen/08-uebungsblatt.pdf"}
  - {titel: "Seite als PDF", datei: "unterlagen/08-seite.pdf"}
  - {titel: "Übungsmaterial", datei: "../material/index.html"}
quiz_zeit: 125
quiz:
  - lo: "3.4"
    frage: In welchem Bereich der CDE arbeitet eine Fachplanung an ihrem Modell, bevor andere es sehen?
    antworten:
      - {text: "In Bearbeitung (WIP)", richtig: true, rueck: "Der Bereich ist nur für das eigene Teilteam sichtbar."}
      - {text: "Geteilt (Shared)", rueck: "Geteilte Container sehen die anderen Teilteams."}
      - {text: "Veröffentlicht (Published)", rueck: "Veröffentlichte Container sind für die Verwendung freigegeben."}
      - {text: "Archiviert", rueck: "Das Archiv enthält abgeschlossene Stände."}
  - lo: "3.4"
    frage: Welche Angabe gehört zu den Metadaten eines Informationscontainers in der CDE?
    antworten:
      - {text: "Status", richtig: true, rueck: "Status, Revision und Freigabe sind typische Metadaten."}
      - {text: "Bildschirmauflösung des Verfassers", rueck: "Das ist keine Projektinformation."}
      - {text: "Lizenzschlüssel der Software", rueck: "Lizenzen gehören nicht in die CDE."}
      - {text: "Privatadresse der Projektleitung", rueck: "Personenbezogene Daten gehören nicht zu den Metadaten eines Containers."}
  - lo: "3.3"
    frage: Was bedeutet der Satz „Statuswechsel sind Entscheidungen, keine Dateibewegungen“?
    antworten:
      - {text: "Vor jedem Statuswechsel wird der Container geprüft, und eine berechtigte Rolle entscheidet.", richtig: true, rueck: "Der Status zeigt das Ergebnis einer Prüfung und einer Entscheidung."}
      - {text: "Dateien dürfen nicht verschoben werden.", rueck: "Der Satz betrifft die Bedeutung des Status."}
      - {text: "Die Software entscheidet über den Status.", rueck: "Software kann einen Ablauf abbilden, die Entscheidung trifft eine Rolle."}
      - {text: "Der Status ist nur für den Auftraggeber sichtbar.", rueck: "Der Status ist für alle Berechtigten sichtbar."}
  - lo: "5.5"
    frage: Welche Information ist nach ISO 19650-5 typischerweise schutzbedürftig?
    antworten:
      - {text: "Lage und Ausführung der Zugangskontrolle eines Rechenzentrums", richtig: true, rueck: "Die Veröffentlichung kann die Sicherheit des Bauwerks gefährden."}
      - {text: "Die Bruttogeschossfläche eines Wohnhauses", rueck: "Die Fläche ist in der Regel unkritisch."}
      - {text: "Die Farbe der Fassade", rueck: "Die Information ist öffentlich sichtbar."}
      - {text: "Das Datum des Richtfests", rueck: "Das Datum ist unkritisch."}
  - lo: "5.5"
    frage: Welcher Grundsatz gilt nach ISO 19650-5 für Sicherheitsmaßnahmen?
    antworten:
      - {text: "Alle Informationen werden maximal gesperrt.", rueck: "Maximale Sperrung behindert die Zusammenarbeit."}
      - {text: "Die Maßnahmen richten sich nach einer Risikobewertung und sind angemessen.", richtig: true, rueck: "Der Ansatz ist risikobasiert: angemessen, nicht maximal sperren."}
      - {text: "Sicherheit ist Aufgabe der IT-Abteilung und nicht des Projekts.", rueck: "Teil 5 weist Aufgaben auch den Projektbeteiligten zu."}
      - {text: "Sicherheitsmaßnahmen gelten erst im Betrieb.", rueck: "Teil 5 gilt über den gesamten Lebenszyklus."}
begriffe:
  - {begriff: "CDE", text: "Common Data Environment, gemeinsame Datenumgebung. Vereinbarte Quelle für die Informationen eines Projekts, mit der jeder Informationscontainer über einen festgelegten Ablauf gesammelt, verwaltet und verteilt wird."}
  - {begriff: "Status", text: "Metadatum, das angibt, wofür ein Informationscontainer verwendet werden darf: in Bearbeitung, geteilt, veröffentlicht oder archiviert."}
  - {begriff: "Revision", text: "Kennzeichnung eines Bearbeitungsstands eines Informationscontainers."}
  - {begriff: "Projektbasispunkt", text: "Vereinbarter Bezugspunkt aller Fachmodelle mit Lage- und Höhenkoordinaten."}
  - {begriff: "Schutzbedürftige Information", text: "Information, deren Verlust oder Veröffentlichung die Sicherheit eines Bauwerks, seiner Nutzer oder des Betriebs gefährdet (ISO 19650-5)."}
quellen:
  - {text: "DIN EN ISO 19650-1:2019-08, Abschnitt zur CDE und zum Statusablauf", pruefen: "zu prüfen"}
  - {text: "DIN EN ISO 19650-4:2023-06 Informationsaustausch, Kriterien für die Prüfung vor dem Statuswechsel", pruefen: "zu prüfen"}
  - {text: "DIN EN ISO 19650-5:2021-03 Sicherheitsbewusstes Informationsmanagement", pruefen: "zu prüfen"}
  - {text: "Dalux Support: How to set up File flows, abgerufen am 10.12.2026", url: "https://support.dalux.com/hc/en-us/articles/4633913437340-How-to-set-up-File-flows"}
  - {text: "Dalux Support: Status metadata for files, abgerufen am 10.12.2026", url: "https://support.dalux.com/hc/en-us/articles/8130293824028-Status-metadata-for-files"}
  - {text: "BIM 2: Dalux-Anleitung Einrichtung Lehrende -09.0- und Arbeitsanweisung Lageprüfung -03.0- (Fehlerbild „Gemeinsam genutzte Koordinaten“)"}
  - {text: "Deck 035 (Folien 20, 24, 25), Deck 020 (Folien 10 bis 13, 32), Deck 130 (Folien 24, 25)"}
  - {text: "BIM 2, Vorlesung 02 (Folien 21 bis 32: Informationscontainer, Benennung, Version, Revision, Status, Dalux, Kommunikationswege)"}
  - {text: "DIN EN ISO 19650-1:2019-08, Abschnitt 3.3.12 Informationscontainer"}
---

## Einstieg: Das Modell kam per Mail {data-zeit="0" data-art="Einstieg"}

??? punkt "Die TGA-Planung schickt ihr aktuelles Modell per E-Mail an die BIM-Gesamtkoordination, statt es in der CDE zu teilen."
    Die Mail enthält den Satz „Anbei der neue Stand, bitte gleich verwenden.“ Notieren Sie, welche Informationen über das Modell bei diesem Weg fehlen.

??? punkt "Bei einem Versand per Mail fehlen Status, Revision, Prüfung und Nachvollziehbarkeit."
    Niemand weiß, ob das Modell geprüft ist. Andere Fachplanungen erhalten den Stand nicht. Im Streitfall lässt sich nicht belegen, wann welcher Stand vorlag. In der Projektaufgabe von BIM 2 gilt deshalb die Regel: Was nicht in Dalux steht, ist nicht passiert.

## 1 Die gemeinsame Datenumgebung {data-zeit="5" data-art="Inhalt"}

??? punkt "Eine CDE ist die vereinbarte Quelle für alle Informationscontainer eines Projekts."
    Die CDE besteht aus einem Ablauf und einer technischen Lösung. Der Ablauf legt fest, wie Container gesammelt, geprüft, freigegeben und verteilt werden. Die technische Lösung ist eine Software wie Dalux, Autodesk Construction Cloud oder ein öffentliches Portal. Eine Dateiablage auf einem Server ohne Status und Freigabe ist keine CDE.

??? punkt "Die CDE ist zuverlässige und maßgebende Datenquelle für alle Beteiligten."
    Deck 020, Folie 32, definiert die CDE (Common Data Environment, Kollaborationsplattform) als gemeinsame zentrale Datenumgebung. Sie ist die zuverlässige und maßgebende Datenquelle für alle Beteiligten. Sie ist ein System zur Koordination, Sammlung und Bereitstellung von Daten sowie zu deren Organisation und Auswertung bis hin zur Archivierung.

    Deck 035, Folie 20, nennt das Kernprinzip nach ISO 19650-2 „Single Source of Truth“: Jede Disziplin erzeugt Information in eigener Verantwortung, aber nach gemeinsamen Regeln. Die CDE ist kein Ablageordner, sondern ein kontrolliertes System mit Status. Damit ist jederzeit nachvollziehbar, welche Information in Arbeit, geteilt, veröffentlicht oder archiviert ist. Das reduziert Fehlanwendungen und schafft Prüfbarkeit.

??? punkt "Dateiablage ist nicht gleich Datenraum."
    Deck 130, Folien 24 und 25: Beim Datenaustausch mit CDE werden die Daten zentral auf einem Server gehalten, und jede Software kann darauf zugreifen. Jede Disziplin arbeitet mit dem eigenen Werkzeug am selben Datenbestand. Die Lösung ist eine zentralisierte Datenhaltung.

    Deck 130, Folie 23, stellt unter dem Titel „Datenräume“ einen Zeitungsbeitrag vor: „Datenräume: Der Schlüssel zur industriellen KI“ aus der Frankfurter Allgemeinen Zeitung. <span class="pruefen">Erscheinungsdatum und Autoren des Beitrags am Original prüfen</span>

    Initiativen für offene und öffentliche CDE sind openCDE von buildingSMART, ARKO der Bayerischen Architektenkammer und die planen-bauen 4.0 GmbH. Als Zukunft nennt die Folie KI-Anwendungen, die über RAG (Retrieval-Augmented Generation) und MCP-Server (Model Context Protocol) auf die Daten zugreifen (Seite 13). <span class="pruefen">Folie schreibt „RAC“, vermutlich RAG gemeint</span>

??? punkt "Ein Informationscontainer ist in der Praxis im Prinzip eine Datei."
    DIN EN ISO 19650-1:2019-08, Abschnitt 3.3.12, definiert den Informationscontainer als „benannte persistente Zusammenstellung von Informationen, die innerhalb einer Datei, eines Systems oder einer Anwendungsspeicherhierarchie abrufbar sind“. BIM 2, Vorlesung 02, Folie 22, erläutert:

    - Strukturierte Container sind zum Beispiel ein Fachmodell (IFC), eine Tabelle oder eine BCF-Datei.
    - Unstrukturierte Container sind zum Beispiel ein Plan (PDF), ein Bericht, ein Protokoll oder ein Foto.
    - Eine E-Mail ist zunächst kein Container der CDE. Ihr Inhalt muss erst überführt werden.
    - PIM und AIM bestehen aus Informationscontainern.
    - Der Lieferplan plant Container: wer, was, bis wann.
    - Die CDE verwaltet Container mit Kennung, Status, Revision und Klassifikation.

??? punkt "Die CDE liefert eine einzige verbindliche Quelle für jeden Stand."
    Jeder Beteiligte findet den aktuellen, freigegebenen Stand an derselben Stelle. Ältere Stände bleiben nachvollziehbar. Entscheidungen werden mit dem Container dokumentiert, auf den sie sich beziehen.

??? punkt "Kernelemente einer CDE sind Bereiche, Metadaten, Rechte und Nachverfolgung."
    | Kernelement | Beispiel in Dalux |
    | --- | --- |
    | Bereiche je Status | Dateibereiche Files, Shared files, Published files |
    | Metadaten | Status, Revision, Verfasser, Datum |
    | Rechte | Lese- und Schreibrechte je Benutzergruppe und Ordner |
    | Freigabeablauf | File flows mit Prüf- und Freigabeschritten |
    | Nachverfolgung | Versionsverlauf, Kommentare und BCF-Themen am Modell |

    Der Dateibereich Shared files ist laut BIM-2-Anleitung nur in Dalux Box Pro verfügbar. Ohne Box Pro wird der Bereich über Ordner oder Status abgebildet.

??? punkt "Die CDE regelt auch unstrukturierte Informationen."
    Protokolle, Schriftverkehr und Fotos gehören ebenfalls in die CDE. Der BAP legt fest, welcher Kommunikationsweg für welche Information gilt. Modellbezogene Themen werden als BCF-Thema am Bauteil erfasst, vertragliche Themen schriftlich an den Auftraggeber.

    BIM 2, Vorlesung 02, Folie 31, prüft an fünf Anlässen, welcher Kanal gilt und wer die Information wohin überführt:

    - Der Bauherr entscheidet am Telefon, dass ein Raum entfällt.
    - Der Vermesser schickt ein Foto vom Bachufer über einen Messenger.
    - Die Brandschutzplanung schickt eine Stellungnahme als PDF per E-Mail.
    - Die Tragwerksplanung hat eine Rückfrage zu einem Bauteil im Modell.
    - Eine Lieferung verschiebt sich um eine Woche.

??? punkt "Unstrukturierte Information wird in vier Schritten überführt."
    BIM 2, Vorlesung 02, Folie 32. Auch Informationen außerhalb der CDE sind Projektinformationen.

    1. Erfassen: den Eingang dokumentieren, also wer, wann, was und über welchen Kanal.
    2. Prüfen: Herkunft, Stand und Aktualität, Zuständigkeit und Vertragsgrundlage.
    3. Überführen: als Container mit Status, als Issue, als Protokollpunkt oder in die Klärungsliste.
    4. Rückmelden: den Absender sachlich informieren und den Kanal für das nächste Mal klären.

    E-Mails lassen sich mit KI in Issues oder Klärungspunkte überführen. Das Ergebnis ist immer zu prüfen. Antworten an Projektbeteiligte bleiben sachlich und enthalten keine unbeabsichtigten Zusagen.

## 2 Status, Revision und Freigabe {data-zeit="25" data-art="Inhalt"}

??? punkt "ISO 19650 unterscheidet vier Status: in Bearbeitung, geteilt, veröffentlicht und archiviert."
    ![Statusablauf in der CDE nach ISO 19650](abb/08-statusablauf.svg){.abb .breit}

    | Status | Wer sieht den Container | Verwendung |
    | --- | --- | --- |
    | In Bearbeitung (WIP) | Nur das eigene Teilteam | Bearbeitung |
    | Geteilt (Shared) | Alle Teilteams | Koordination, nicht für die Ausführung |
    | Veröffentlicht (Published) | Alle Berechtigten | Verwendung, zum Beispiel für die Ausführung |
    | Archiviert | Alle Berechtigten, nur lesend | Nachweis abgeschlossener Stände |

??? punkt "Statuswechsel sind Entscheidungen, keine Dateibewegungen."
    Vor dem Wechsel von In Bearbeitung nach Geteilt prüft das Teilteam seinen Container. Vor dem Wechsel nach Veröffentlicht prüft und autorisiert die BIM-Gesamtkoordination. Der Auftraggeber nimmt veröffentlichte Lieferungen ab. Der Satz stammt aus Deck 035.

??? punkt "Die Revision kennzeichnet den Bearbeitungsstand."
    Eine neue Revision entsteht bei jeder Änderung eines geteilten oder veröffentlichten Containers. Häufig wird zwischen vorläufigen Revisionen (P01, P02) und Vertragsständen (C01) unterschieden <span class="pruefen">Kennzeichnung nach nationalem Anhang zu prüfen</span>. Revision und Status stehen als Metadaten am Container, nicht im Dateinamen.

??? punkt "Die Benennung nach ISO 19650 setzt sich aus Feldern zusammen, nicht aus Freitext."
    BIM 2, Vorlesung 02, Folie 23, zeigt eine beispielhafte Feldstruktur nach dem britischen Nationalen Anhang:

    | Feld | Frage | Beispiel |
    | --- | --- | --- |
    | Projekt | Welches Projekt? | PRJ |
    | Urheber | Welches Büro? | ABC |
    | Volumen / Bauwerk | Welcher Teil? | BG |
    | Ebene / Ort | Wo? | EG |
    | Typ | Was für eine Information? | M3 |
    | Disziplin | Welches Fach? | A |
    | Nummer | Welche? | 0001 |

    Ergebnis: `PRJ-ABC-BG-EG-M3-A-0001.ifc`. Prüffragen an jede Namenskonvention:

    - Ist jeder Container eindeutig, auch in drei Monaten und für Dritte?
    - Was ändert sich mit jeder neuen Fassung? Gehört das in den Namen oder in die Metadaten?
    - Passt die Konvention zu AIA, Projekthandbuch und zu dem, was die CDE technisch kann?

??? punkt "Im Namen steht, was sich über die Lebensdauer des Containers nicht ändert."
    BIM 2, Vorlesung 02, Folie 24, zeigt die Felder in größeren Projekten:

    | Situation | Lösung im Namen | Beispiel |
    | --- | --- | --- |
    | Mehrere Bauwerke | Feld Volumen / Bauwerk; ZZ für bauwerksübergreifend, XX für ohne Bezug | BG Betriebsgebäude, HA Halle, BR Brücke |
    | Bauabschnitte | eigenes Feld oder im Volumen kodiert, nur wenn der Abschnitt über die Laufzeit gleich bleibt | BA1, BA2 |
    | Geschosse, Orte | Feld Ebene / Ort; ZZ für mehrere Geschosse | UG, EG, 01, DA, ZZ |
    | Linienbauwerke | Ort über Strecke und Kilometrierung statt Geschoss | Strecke 3432, km 8570 |
    | Teilmodelle eines Fachs | Disziplin plus Nummernkreis oder Unterdisziplin | TGA: 0100 Lüftung, 0200 Heizung |
    | Leistungsphase | eher Metadatum als Namensteil, denn sie ändert sich, der Container bleibt | LPH 3 als Metadatum |

    Folie 25 zeigt als Praxisbeispiel die Dateinamenskonvention aus dem Musterdokument AIA der DB InfraGO AG (Geschäftsbereich Fahrweg, Version 6.0, Kapitel 4.4, Tabelle 4) mit elf Feldern: Projekt, Örtlichkeit 1, Örtlichkeit 2, Ersteller, Gewerk oder Fachmodell, Dokumentart, Leistungsphase, Zustand, Anlagenbetreiber, Freitext und laufende Nummer, zum Beispiel `ABS_3432_8570_AG_LST_2D_3_T_DBN_XYZ_001`. Die Versionsnummer erzeugt dort das System. Sie steht nicht im Dateinamen, ist aber in der CDE und beim Export als Eigenschaft der Datei erkennbar. Die laufende Nummer pflegt der Nutzer.

??? punkt "Version, Revision und Status bedeuten Unterschiedliches."
    BIM 2, Vorlesung 02, Folie 26:

    | Begriff | Bedeutung | Ausgelöst durch | Beispiel |
    | --- | --- | --- | --- |
    | Version | technische Speicherhistorie, jede Speicherung | das System | SharePoint 1.0, 2.0 … |
    | Revision | bewusst geteilter oder freigegebener Stand | Ersteller nach Prüfung | P01, P02 … (vorläufig), C01 … (vertraglich) |
    | Status / Eignung | wofür die Information verwendet werden darf | Prüfer oder Freigebender | zur Koordination, zur Information, freigegeben |

    Eine neue Version entsteht beim Speichern. Eine neue Revision entsteht durch eine Entscheidung.

??? punkt "Die Version gehört nur dort in den Dateinamen, wo kein System die Versionen führt."
    BIM 2, Vorlesung 02, Folie 27:

    | Ablage | Wer führt die Version? | Dateiname | Beispiel |
    | --- | --- | --- | --- |
    | Büroablage ohne Versionsverwaltung (Laufwerk, Dropbox) | der Nutzer | Version und Datum im Namen; neue Version ist neue Datei | `Raumbuch -03.0- 08.10.26 CH.xlsx` |
    | SharePoint oder OneDrive (Arbeitsstand im eigenen Büro) | das System (Versionsverlauf) | gleichbleibender Name als Kennung des Containers | `PRJ-ABC-BG-EG-M3-A-0001.ifc` |
    | CDE, zum Beispiel Dalux | das System; Revision und Status als Metadaten | gleichbleibender Name; gleicher Name im gleichen Ordner ergibt eine neue Version | `PRJ-ABC-BG-EG-M3-A-0001.ifc` |
    | Download, Sicherung, Übergabe | niemand, die Metadaten gehen verloren | Revision und Status beim Export ergänzen oder Metadatenliste mitliefern | `PRJ-ABC-BG-EG-M3-A-0001_P02_S1.ifc` mit `Metadaten.xlsx` |

??? punkt "In Dalux sind Ordner, Dateibereich und Metadaten drei unabhängige Merkmale einer Datei."
    BIM 2, Vorlesung 02, Folien 28 und 29:

    - Ordner: fachliche Gliederung nach Fach, Dokumentart oder Bauwerk. Frage: Was ist das, wohin gehört es?
    - Dateibereich: Files, Shared und Published. Frage: In welchem Freigabezustand? Der Wechsel erfolgt durch Freigabe, nicht durch Verschieben.
    - Metadaten: Status, Disziplin, Revision und weitere. Sie werden aus der Benennungsvorlage befüllt und sind filterbar und auswertbar.

    Beim Hochladen erzeugt ein gleicher Name im gleichen Ordner automatisch eine neue Version derselben Datei. Bei geändertem Namen entsteht eine neue Version nur durch manuelle Zuordnung. Je Ordner lässt sich eine Benennungsvorlage mit Feldern und Trennzeichen einstellen. Ist sie als Pflicht eingestellt, werden nicht konforme Dateien beim Hochladen abgewiesen. Der Download liefert nur die neueste Version, mit Ordnerstruktur und einer Excel-Liste der Metadaten. Ältere Versionen lassen sich einzeln über den Versionsverlauf oder mit Dalux Sync (Windows) sichern. Ob Revision oder Status in den Dateinamen übernommen werden, ist nicht dokumentiert und im Projekt zu testen.

??? punkt "In Dalux bilden File flows den Freigabeablauf ab."
    Ein File flow führt eine Datei in festgelegten Schritten zum Bereich Shared files oder Published files. Jeder Schritt hat eine freigebende Rolle und optional eine Frist. Einrichten können den Ablauf Projektadministratoren. Ein Status kann einen File flow auslösen oder als Ergebnis gesetzt werden (Dalux Support, abgerufen am 10.12.2026).

## 3 Prüfung vor dem Statuswechsel {data-zeit="45" data-art="Inhalt"}

??? punkt "ISO 19650-4 legt Kriterien fest, nach denen ein Container vor dem Teilen oder Veröffentlichen geprüft wird."
    Geprüft werden formale Merkmale wie Benennung, Metadaten und Format. Geprüft werden auch inhaltliche Merkmale wie Vollständigkeit gegenüber dem Lieferplan und Einhaltung der Anforderungen <span class="pruefen">Kriterienliste am Normtext zu prüfen</span>.

??? punkt "Die Eingangsprüfung der BIM-Gesamtkoordination folgt einer festen Reihenfolge."
    1. Benennung und Metadaten des Containers
    2. Format und Version, zum Beispiel IFC 4
    3. Lage im Projektbasispunkt
    4. Merkmale gegen die Anforderungen, zum Beispiel per IDS
    5. Kollisionen mit anderen Fachmodellen

    Die Lage wird vor allen inhaltlichen Prüfungen kontrolliert. Ein versetztes Modell erzeugt sonst falsche oder keine Kollisionen.

??? punkt "Ein Befund wird gemeldet und nicht von der Koordination selbst korrigiert."
    Die BIM-Gesamtkoordination meldet Abweichungen als BCF-Thema mit Soll, Ist, Verantwortlichem und Frist an die Fachplanung. Die Fachplanung korrigiert ihr Modell und teilt eine neue Revision. Die Koordination verschiebt keine Modelle.

## 4 Informationssicherheit {data-zeit="55" data-art="Inhalt"}

??? punkt "ISO 19650-5 behandelt Informationen, deren Veröffentlichung die Sicherheit eines Bauwerks oder seiner Nutzer gefährdet."
    Beispiele sind Lagepläne von Sicherheitseinrichtungen, Grundrisse von Justizvollzugsanstalten, Zugänge zu Rechenzentren und Leitungsführungen kritischer Infrastruktur. Auch Schulen, Krankenhäuser und Verwaltungsgebäude können schutzbedürftige Informationen enthalten.

??? punkt "Die Norm verlangt einen risikobasierten Ansatz: angemessen, nicht maximal sperren."
    Zu Beginn bewertet der Auftraggeber, ob das Projekt schutzbedürftige Informationen enthält. Danach legt er Maßnahmen fest, die zum Risiko passen. Eine vollständige Sperrung aller Informationen verhindert die Zusammenarbeit und ist nicht das Ziel.

??? punkt "Sicherheitsanforderungen wirken sich auf Rollen, Rechte und Lieferkette aus."
    | Maßnahme | Beispiel |
    | --- | --- |
    | Rechtekonzept | Nur die TGA-Planung und die Gesamtkoordination sehen den Ordner Sicherheitstechnik |
    | Klassifizierung | Container mit Kennzeichnung „vertraulich“ |
    | Lieferkette | Nachunternehmer unterschreiben Vertraulichkeitsvereinbarungen |
    | Übergabe | Schutzbedürftige Pläne werden nicht als offene IFC-Datei verschickt |

??? punkt "Informationssicherheit ist von Datenschutz zu unterscheiden."
    Datenschutz schützt personenbezogene Daten, zum Beispiel Namen und Kontaktdaten in Beteiligtenlisten. Informationssicherheit nach ISO 19650-5 schützt das Bauwerk und seine Nutzer. Beide Anforderungen gelten nebeneinander.

## Beispiel aus der Baupraxis: Das Modell in falscher Lage {data-zeit="70" data-art="Beispiel"}

??? punkt praxis "Praxisproblem: Das TGA-Modell erscheint im Koordinationsmodell nicht neben dem Architekturmodell."
    **Befund.** In Dalux lädt das Modell, ist in der Gesamtansicht aber nicht sichtbar. In Solibri zeigt der Dialog Modellpositionen weit voneinander entfernte Modelle. Die Kollisionsprüfung meldet keine Kollision. Das Ergebnis wirkt gut und ist falsch.

    **Ursache.** Die TGA-Planung hat aus Revit mit der Koordinatenbasis „Gemeinsam genutzte Koordinaten“ exportiert, vereinbart war der Projektbasispunkt. Das Modell liegt dadurch im Ursprung der Landeskoordinaten, rund 5.500 km vom Gebäude entfernt. Das Fehlerbild stammt aus der Arbeitsanweisung Lageprüfung in BIM 2.

    **Abhilfe.** Die Fachplanung exportiert mit der Koordinatenbasis „Projekt-Basispunkt“ und prüft die Lage vor dem Teilen. Die BIM-Gesamtkoordination prüft die Lage bei der Eingangsprüfung zuerst und meldet Abweichungen als BCF-Thema.

??? punkt "Ein Prüfkörper im Projektbasispunkt macht Lagefehler sofort sichtbar."
    Jede Fachplanung setzt einen Würfel von 1 m Kantenlänge an den vereinbarten Punkt. Liegen alle Würfel deckungsgleich, liegen die Modelle richtig. Die genaue Lage des Würfels legen AIA und BAP fest. Seite 11 behandelt Georeferenz und IFC-Export ausführlich.

??? punkt "Projektnullpunkt und Nordausrichtung werden mit dem Auftraggeber abgestimmt."
    Deck 020, Folie 38: Der Projektnullpunkt ist in Abstimmung mit dem Auftraggeber als Ursprung des Projektkoordinatensystems mit der Koordinate x = 0, y = 0, z = 0 vorzusehen. Die Folie empfiehlt einen Testwürfel. Alle zu liefernden Modelle enthalten den vorgegebenen Projektnullpunkt als Würfel mit 1,00 m Kantenlänge. Der Mittelpunkt des Würfels entspricht dem Projektnullpunkt. Die Modelle enthalten außerdem die vorgegebene Nordrichtung. Dem Würfel werden zur Georeferenzierung die Koordinaten als Objektinformation zugewiesen.

    Für Revit erklärt die Folie zwei Punkte. Der Vermessungspunkt entspricht der Position des Vermessungsgeräts. Solange die Büroklammer am Symbol sichtbar ist, ist der Punkt angeheftet und lässt sich nicht verschieben. Der Projekt-Basispunkt definiert den Basispunkt des Projekts. Er liegt idealerweise an einer Ecke des Gebäudes. Dort wird auch der Winkel gegen geografisch Nord festgelegt.

    Ergänzung: Die Übungsmodelle des Kurses legen den Würfel mit einer Ecke in den Nullpunkt. Beide Varianten funktionieren. Entscheidend ist, dass AIA und BAP genau eine Variante festlegen.

??? punkt "Der Fehler entsteht, wenn der BAP den Nullpunkt offenlässt."
    Steht im BAP „Nullpunkt wird mit dem Auftraggeber abgestimmt“, exportiert jede Fachplanung nach eigener Annahme. Der Lagefehler ist damit eine Folge des Bruchs zwischen AIA und BAP von Seite 07.

## Übung 08: Statusablauf in Dalux anwenden {.uebung data-zeit="80" data-art="Übung" data-dauer="ca. 45 min, Partnerarbeit am Rechner in Dalux"}

Die Übung prüft die Lernziele 3.3, 3.4 und 5.5.

??? punkt "Material"
    Die Lehrperson stellt je Gruppe ein Dalux-Projekt mit Administratorrechten bereit. Im Ordner Eingang liegen sechs Dateien:

    | Nr. | Datei | Revision | Beschreibung |
    | --- | --- | --- | --- |
    | 1 | GS-ARC-ZZ-ZZ-M3-A-0001.ifc | P03 | Architekturmodell, von der Architektur geprüft, zur Koordination bestimmt |
    | 2 | GS-TWP-ZZ-ZZ-M3-S-0001.ifc | P02 | Tragwerksmodell, in Bearbeitung, noch nicht geprüft |
    | 3 | GS-TGA-ZZ-ZZ-M3-M-0001.ifc | P04 | TGA-Modell, exportiert mit „Gemeinsam genutzte Koordinaten“ |
    | 4 | GS-KOO-ZZ-ZZ-MI-B-0002.pdf | C01 | Protokoll der 2. Koordinationsbesprechung, von allen bestätigt |
    | 5 | GS-ARC-ZZ-ZZ-M3-A-0001.ifc | P02 | Architekturmodell, durch P03 ersetzt |
    | 6 | GS-TGA-ZZ-ZZ-DR-E-0101.pdf | P01 | Plan der Einbruchmeldeanlage |

    Die Dateien liegen unter [Übungsmaterial](../material/index.md). Datei 3 stammt aus dem Ordner `fehlerbild-lage`.

    Ohne Zugang zu Dalux bearbeiten Sie die Teile a bis c auf Papier und Teil d anhand eines bereitgestellten Bildschirmfotos.

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Richten Sie in Dalux die Statuswerte In Bearbeitung, Geteilt, Veröffentlicht und Archiviert ein. Legen Sie eine Benutzergruppe Tragwerksplanung mit Leserecht auf geteilte Dateien an. | Bildschirmfoto Status-Setup und Gruppe |
| b | Ordnen Sie jeder der sechs Dateien den zutreffenden Status zu. Begründen Sie jede Zuordnung in einem Satz. | Statustabelle mit sechs Zeilen |
| c | Setzen Sie für Datei 1 den Status Geteilt und geben Sie die Datei über „Mehr“ für geteilte Dateien frei. | Datei 1 im Bereich Shared files |
| d | Öffnen Sie die Dateien 1 und 3 gemeinsam im Dalux-Viewer. Beschreiben Sie den Befund und formulieren Sie ihn als Meldung an die TGA-Planung mit Soll, Ist und Frist. | Befund in einem Satz und eine Meldung |
| e | Legen Sie für Datei 6 ein Zugriffsrecht fest. Begründen Sie die Festlegung mit ISO 19650-5. | Rechtefestlegung mit Begründung |

??? punkt loesung "Musterlösung"
    **Teil a**

    Status-Setup über Einstellung, Box, Funktionen hinzufügen, Status, danach Status-Setup. Gruppe über Benutzer, Gruppe hinzufügen. Bewertet wird, ob vier Statuswerte und die Gruppe mit dem Recht „Dateien lesen“ auf den Bereich Shared files sichtbar sind.

    **Teil b**

    | Nr. | Status | Begründung |
    | --- | --- | --- |
    | 1 | Geteilt | Das Modell ist vom Teilteam geprüft und für die Koordination bestimmt. |
    | 2 | In Bearbeitung | Das Modell ist ungeprüft und bleibt im eigenen Teilteam. |
    | 3 | In Bearbeitung | Das Modell erfüllt die Lageanforderung nicht und darf nicht geteilt werden. |
    | 4 | Veröffentlicht | Das Protokoll ist von allen bestätigt und gilt als verbindliche Grundlage. |
    | 5 | Archiviert | Der Stand ist durch Revision P03 ersetzt und dient nur noch als Nachweis. |
    | 6 | Geteilt mit eingeschränktem Zugriff | Der Plan ist schutzbedürftig und nur für berechtigte Rollen sichtbar. |

    Für Datei 3 ist auch „Zurückweisung an die TGA-Planung“ richtig, wenn die Begründung den Lagefehler nennt.

    **Teil c**

    Datei 1 trägt den Status Geteilt und liegt im Bereich Shared files. Ist ein File flow eingerichtet, durchläuft die Datei den Freigabeschritt.

    **Teil d**

    Befund: Das TGA-Modell liegt nicht im Projektbasispunkt, sondern weit außerhalb des Architekturmodells. Meldung, Beispiel: „Soll: TGA-Modell im Projektbasispunkt nach AIA-2, Export mit Koordinatenbasis Projekt-Basispunkt. Ist: Modell in Revision P04 liegt im Ursprung der Landeskoordinaten, vermutlich Export mit gemeinsam genutzten Koordinaten. Bitte korrigierte Revision bis Freitag, 12 Uhr, in der CDE teilen.“

    **Teil e**

    Lesezugriff nur für die Gruppen TGA-Planung und BIM-Gesamtkoordination, kein Download für andere Gruppen. Begründung: Der Plan der Einbruchmeldeanlage ist eine schutzbedürftige Information. ISO 19650-5 verlangt Maßnahmen, die dem Risiko angemessen sind.

    **Bewertung**

    | Teil | Punkte | Kriterium |
    | --- | --- | --- |
    | a | 2 | 1 Punkt Statuswerte, 1 Punkt Gruppe mit Recht |
    | b | 6 | Je Zeile mit Begründung 1 Punkt |
    | c | 1 | Datei im richtigen Bereich |
    | d | 4 | 1 Punkt Befund, je 1 Punkt Soll, Ist, Frist |
    | e | 2 | 1 Punkt Rechtefestlegung, 1 Punkt Begründung |
    | Summe | 15 | Bestanden ab 9 Punkten |

    Häufiger Fehler in Teil b: Studierende ordnen Datei 3 dem Status Geteilt zu, weil sie als aktueller Stand bezeichnet ist. Ein Modell mit Lagefehler besteht die Prüfung vor dem Statuswechsel nicht.
