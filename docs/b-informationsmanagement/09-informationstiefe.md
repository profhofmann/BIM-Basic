---
title: "Informationstiefe: LOIN, LOG, LOI und LOD"
teil: B
teil_titel: "Ziele, Anwendungsfälle und Informationsmanagement"
seite: 9
ue: 4
foundation: {termin: 2, praesenz: 60, selbststudium: 90, hinweis: "Übung 09 auf ca. 45 min gekürzt, Herleitung der Reifegrade im Selbststudium"}
einleitung: >-
  Ein Bauteil braucht im Vorentwurf andere Informationen als in der Ausführungsplanung.
  Diese Einheit zeigt, wie Sie die erforderliche Informationstiefe je Anwendungsziel, Meilenstein und Akteur festlegen.
  Sie lernen, warum eine einzelne LOD-Zahl dafür nicht ausreicht.
zeichnung: abb/09-log-stufen.svg
lernziele:
  - {lo: "3.1", text: "für ein Bauteil eine LOIN-Anforderung mit Anwendungsziel, Meilenstein, Akteuren und Objekt sowie Geometrie, Alphanumerik und Dokumentation formulieren."}
  - {lo: "1.4", text: "die Begriffe LOIN, LOG, LOI und LOD voneinander abgrenzen."}
  - {lo: "1.4", text: "die Detaillierungsstufe der Geometrie (LOG) eines Bauteils anhand seiner Beschreibung bestimmen."}
  - {lo: "3.1", text: "die Inhalte einer Modellierungsrichtlinie benennen."}
ablauf:
  - {start: 0, dauer: 10, titel: Einstieg}
  - {start: 10, dauer: 85, titel: Inhalt}
  - {start: 95, dauer: 50, titel: Übung 09, art: uebung}
  - {start: 145, dauer: 10, titel: Quiz}
quiz_zeit: 145
quiz:
  - frage: Müssen die Reifegrade für LoG und LoI eines Bauteils gleich sein?
    antworten:
      - {text: "Ja, LoG und LoI ergeben zusammen immer dieselbe Stufenzahl.", rueck: "Das gilt nur, wenn beide zu einem LOD zusammengefasst werden. Der Bedarf ist oft verschieden."}
      - {text: "Nein, der Bedarf an Geometrie und an Information ist oft verschieden und wird getrennt festgelegt.", richtig: true, rueck: "Swiss BIM verzichtet deshalb auf einen gemeinsamen LOD (Deck 050, Folie 17)."}
      - {text: "Nein, der LoI ist immer eine Stufe höher als der LoG.", rueck: "Eine solche Regel gibt es nicht."}
      - {text: "Ja, sonst lässt sich das Modell nicht als IFC exportieren.", rueck: "Der Export hängt nicht vom Reifegrad ab."}
  - lo: "1.4"
    frage: Welche Aussage beschreibt LOIN zutreffend?
    antworten:
      - {text: "LOIN legt fest, welche Informationen ein Akteur zu einem Meilenstein für ein Anwendungsziel benötigt.", richtig: true, rueck: "LOIN geht vom Bedarf aus und umfasst geometrische Informationen, alphanumerische Informationen und Dokumentation."}
      - {text: "LOIN ist eine Skala von 100 bis 500 für die Modellgenauigkeit.", rueck: "Stufen von 100 bis 500 stammen aus der LOD-Spezifikation des BIMForum und aus Praxisleitfäden. LOIN arbeitet ohne feste Stufen."}
      - {text: "LOIN beschreibt ausschließlich die geometrische Detaillierung eines Bauteils.", rueck: "Die Geometrie ist nur ein Teil. LOIN umfasst zusätzlich alphanumerische Informationen und Dokumentation."}
  - lo: "1.4"
    frage: Eine Außenwand ist als einschichtiger Körper mit endgültiger Dicke und Lage modelliert. Schichten und Anschlüsse fehlen. Welche Detaillierungsstufe der Geometrie trifft am ehesten zu?
    antworten:
      - {text: "LOG 100", rueck: "LOG 100 entspricht einem Volumen oder Symbol ohne festgelegte Abmessungen."}
      - {text: "LOG 300", richtig: true, rueck: "Größe, Lage und Form sind festgelegt. Der Schichtaufbau ist noch nicht modelliert."}
      - {text: "LOG 400", rueck: "LOG 400 setzt Informationen für Herstellung und Montage voraus, etwa Schichten und Anschlüsse."}
  - lo: "1.4"
    frage: Was unterscheidet LOI von LOG?
    antworten:
      - {text: "LOI beschreibt die alphanumerischen Informationen eines Bauteils, LOG die geometrische Darstellung.", richtig: true, rueck: "Eine Tür kann geometrisch einfach dargestellt sein und trotzdem Brandschutzklasse und Hersteller tragen."}
      - {text: "LOI ist eine andere Abkürzung für LOG.", rueck: "Beide Begriffe bezeichnen verschiedene Inhalte: Information und Geometrie."}
      - {text: "LOI gilt nur im Betrieb, LOG nur in der Planung.", rueck: "Beide Begriffe gelten in allen Phasen. Die Anforderungen ändern sich je Meilenstein."}
  - lo: "1.4"
    frage: Welche Rolle haben die Stufen 100 bis 500 für LOG und LOI innerhalb von LOIN?
    antworten:
      - {text: "Sie sind eine vereinfachende Hilfe, die den Zuwachs an Information im Projektverlauf zeigt.", richtig: true, rueck: "Die Ableitung des Informationsbedarfs aus den Anwendungsfällen bleibt die Grundlage der Vereinbarung."}
      - {text: "Sie ersetzen die Festlegung von Anwendungsziel, Meilenstein, Akteur und Objekt.", rueck: "Diese Bedingungen klärt Schritt 1. Eine Stufenzahl kann sie nicht ersetzen."}
      - {text: "Sie sind in DIN EN ISO 7817-1 verbindlich festgelegt.", rueck: "Die Norm arbeitet ohne Stufenzahlen. Die Stufen stammen aus Praxisleitfäden und aus der LOD-Spezifikation."}
  - lo: "3.1"
    frage: Warum reicht die Vorgabe „Modell in LOD 300“ in einer AIA nicht aus?
    antworten:
      - {text: "Die Vorgabe nennt weder Anwendungsziel noch Merkmale. Ein Bauteil benötigt für verschiedene Anwendungsfälle unterschiedliche Informationen.", richtig: true, rueck: "LOIN verlangt die Angabe je Anwendungsfall, Meilenstein und Bauteilklasse."}
      - {text: "LOD 300 ist in Deutschland nicht zulässig.", rueck: "Es gibt kein Verbot. Die Vorgabe ist nur zu ungenau, um prüfbar zu sein."}
      - {text: "LOD 300 ist für jede Leistungsphase zu hoch.", rueck: "Die Höhe der Stufe ist nicht das Problem. Es fehlt die Bindung an Anwendungsziel und Merkmale."}
  - lo: "3.1"
    frage: Welcher Inhalt gehört in eine Modellierungsrichtlinie?
    antworten:
      - {text: "Regeln zur Geschosszuordnung, zur Bauteilklasse und zur Benennung von Bauteilen.", richtig: true, rueck: "Die Modellierungsrichtlinie legt fest, wie modelliert wird, damit Auswertungen zuverlässig sind."}
      - {text: "Das Honorar der Fachplaner.", rueck: "Das Honorar regelt der Vertrag."}
      - {text: "Die BIM-Ziele des Auftraggebers.", rueck: "BIM-Ziele stehen in der AIA. Die Modellierungsrichtlinie setzt sie technisch um."}
begriffe:
  - {begriff: Reifegrad, text: "Stand, bis zu dem ein Bauteil geometrisch (LoG) und informativ (LoI) ausgearbeitet ist. In der Praxis auch Detaillierungsgrad."}
  - {begriff: LOIN, text: "Level of Information Need, deutsch Informationsbedarfstiefe. Nach DIN EN ISO 7817-1, 3.5, eine Vorgabe, die Umfang und Tiefe der Information definiert."}
  - {begriff: Anwendungsziel, text: "Zweck, für den eine Information bereitgestellt wird. Das Anwendungsziel entspricht dem Anwendungsfall nach Seite 05."}
  - {begriff: Gliederungsstruktur, text: "Aufteilung eines Projekts in Objekte, zum Beispiel in Bauteilklassen oder Räume. Sie legt fest, wofür eine LOIN-Angabe gilt."}
  - {begriff: LOD, text: "Level of Development. Stufenmodell des BIMForum von 100 bis 500, das Geometrie und Information zu einer Stufenzahl zusammenfasst."}
  - {begriff: LOG, text: "Level of Geometry. Praxisbezeichnung für die Geometrie-Komponente von LOIN, oft mit Detaillierungsstufen von 100 bis 500."}
  - {begriff: LOI, text: "Level of Information. Praxisbezeichnung für die Alphanumerik-Komponente von LOIN, also Merkmale mit Werten."}
  - {begriff: Modellierungsrichtlinie, text: "Projektdokument mit Regeln, wie Bauteile modelliert, benannt, klassifiziert und Geschossen zugeordnet werden."}
quellen:
  - {text: "Deck 050 Reife- (Detaillierungs-)grade (Folien 4 bis 17, 25 bis 27) und Deck 060 (Folie 3)"}
  - {text: "DIN EN ISO 7817-1:2024-11: Bauwerksinformationsmodellierung – Informationsbedarfstiefe – Teil 1: Konzepte und Grundsätze (ISO 7817-1:2024), ersetzt DIN EN 17412-1:2021-06. Genutzt: Einleitung, Abschnitte 3.5, 5, 6 und 7, Bilder 1 und 8 als eigene Nachzeichnung", url: "https://www.dinmedia.de/de/norm/din-en-iso-7817-1/382382712"}
  - {text: "DIN Media: DIN EN 17412-1:2021-06, zurückgezogen, ersetzt durch DIN EN ISO 7817-1:2024-11", url: "https://www.dinmedia.de/en/standard/din-en-17412-1/327868247"}
  - {text: "BIMForum: Level of Development Specification 2013 (Nachdruck, mit Entstehungsgeschichte ab AIA E202-2008)", url: "https://bimforum.org/wp-content/uploads/2022/06/BIMForum_LOD_2013_reprint.pdf"}
  - {text: "Bauen digital Schweiz / buildingSMART Switzerland: Level of Information Need – Grundlagen, Januar 2024 (Kapitel 7 bis 9 und 14; bezieht sich auf die Vorgängernorm SN EN 17412-1:2020)"}
  - {text: "Bauen digital Schweiz / buildingSMART Switzerland: Level of Information Need – Hochbau – Anwendung, Januar 2024 (Kapitel 5 bis 7, Elementkatalog Innenwand Ortbeton, Tabelle Architektur S. 43), Lizenz CC BY-NC-SA 4.0"}
  - {text: "BIMForum: Level of Development (LOD) Specification", url: "https://bimforum.org/resource/lod-level-of-development-lod-specification/", pruefen: "aktuelle Ausgabe zu prüfen"}
  - {text: "Deck 050 Detaillierungsgrade (Version 01.2, 24.01.2025)"}
  - {text: "BIM 2, Vorlesung 04 (Folien 12, 15, 16, 18, 23: Austauschanforderung, Skalen und ISO 7817, Verifizierung und Validierung)"}
  - {text: "Plannerly, Modul Scope", url: "https://plannerly.com/", pruefen: "Menübezeichnungen und kostenfreier Funktionsumfang zu prüfen"}
---

## Einstieg: Wie genau ist genau genug? {data-zeit="0" data-art="Einstieg"}

??? punkt "Ein Modell enthält die Informationen, die zu einem Zeitpunkt für einen Zweck nötig sind."
    Ein Wettbewerbsmodell zeigt eine Außenwand als einfachen Körper. Ein Ausführungsmodell zeigt dieselbe Wand mit Schichten und Anschlüssen. Beide Modelle sind für ihren Zweck richtig. Fehler entstehen, wenn ein Beteiligter vom Modell mehr erwartet, als vereinbart wurde.

??? punkt "Das Modell entsteht immer im Maßstab 1:1. An die Stelle des Maßstabs tritt die Detaillierung."
    Ein Modell enthält am Anfang keine Informationen, es ist ein „weißer Raum“. In der 2D-Planung bestimmte der Maßstab, wie viel ein Plan zeigt. Einen Maßstab für die Informationsdichte gibt es nach HOAI nicht. Er wurde mit dem geometrischen Maßstab verbunden und vom Planer selbst festgelegt oder vom Auftraggeber vorgegeben. Für die Detaillierung von Geometrie, Information und Koordination gibt es weltweit noch unterschiedliche Begriffe (Deck 050, Folie 4).

??? punkt "Ein Modell kann an verschiedenen Stellen verschieden weit ausgearbeitet sein."
    ![Bleistiftskizze eines Pferdes. Der Kopf rechts ist nur grob angedeutet und mit LOD 100 beschriftet, die Mitte mit LOD 200, der Hinterteil links ist fein ausgearbeitet und mit LOD 400 beschriftet.](bilder/09-lod-pferd.png "Verbreitete Skizze zum Level of Detail, Urheber unbekannt")

    Die Skizze zeigt ein Pferd, das von links nach rechts immer gröber gezeichnet ist. Der Hinterteil ist fein ausgearbeitet, der Kopf ist nur eine Strichfigur. Genau so sieht ein Modell im Projektverlauf aus. Die Bauteile, über die schon entschieden ist, sind detailliert. Die übrigen Bauteile sind noch Platzhalter. Das Bild ist trotzdem kein Fehler, solange alle Beteiligten wissen, welcher Teil wie weit ausgearbeitet ist. <span class="pruefen">Urheber der Skizze ermitteln</span>

??? punkt "Zu wenig Information verhindert eine Auswertung, zu viel Information kostet Planungszeit."
    Die Tragwerksplanung braucht in der Entwurfsplanung keine Türbeschläge. Wenn das Architekturbüro sie trotzdem modelliert, steigen Aufwand und Dateigröße. Fehlt dagegen die Angabe „tragend“ an einer Wand, kann die Tragwerksplanung das Modell nicht filtern.

??? punkt "Die Informationstiefe wird vor Planungsbeginn vereinbart."
    Die Vereinbarung steht in der AIA und wird im BAP konkretisiert. Seite 06 und Seite 07 behandeln diese Dokumente. Diese Seite beginnt mit dem Konzept der Informationsbedarfstiefe nach DIN EN ISO 7817-1. Danach ordnet sie die Bezeichnungen LOG, LOI und LOD ein, die Ihnen in AIA und BAP begegnen.

## 1 LOIN: Informationsbedarfstiefe nach DIN EN ISO 7817-1 {data-zeit="10" data-art="Inhalt"}

??? punkt "LOIN geht vom Bedarf aus und nicht von einer Stufe."
    LOIN steht für Level of Information Need, deutsch Informationsbedarfstiefe. Die Norm DIN EN ISO 7817-1:2024-11 beschreibt das Konzept und ersetzt DIN EN 17412-1:2021-06. Die Norm definiert die Informationsbedarfstiefe in Abschnitt 3.5 als Vorgabe, die Umfang und Tiefe der Information definiert. Ein erklärtes Ziel ist, die Bereitstellung von zu vielen Informationen zu verhindern. Die Antwort auf die Frage nach dem Bedarf ist eine Beschreibung von Inhalten und keine Stufenzahl.

??? punkt "Schritt 1 klärt vier Bedingungen: warum, wann, wer und was."
    ![Schema: Oben stehen die vier Bedingungen Anwendungsziel (warum), Meilenstein (wann), Akteure (wer) und Objekt (was). Ein Pfeil führt zur Informationsbedarfstiefe (wie) mit Geometrie, Alphanumerik und Dokumentation und ihren Aspekten.](abb/09-loin-bedingungen.svg "Eigene Darstellung nach DIN EN ISO 7817-1:2024-11, Bild 8 (Beziehungsdiagramm für die Informationsbedarfstiefe)"){.abb}

    Abschnitt 5 der Norm nennt vier Bedingungen, die Sie vor der Festlegung klären müssen. Das Anwendungsziel beantwortet die Frage nach dem Warum. Es entspricht dem Anwendungsfall nach Seite 05, zum Beispiel dem Brandschutznachweis. Der Meilenstein der Informationsbereitstellung beantwortet die Frage nach dem Wann, zum Beispiel das Ende der Leistungsphase 4. Die Akteure beantworten die Frage nach dem Wer. Gemeint sind der Informationsanbieter und der Informationsempfänger. Das Objekt beantwortet die Frage nach dem Was. Es stammt aus einer vereinbarten Gliederungsstruktur, zum Beispiel die Bauteilklasse Innentür.

    Die Norm stellt klar, dass die Bedingungen die Informationsbedarfstiefe beeinflussen, aber nicht zu ihr gehören. Die Publikation „Level of Information Need – Grundlagen“ nennt sie Voraussetzungen und fasst den Grundsatz in der Formel „so viel wie nötig und nicht so viel wie möglich“ zusammen.

??? punkt "Schritt 2 beschreibt den Informationsumfang mit Geometrie, Alphanumerik und Dokumentation."
    Abschnitt 6 der Norm beschreibt, wie die Information geliefert wird. Die Geometrie wird über fünf voneinander unabhängige Aspekte festgelegt. Die Alphanumerik wird über Identifikation und Informationsgehalt festgelegt. Die Dokumentation nennt einen Satz erforderlicher Dokumente. Trifft ein Aspekt nicht zu, kann die Angabe „nicht zutreffend“ lauten.

    | Komponente | Aspekt | Wertebereich oder Beispiel |
    | --- | --- | --- |
    | Geometrie | Detaillierung | vereinfacht bis detailliert |
    | Geometrie | Dimensionalität | 0D als Punkt, 1D als Linie, 2D als Fläche, 3D als Körper |
    | Geometrie | Lage | absolut zu einem Referenzpunkt oder relativ zu einem anderen Objekt |
    | Geometrie | Darstellung | symbolisch bis realistisch, z. B. Farbe je Brandabschnitt |
    | Geometrie | parametrisches Verhalten | vollständig, teilweise oder nicht verlangt |
    | Alphanumerik | Identifikation | Name, Typbezeichnung, Klassifizierung, Nummerierung |
    | Alphanumerik | Informationsgehalt | Liste der erforderlichen Merkmale, z. B. tragend oder nicht tragend |
    | Dokumentation | Satz Dokumente | z. B. Bericht, Wartungshandbuch, Prüfbescheinigung |

    ![Schema: Links der Kasten LOIN. Pfeile führen zu den Rahmenbedingungen Lieferzeitpunkt, Anwendungsfall, Lieferobjekt und Akteur. Rechts die Gliederung der LOIN in geometrische Informationen, alphanumerische Informationen und Dokumentation.](bilder/09-ah-komponenten.png "BIM für Bundesbauten, Arbeitshilfe LOIN-Konzept, Stand August 2022, Abbildung 3: Komponenten einer LOIN-Definition (nach DIN EN 17412-1)")

    Die Arbeitshilfe „LOIN-Konzept“ aus dem BIM-Handbuch des Bundes zeigt dieselbe Struktur als Schema. Sie nennt die Bedingungen Rahmenbedingungen: Lieferzeitpunkt, Anwendungsfall, Lieferobjekt und Akteur. Die Begriffe weichen leicht von der Norm ab, der Inhalt ist derselbe.

??? punkt "Die Detaillierung hängt vom Anwendungsziel ab und nicht nur vom Projektfortschritt."
    ![Vier Türen nebeneinander auf einem Pfeil von vereinfacht nach detailliert: A Öffnung in der Wand für die Tragwerksplanung, B Kasten für das Türblatt im Betrieb, C mit Schwelle und Bekleidung für die Kollisionsprüfung, D mit Drücker und Verglasung für die Visualisierung.](abb/09-tuer-detaillierung.svg "Eigene Darstellung nach DIN EN ISO 7817-1:2024-11, Bild 1 (Kontinuum der Detaillierung einer Tür)"){.abb}

    Die Norm zeigt die Detaillierung einer Tür als Kontinuum. Für die statische Berechnung genügt eine Öffnung in der Wand. Für die Kollisionsprüfung braucht die Tür Schwelle und Bekleidung. Am selben Meilenstein können deshalb für dasselbe Objekt verschiedene Detaillierungen nötig sein. Eine Stufenzahl, die mit dem Projektfortschritt steigt, bildet diesen Unterschied nicht ab.

    Über IFC lassen sich heute vor allem Detaillierung, Dimensionalität, Lage, Identifikation und Informationsgehalt übertragen. Das parametrische Verhalten geht beim Austausch weitgehend verloren. Seite 11 behandelt diese Grenze des Formats.

??? punkt "Aus einer LOIN-Angabe lässt sich eine prüfbare Anforderung ableiten."
    Die Tabelle verbindet beide Schritte in einer LOIN-Angabe für eine Innentür im Klassentrakt der Grundschule. Die Merkmale mit Wertebereich werden auf Seite 12 zu einer maschinenlesbaren Prüfregel im Format IDS. Abschnitt 7 der Norm nennt genau diesen Fall als Beispiel für die Verifizierung: das Vorhandensein der Feuerwiderstandsfähigkeit an jeder Brandschutztür. Eine reine Stufenzahl lässt sich dagegen nicht automatisch prüfen.

    | Angabe | Innentür im Brandabschnitt |
    | --- | --- |
    | Anwendungsziel | Brandschutznachweis |
    | Meilenstein | Ende Leistungsphase 4 |
    | Akteure | Objektplanung liefert, Brandschutzplanung empfängt |
    | Objekt | Bauteilklasse Innentür (IfcDoor) |
    | Geometrie | 3D, Lage absolut, Öffnungsmaß festgelegt, Darstellung vereinfacht |
    | Alphanumerik | Identifikation über Raumnummer und Türnummer, Merkmale FireRating (z. B. T30), SelfClosing und IsExternal aus Pset_DoorCommon |
    | Dokumentation | keine zu diesem Meilenstein |

??? punkt "Eine LOIN-Festlegung für ein Objekt lässt sich als Tabelle über die Meilensteine schreiben."
    BIM 2, Vorlesung 04, Folien 19 bis 22, zeigen das an einer Brandschutztür. Zuerst werden die vier Bedingungen geklärt: wozu, wann, wer und wofür. Sie werden berücksichtigt, aber nicht durch die Informationsbedarfstiefe selbst festgelegt. Dann folgen die drei Informationsarten. Die fünf Aspekte der Geometrie sind voneinander unabhängig.

    | Aspekt der Geometrie | Brandschutztür zum ersten Meilenstein | Durchbruchsanfrage zum ersten Meilenstein |
    | --- | --- | --- |
    | Detaillierung | Türblatt als vereinfachter Körper in der Wandöffnung, Zarge, Beschlag und Schließer nicht modelliert | Platzhalter als Quader oder Zylinder in der Bauteilachse, ohne Abzug am Bauteil |
    | Dimensionalität | 3D | 3D |
    | Lage | bezogen auf den Projektbasispunkt, Toleranz ± 0,05 m | relativ zum durchdrungenen Bauteil |

    Zur Alphanumerik gehören die Identifikation, zum Beispiel Türnummer, Typbezeichnung, Klassifizierung nach DIN 276 und eine über Versionen stabile GUID, und der Informationsgehalt, zum Beispiel Brandschutzanforderung, Feuerwiderstand nach DIN EN 13501-2 und Rauchschutz. Folie 22 fasst die Festlegung für die Tür über vier Zeitpunkte zusammen:

    | | erster Meilenstein | zweiter Meilenstein | Ausführungsplanung | Übergabe in den Betrieb |
    | --- | --- | --- | --- | --- |
    | Anwendungsziel | Prüfung der Merkmale, Koordination | Prüfung vollständig, Ziel 100 % | Ausschreibung, Werkplanung | Wartung und Betrieb |
    | Akteure | Objektplanung an BIM-Koordination | Objektplanung über BIM-Koordination an Bauherrin | Objektplanung, Ausführende | Ausführende an Bauherrin und Nutzer |
    | Geometrie | Türblatt als Körper in der Öffnung, 3D, absolut | zusätzlich Aufschlagrichtung | Zarge, Schwelle, Beschlagseite | wie ausgeführt |
    | Alphanumerik | Türnummer, Brandschutzanforderung, Feuerwiderstand, Rauchschutz | zusätzlich Barrierefreiheit | zusätzlich Produktdaten nach Vergabe | zusätzlich Betriebsdaten für das AIM |

??? punkt "Verifizierung fragt: Ist es da? Validierung fragt: Ist es brauchbar?"
    DIN EN ISO 7817-1, Abschnitt 7, macht die Informationsbedarfstiefe zum Maßstab der Prüfung. BIM 2, Vorlesung 04, Folie 23, stellt beide Prüfungen gegenüber:

    | Prüfung | Definition (Abschnitt) | Inhalt | Beispiel der Norm |
    | --- | --- | --- | --- |
    | Verifizierung | „Bestätigung durch Bereitstellung eines objektiven Nachweises, dass festgelegte Anforderungen erfüllt worden sind“ (3.6) | Vorhandensein von Objekten, alphanumerischen und geometrischen Informationen und Dokumentation | Ist die Feuerwiderstandsfähigkeit für jede Brandschutztür vorhanden? |
    | Validierung | Nachweis, dass die Anforderungen für einen spezifischen beabsichtigten Gebrauch erfüllt worden sind (3.7) | Verwendbarkeit der gelieferten Information für das Anwendungsziel | Ist der Wert der Feuerwiderstandsfähigkeit ein zeitbasierter Wert nach den nationalen Regeln? |

    Übertragen auf ein Modell: Die Verifizierung prüft, ob das Merkmal `Pset_DoorCommon.FireRating` bei jeder Tür mit Brandschutzanforderung vorhanden ist. Die Validierung prüft, ob der Wert der vereinbarten Notation folgt, zum Beispiel EI2 30-C5 nach DIN EN 13501-2, und nicht „T30“ oder „ja“. Die Norm verlangt eine eindeutige, widerspruchsfreie Festlegung, die manuelle und maschinenlesbare Prüfung ermöglicht. Daraus folgt die Prüfung mit IDS (Seite 12). <span class="pruefen">Wortlaut 3.7 am Normtext zu prüfen</span>

??? punkt "Die Normenreihe ISO 7817 hat drei Teile."
    BIM 2, Vorlesung 04, Folie 18:

    | Teil | Titel | Stand laut Folie | Inhalt |
    | --- | --- | --- | --- |
    | ISO 7817-1 | Konzepte und Grundsätze | DIN EN ISO 7817-1:2024-11 | Bedingungen, drei Informationsarten, Verifizierung und Validierung |
    | ISO/TS 7817-2 | Leitfaden für die Anwendung | Technische Spezifikation, 2026 | Anwendungshinweise, zum Beispiel die Werte 0D, 1D, 2D, 3D und NotRequired für die Dimensionalität |
    | ISO 7817-3 | Datenmodell und Schema | Entwurf E DIN EN ISO 7817-3:2026-03 | UML-Datenmodell und XML-Schema (XSD) für die maschinenlesbare Festlegung |

    Das Schema nach Teil 3 beschreibt die Anforderung formatneutral, also für IFC, CityGML oder andere Formate. Die IDS prüft dagegen ein IFC-Modell gegen Anforderungen. Sie ist eine mögliche Umsetzung einer LOIN-Festlegung. <span class="pruefen">Stand der Veröffentlichung von Teil 2 und 3 vor Verwendung prüfen</span>

??? punkt "Eine Austauschanforderung beschreibt den Inhalt einer Übergabe."
    BIM 2, Vorlesung 04, Folie 12: Die Austauschanforderung ist Teil des IDM (Information Delivery Manual) nach DIN EN ISO 29481-1. Sie ist für Menschen lesbar und Grundlage für LOIN und IDS. In der Prozesskarte (Seite 05) ist jede Übergabe ein Datenobjekt an einer Bahngrenze. Die Austauschanforderung beschreibt, was dieses Datenobjekt enthält. Sie beantwortet die Fragen: Wer liefert an wen? Zu welchem Zweck? Zu welchem Meilenstein? Welche Objekte mit welchen Informationen? In welchem Format? Wie wird geprüft? Sie ist fachsprachlich formuliert, zum Beispiel „Brandschutztür mit Feuerwiderstand“, und noch ohne IFC-Begriffe. Die Abbildung auf IFC ist der nächste Schritt (Seite 11).

??? punkt "Eine Austauschanforderung lässt sich als Tabelle mit festen Feldern schreiben."
    BIM 2, Vorlesung 04, Folie 13, zeigt ein Beispiel für Türen. Es führt eine Anforderung der AIA, den Informationslieferplan und ein BIM-Ziel zusammen.

    | Feld | Inhalt im Beispiel |
    | --- | --- |
    | Zweck | Anwendungsfall Planungsfreigabe mit Prüfung von Merkmalen der Türen. Ziel: Anteil der Brandschutztüren mit vollständigen Merkmalen = 100 % zum zweiten Meilenstein |
    | Sender und Empfänger | Objektplanung an BIM-Koordination, nach der Prüfung an die Bauherrin mit Status Veröffentlicht |
    | Meilenstein | erster Meilenstein: Türen mit Brandschutzmerkmalen und Räume; zweiter Meilenstein: Türen vollständig |
    | Objekte | alle Türen des Gebäudes einschließlich Tore |
    | Informationen ab dem ersten Meilenstein | Türnummer nach festem Schema, Brandschutzanforderung ja oder nein, Feuerwiderstand, Rauchschutz ja oder nein |
    | Informationen ab dem zweiten Meilenstein | Barrierefreiheit ja oder nein |
    | Format und Status | IFC4 Reference View, Benennung nach BAP, Status Veröffentlicht nach Prüfung |
    | Prüfung | Eingangsprüfung durch die BIM-Koordination, Prüfregeln maschinenlesbar als IDS, Befund als BCF |

    Die Austauschanforderung sagt noch nicht, wie detailliert die Tür geometrisch sein muss und wo im IFC-Modell die Türnummer steht. Dafür folgen LOIN und die Abbildung auf IFC (Seite 11). Die Notiz zur Folie weist auf eine Mehrdeutigkeit hin: Die Angabe „nach DIN 4102 bzw. DIN EN 13501-2“ lässt zwei Schreibweisen zu, T30 oder EI2 30. Eine prüfbare Anforderung legt eine Schreibweise fest.

??? punkt "DIN EN ISO 7817-1 hat sieben Abschnitte. Die Abschnitte 5 und 6 tragen den Inhalt."
    BIM 2, Vorlesung 04, Folie 17, ordnet die Abschnitte der Norm so ein:

    | Abschnitt | Inhalt | Bedeutung im Projekt |
    | --- | --- | --- |
    | 1 Anwendungsbereich | Konzepte und Grundsätze für die Festlegung der Informationsbedarfstiefe über den gesamten Lebenszyklus | gilt für Planung (PIM) und Betrieb (AIM) |
    | 2 Normative Verweisungen | ISO 29481-1 (IDM) und ISO 6707-1 (Vokabular) | Verbindung zur Austauschanforderung aus dem IDM |
    | 3 Begriffe | 15 Begriffe, unter anderem Informationscontainer, Meilenstein der Informationsbereitstellung, Informationsbedarfstiefe, Verifizierung, Validierung, Gliederungsstruktur, Objekt und Geometrie | gemeinsame Sprache für AIA, BAP und IDS |
    | 4 Allgemeines | Rahmen aus geometrischen Informationen, alphanumerischen Informationen und Dokumentation, menschen- und maschinenlesbar | Begründung, warum Anforderungen als IDS formuliert werden |
    | 5 Rahmen zur Festlegung | vier Bedingungen: Anwendungsziele, Meilensteine der Informationsbereitstellung, Akteure, Objekte in einer Gliederungsstruktur | Anwendungsfälle, Lieferplan, Rollen, Bauteile und Räume |
    | 6 Definition und Unterteilung | geometrische Informationen mit fünf Aspekten, alphanumerische Informationen mit Identifikation und Informationsgehalt, Dokumentation, Beziehungsdiagramm | Aufbau der LOIN-Tabelle im BAP |
    | 7 Verifizierung und Validierung | Prüfung des Vorhandenseins und der Brauchbarkeit | Verbindung zur Prüfung |

??? punkt "Von der Anforderung zur Prüfregel führen sechs Schritte."
    BIM 2, Vorlesung 04, Folie 29, beschreibt das Vorgehen als Arbeitsanweisung:

    1. Anforderung finden: AIA, Lieferplan, Klärungsliste und Entscheidungen des Auftraggebers. Die Quelle wird benannt.
    2. LOIN festlegen: Anwendungsziel, Meilenstein, Akteur und Objekt, dann Geometrie, Alphanumerik und Dokumentation.
    3. Ort im IFC-Modell wählen: Klasse, PredefinedType, Attribut oder Merkmal in einem Property Set. Ein Standard-Property-Set hat Vorrang vor einem eigenen.
    4. Datentyp und Wertebereich festlegen, zum Beispiel IfcLabel, IfcBoolean oder IfcPositiveLengthMeasure mit Muster oder Werteliste. Damit wird die Anforderung prüfbar.
    5. Mit dem Lieferanten vereinbaren: Export-Mapping der Autorensoftware und Eigenprüfung vor der Lieferung. Das Ergebnis ist eine Anlage des BAP.
    6. Prüfregel ableiten: je Zeile eine IDS-Spezifikation, eine Solibri-Regel oder ein Skript.

    Die Notiz zur Folie nennt Schritt 5 als den Schritt, der in der Praxis am häufigsten fehlt. Die Tabelle wird geschrieben, aber nie mit dem Fachplaner abgestimmt. Der Fachplaner liefert dann in einem eigenen Property Set.

## 2 Reifegrade: LOG, LOI und LOD in der Praxis {data-zeit="35" data-art="Inhalt"}

??? punkt "Der Reifegrad eines Bauteils beschreibt, wie weit es geometrisch und informativ ausgearbeitet ist."
    Ein BIM-Modell hat zu Beginn keine Informationen. Es ist ein „weißer Raum“. Im Modell arbeiten Sie immer im Maßstab 1:1, deshalb tritt an die Stelle des Maßstabs der Detaillierungsgrad. Einen Maßstab für die Informationsdichte gibt es nach HOAI nicht. Er wurde und wird noch immer mit dem geometrischen Maßstab verbunden. Jeder Planer legt ihn eigenverantwortlich fest, oder der Auftraggeber gibt ihn vor (Deck 050, Folie 4).

    Mit 2D-Plänen erbrachte ein Planer zeichnerische Leistungen. Mit BIM erbringt er zusätzlich Informationsleistungen im Modell. Deshalb muss festgelegt werden, was wann modelliert wird (Deck 050, Folie 6). Der Reifegrad beantwortet diese Frage je Bauteil. Er heißt in der Praxis auch Detaillierungsgrad. Für die Geometrie, die Information und die Koordination gibt es weltweit noch immer unterschiedliche Begriffe.

??? punkt "Die Normen und Leitfäden verwenden unterschiedliche Begriffe für den Reifegrad."
    | Grundlage | Begriff | Zusammensetzung | Blickrichtung |
    | --- | --- | --- | --- |
    | PAS 1192 (Vereinigtes Königreich) | LOD, Level of Detail | LOD = LOG + LOI | definiert den Input in das Modell |
    | UNI 11337 (Italien) | LOD, Level of Definition | LOD = LOG + LOI | definiert den Input in das Modell |
    | ISO 19650 | LOIN, Level of Information Need | Qualität, Quantität, Granularität | definiert den Output an Information |
    | EN 17412-1, heute DIN EN ISO 7817-1 | Level of Information Need | Methode zur Festlegung von LOIN | Norm, um LOIN genauer zu definieren |
    | AGC, Associated General Contractors of America, und BIMForum | LOD, Level of Development | Grad, wie weit die Geometrie eines Elements durchdacht ist | gibt Festlegungen der geometrischen und informativen Dichte je Bauteil |

    Abkürzungen wie LOD und LOIN werden in der Branche allgemein verwendet. Sie sind aber nicht in jeder dieser Normen ausdrücklich erwähnt (Deck 050, Folien 7 und 11). Der wichtigste Unterschied liegt in der Blickrichtung: LOD beschreibt, was in das Modell hineinmodelliert wird. LOIN beschreibt, welche Information der Empfänger aus dem Modell benötigt.

??? punkt "LOD setzt sich aus LoG, LoI und gegebenenfalls LoC zusammen."
    | Kürzel | Bedeutung |
    | --- | --- |
    | LOD | Level of Definition oder Level of Development |
    | LoG | Level of Geometry, Reifegrad der Geometrie |
    | LoI | Level of Information, Reifegrad der alphanumerischen Information |
    | LoC | Level of Coordination, Stand der Abstimmung mit den anderen Fachmodellen |

    LoC ist in vielen Dokumentationen nicht Teil des LOD. Um im BIM-Prozess einen klaren Leistungsstand zu definieren, kann der LoC aber bedeutend sein (Deck 050, Folien 8 und 9).

??? punkt "Geometrie und Information reifen gemeinsam, aber nicht im Gleichschritt. Beispiel: Stahlbetonträger."
    ![Fünf Stahlbetonträger von LOD 100 bis LOD 400. Unter jedem Träger steht dieselbe Liste von Informationen. Die Farbe zeigt, ob eine Information unbestimmt, geschätzt oder endgültig ist.](bilder/09-lod-matrix.jpg "Deck 050, Folie 6, und Deck 200, Folie 7. Ursprüngliche Bildquelle in der Folie nicht angegeben.")

    Die Folie „Detaillierungs- und Informationsgrade“ zeigt denselben Stahlbetonträger in fünf Stufen. Unter jedem Bild steht dieselbe Liste von zehn Informationen. Die Farbe gibt an, ob eine Information noch unbestimmt ist, ob sie geschätzt oder vordimensioniert ist oder ob sie endgültig feststeht (Deck 050, Folie 6, und Deck 200, Folie 7). Die Tabelle überträgt die Farben in Wörter.

    | Information | LOD 100 | LOD 200 | LOD 300 | LOD 350 | LOD 400 |
    | --- | --- | --- | --- | --- | --- |
    | Statisches System | geschätzt | endgültig | endgültig | endgültig | endgültig |
    | Breite | unbestimmt | geschätzt | endgültig | endgültig | endgültig |
    | Höhe | unbestimmt | geschätzt | endgültig | endgültig | endgültig |
    | Tiefe | unbestimmt | geschätzt | endgültig | endgültig | endgültig |
    | Position und Orientierung | unbestimmt | geschätzt | endgültig | endgültig | endgültig |
    | Aussparungen | unbestimmt | unbestimmt | endgültig | endgültig | endgültig |
    | TGA-Durchlässe | unbestimmt | unbestimmt | unbestimmt | endgültig | endgültig |
    | Bewehrung | unbestimmt | unbestimmt | unbestimmt | geschätzt | endgültig |
    | Anschlüsse | unbestimmt | unbestimmt | unbestimmt | geschätzt | endgültig |
    | Hersteller | unbestimmt | unbestimmt | unbestimmt | unbestimmt | endgültig |

    Die Matrix lässt sich zeilenweise und spaltenweise lesen. Spaltenweise beschreibt sie den Stand des Bauteils zu einem Zeitpunkt. Bei LOD 100 steht nur fest, dass ein Träger mit einem angenommenen statischen System gebraucht wird. Das Bild zeigt deshalb nur einen Platzhalterkörper. Bei LOD 200 ist das statische System entschieden. Breite, Höhe, Tiefe und Lage sind vordimensioniert. Bei LOD 300 stehen Abmessungen, Lage und Aussparungen endgültig fest. Bei LOD 350 sind die Durchlässe der technischen Gebäudeausrüstung mit dem TGA-Modell abgestimmt, Bewehrung und Anschlüsse sind geschätzt. Bei LOD 400 steht alles fest, auch der Hersteller.

    Zeilenweise zeigt die Matrix, dass jede Information zu einem eigenen Zeitpunkt reif wird. Die Abmessungen sind ab LOD 300 endgültig, der Hersteller erst bei LOD 400. Eine einzige Stufenzahl fasst diese Zeitpunkte zusammen. LOIN schreibt sie dagegen je Information einzeln auf: Welche Information wird zu welchem Meilenstein, für welchen Zweck und an wen geliefert?

    Rechts auf derselben Folie steht ein Legostein in drei Darstellungen. Die 2D-Zeichnung liefert Maße. Das 3D-Modell liefert die Form. Das BIM-Objekt trägt zusätzlich Informationen: Identnummer, Hersteller, Farbe, Höhe, Breite, Länge, Kosten, Gewicht, Material und Datum. Erst diese Informationen machen aus einem Körper ein Bauteil, das sich auswerten lässt.

??? punkt "Wer den Reifegrad festlegen sollte, ist in Deutschland noch nicht abschließend geklärt."
    Zuständig wären die Normungsausschüsse. Bisher wurde nur IFC mit der Zuordnung von Parametern zu den Bauteilen in die Normung aufgenommen, aber keine Aussage zu LOD. Was auch immer LOD in Deutschland künftig heißen wird, es sollte dringend Klarheit geschaffen werden (Deck 050, Folie 10). Einen Teil dieser Klarheit schafft seit 2024 DIN EN ISO 7817-1 mit der Methode für LOIN (Abschnitt 1). Einheitliche Stufen für LoG und LoI legt sie bewusst nicht fest.

??? punkt "Die LoG-Stufen 100 bis 500 bauen aufeinander auf. Beispiel: Außenwand."
    LoG-Anforderungen sind kumulativ. Für ein Element enthalten die Anforderungen jeder Stufe die Anforderungen aller niedrigeren Stufen (Deck 050, Folien 12 bis 14).

    | Stufe | Bezeichnung | Definition |
    | --- | --- | --- |
    | LoG 100 | Konzeptionelle Darstellung | Das Element kann mit einem Symbol oder einer anderen allgemeinen Darstellung wiedergegeben werden, erfüllt aber nicht die Anforderungen von LoG 200. Informationen wie Kosten je Quadratmeter oder die Tonnage der Lüftungsanlage können aus anderen Elementen abgeleitet werden. |
    | LoG 200 | Dimension und Größe maßgeblicher Bauteile | Das Element ist allgemein dargestellt, mit ungefährer Menge, Größe, Form, Lage und Ausrichtung. |
    | LoG 300 | Ausschreibungsreife Angaben mit Spezifikation | Das Element ist so dargestellt, wie es entworfen wurde. Menge, Größe, Form, Lage und Ausrichtung lassen sich messen. |
    | LoG 350 | Wie 300, mit anderen Teilmodellen koordiniert | Die Schnittstellen zu angrenzenden oder abhängigen Elementen sind abgestimmt. Die Vorgaben der AGC kennen die Stufe 350 nicht. |
    | LoG 400 | Fabrikationsreife Ausführungsplanung | Das Element ist mit ausreichenden Details für Fertigung, Montage und Installation dargestellt. |
    | LoG 500 | As-built, Dokumentation der ausgeführten Elemente | Das Element stellt einen bestehenden oder gebauten Zustand dar. Es entsteht durch Beobachtung, Prüfung vor Ort oder Interpolation. Die Genauigkeit wird angegeben oder dem Element beigefügt. |

??? punkt "Swiss BIM kennt keine Stufe 350 und keinen zusammengefassten LOD."
    Das Verständigungspapier der Schweizer Verbände Bauen digital Schweiz und buildingSMART Switzerland setzt die Koordination voraus, wie es in der Praxis üblich ist. Eine eigene Stufe 350 entfällt deshalb (Deck 050, Folie 16). Der Bedarf an Geometrie und an Information ist oft unterschiedlich. Swiss BIM legt LoG und LoI deshalb getrennt fest und verwendet keinen gemeinsamen LOD. Eine solche Tabelle wird zu Projektbeginn als Auftragsgrundlage erarbeitet, zum Beispiel als Teil der AIA (Deck 050, Folie 17).

??? punkt "Die Reifegrade von LoG und LoI müssen nicht gleich sein."
    Eine Tür kann geometrisch noch einfach dargestellt sein, also LoG 200, und schon Brandschutzklasse, Schallschutzklasse und Hersteller tragen, also einen hohen LoI. Umgekehrt kann eine Fassade geometrisch weit ausgearbeitet sein, während ihre Merkmale noch fehlen. Deshalb legen AIA und BAP LoG und LoI getrennt je Bauteil und Meilenstein fest. Die Frage gehört zu den Wiederholungsfragen in Deck 060, Folie 3.


??? punkt "Die Begriffe haben sich in mehreren Schritten von LOD zu LOIN entwickelt."
    Die Stufenzahlen stammen aus amerikanischen Vertragsmustern. Europäische Leitfäden haben Geometrie und Information später getrennt. Die Normung hat schließlich die Stufen aufgegeben und den Bedarf in den Mittelpunkt gestellt. Die Zeitleiste zeigt die wichtigsten Schritte.

    | Jahr | Dokument | Bedeutung für die Informationstiefe |
    | --- | --- | --- |
    | 2008 | AIA Document E202-2008 des American Institute of Architects | Erste Definitionen des Level of Development mit den Stufen 100 bis 500 als Anlage zum Vertrag |
    | 2013 | BIMForum Level of Development Specification 2013 | Präzisiert die Stufen je Bauteil und ergänzt die Stufe 350. Das BIMForum schreibt die Spezifikation seither fort, zuletzt in der Ausgabe 2025. |
    | 2013 | PAS 1192-2 der British Standards Institution | Trennt die geometrische Detaillierung vom Informationsumfang des Modells <span class="pruefen">zu prüfen</span> |
    | 2018 | Swiss BIM LOIN-Definition (LOD), Version 07/2018, Bauen digital Schweiz | Schweizer Verständigungspapier mit Stufen für Geometrie und Information |
    | 2018 | ISO 19650-1:2018 | Führt den Begriff Level of Information Need in das Informationsmanagement ein |
    | 2020 | EN 17412-1:2020, deutsch DIN EN 17412-1:2021-06 | Erste Norm mit der Methode für LOIN: Bedingungen und Informationsumfang statt Stufenzahl |
    | 2024 | ISO 7817-1:2024, deutsch DIN EN ISO 7817-1:2024-11 | Überführt die Methode in die internationale Normung und ersetzt DIN EN 17412-1:2021-06 |
    | 2024 | LOIN Grundlagen und LOIN Hochbau Anwendung, Bauen digital Schweiz und buildingSMART Switzerland | Ordnen LOG und LOI als Hilfsbegriffe unter LOIN ein und lösen das Papier von 2018 ab |

    Die Zeitleiste erklärt, warum in AIA und BAP noch alle drei Begriffswelten nebeneinander vorkommen. Ältere Vorlagen verwenden LOD-Stufen. Neuere Vorlagen verweisen auf LOIN, behalten aber oft die Stufen als Hilfe.

??? punkt "In der Praxis bezeichnen LOG und LOI die Geometrie- und die Alphanumerik-Komponente von LOIN."
    LOG steht für Level of Geometry, LOI für Level of Information. Die Publikationen von Bauen digital Schweiz und buildingSMART Switzerland ordnen beide Begriffe unter LOIN ein. Der Auftraggeber definiert seinen Bedarf als LOIN in den Ausschreibungsunterlagen. Der Auftragnehmer beschreibt seine Lieferung mit LOG für die Geometrie, LOI für die Alphanumerik und DOC für die Dokumente. LOG, LOI und DOC beziehen sich dabei immer auf die Komponenten aus Schritt 2 und werden unabhängig voneinander festgelegt.

??? punkt "Die Norm rät von Kürzeln ab, weil sie das Konzept zu stark vereinfachen."
    Die Einleitung von DIN EN ISO 7817-1 begründet die Norm mit international kollidierenden Begriffen und Konzepten. Sie empfiehlt deshalb, für die Informationsbedarfstiefe kein Akronym zu verwenden. Begriffe wie Detaillierungsgrad und Grad der Geometrie erwähnt die Norm nur als gängige Praxis, deren Aspekte in der Geometrie-Komponente aufgehen. Die Publikation „Level of Information Need – Grundlagen“ berichtet, dass die Erläuterung zur Vorgängernorm davon abrät, LOG und LOI mit den Stufen 100 bis 500 in Projekten zu vereinbaren. Die Publikation verwendet die Begriffe trotzdem, weil sie in der Praxis die Verständigung erleichtern. Aus demselben Grund ist auch das Kürzel LOIN in der Praxis verbreitet.

??? punkt "Die Stufen 100 bis 500 sind eine vereinfachende Hilfe und ersetzen die Ableitung aus dem Anwendungsfall nicht."
    Die Publikation „Level of Information Need – Hochbau – Anwendung“ ordnet LOG und LOI die Stufen 100 bis 500 untergeordnet zu. Die Stufen zeigen, wie die Information im Projektverlauf zunimmt. Die Publikation betont, dass diese Vereinfachung nicht die Grundlage der Vereinbarung zwischen den Beteiligten bilden soll. Grundlage bleibt der Informationsbedarf, den Sie aus den vereinbarten Anwendungsfällen ableiten.

??? punkt "Ein Elementkatalog beschreibt je Bauteil, welche Information in jeder Stufe hinzukommt."
    Die Publikation enthält einen solchen Elementkatalog für typische Bauteile des Hochbaus. Die Tabelle zeigt einen Auszug für eine Innenwand aus Ortbeton. Jede Zeile nennt nur die Inhalte, die gegenüber der vorherigen Stufe hinzukommen.

    | Stufe | Geometrie (LOG) | Beispiele für Merkmale (LOI) | Dokumente (DOC) |
    | --- | --- | --- | --- |
    | 100 | Grundmaße | Anforderungen aus der Raumnutzung, Konstruktionsprinzip | Nutzungsanforderungen, Pflichtenheft |
    | 200 | Breite, Höhe, Dicke und Öffnungen schematisch | tragend oder nicht tragend, Feuerwiderstand (soll), Vorgaben Akustik | Systemaufbau, statisches Konzept |
    | 300 | Breite, Höhe, Dicke und Öffnungen exakt | Material, Oberfläche, Dimensionierung der Durchbrüche | Typen- und Mengenliste, Ausschreibung, Werkpläne |
    | 400 | Aussparungen und Einbauten | Feuerwiderstand (ist), Durchbrüche exakt | Schalungs- und Bewehrungspläne, Abnahme |
    | 500 | Bewehrung und Stahleinlagen | Artikelnummer, Prüfung und Abnahme | Dokumentation, Garantieblätter |

    Die Merkmale folgen im Katalog bewusst keinem bestimmten Anwendungsfall. Im Projekt streichen oder ergänzen Sie Merkmale, bis die Liste zu Ihren Anwendungsfällen passt.

??? punkt "Im BAP legen die Beteiligten LOG und LOI je Objekt und Meilenstein getrennt fest."
    ![Die Tabelle legt für jedes Objekt der Architektur LOG und LOI je Projektphase fest. Für die Fassade sind im Bauprojekt LOG 300 und LOI 400 markiert.](bilder/09-log-loi-matrix.png)

    Die Tabelle stammt aus Kapitel 7 der Publikation „Hochbau – Anwendung“. Sie trennt LOG und LOI, statt eine einzige Zahl zu vergeben. Die Phasen folgen dem Schweizer Leistungsmodell. Das Vorprojekt entspricht etwa der Vorplanung, das Bauprojekt etwa der Entwurfsplanung. <span class="pruefen">Zuordnung der Phasen zu prüfen</span> Eine LOI-Angabe von 0 bedeutet, dass zu diesem Meilenstein keine alphanumerischen Informationen geliefert werden.

??? punkt "LOG beschreibt die Detaillierungsstufe der Geometrie."
    ![Außenwand im Schnitt in vier Stufen: LOG 100 als gestricheltes Volumen, LOG 200 mit ungefährer Dicke, LOG 300 mit festgelegter Dicke und Öffnung, LOG 400 mit Schichten und Fensteranschluss.](abb/09-log-stufen.svg){.abb}

    Die Stufen reichen von einer symbolischen Darstellung bis zur montagefertigen Geometrie. Bei LOG 100 steht nur ein Volumen fest. Bei LOG 400 sind Schichten und Anschlüsse modelliert.

??? punkt "LOI beschreibt die alphanumerischen Informationen eines Bauteils."
    Alphanumerische Informationen sind Merkmale mit Werten, zum Beispiel die Feuerwiderstandsklasse F90 oder der Wärmedurchgangskoeffizient 0,24 W/(m²K). LOI ist unabhängig von LOG. Eine geometrisch einfache Tür kann bereits Brandschutzklasse, Schallschutzklasse und Hersteller tragen.

??? punkt "Die LOI-Stufen 100 bis 500 beschreiben, welche Art von Information hinzukommt. Beispiel: Bodenaufbau."
    ![Tabelle für den Bodenaufbau mit den Stufen 100 bis 500. Oben fünf Bilder des Bodens von der Gesamtfläche bis zu Belägen und Einbauten. Darunter Zeilen für Spezifikations-, Hersteller-, Kosten-, Energie- und Facilitydaten.](bilder/09-swiss-bodenaufbau.jpg "Deck 050, Folie 16, nach Bauen digital Schweiz und buildingSMART Switzerland, Swiss BIM LOIN-Definition (LOD), 07/2018")

    Die Schweizer Tabelle aus Deck 050, Folie 16, zeigt für den Bodenaufbau beide Achsen getrennt. Die Bilder und die Zeile darunter beschreiben die Geometrie. Die übrigen Zeilen beschreiben die alphanumerischen Informationen, gegliedert in fünf Gruppen. <span class="pruefen">In der Folie steht die Zeilenbeschriftung „LOI“ neben der Geometriebeschreibung; Zuordnung am Original prüfen</span>

    | | 100 | 200 | 300 | 400 | 500 |
    | --- | --- | --- | --- | --- | --- |
    | Geometrie | Gesamtfläche | Lage und Maße | Aufbau in Ebenen | Abschlüsse | Beläge im Detail, Einbauten |
    | Spezifikationsdaten | Nutzungsanforderung, Vorgaben Technikinstallation, Sicherheitsanforderungen | System, Brandschutzanforderung, Feuerwiderstandsklasse (soll), Lastannahmen, Vorgaben Akustik, Vorgaben Dichtheit | konstruktiver Aufbau, Anschlüsse, Belag, technische Spezifikationen, Ein- und Anbauteile, Rutschfestigkeitsklasse, Ableitfähigkeit, Feuerwiderstandsklasse (ist), Vorgaben Unterkonstruktion, Dampfsperrwert (ist) | Spezifikationen zur Ausführung, Anschlüsse Bauteil, Einbauzubehör, Unterkonstruktion | Dokumentation |
    | Hersteller- und Produktdaten | Vorgaben seitens Beteiligter | Systeme, Produkte | Hersteller- und Produktangaben der Hauptelemente | Hersteller- und Produktangaben der Komponenten und des Zubehörs, Nachweise | Artikelnummer |
    | Kostendaten | Flächenkosten | Flächenkosten Bauteil | Kosten Einzelelemente | Herstellungskosten gesamt | Gesamtkosten, Wartungskosten |
    | Energiedaten | geforderte Energiewerte | Anforderungen an die Bauteile, Wärmeleitfähigkeit (soll) | graue Energie, Wärmeleitfähigkeit (ist), Wärmekapazität (ist) | Nachweise | |
    | Facilitydaten | Vorgaben für den Betrieb | Leistungswerte, funktionale Einheiten | Elementnummern | Liefer-ID | Nummern der Betriebseinheiten, Garantien, Lebenszyklen, Wartungsinformation |

    Aus dieser Tabelle und dem Elementkatalog für die Innenwand lässt sich ablesen, was die LOI-Stufen allgemein bedeuten. Die folgende Zusammenfassung ist eine Ergänzung. Sie ist keine Definition aus einer Norm.

    | Stufe | Was die Information beschreibt | Typische Merkmale |
    | --- | --- | --- |
    | LOI 100 | Anforderungen aus Nutzung und Bedarf | Nutzungsanforderung, geforderte Energiewerte, Flächenkosten |
    | LOI 200 | Systementscheidung mit Sollwerten | System, Feuerwiderstandsklasse (soll), Wärmeleitfähigkeit (soll), Kosten je Bauteil |
    | LOI 300 | Konstruktion und Spezifikation für die Ausschreibung, erste Istwerte | konstruktiver Aufbau, Material, Feuerwiderstandsklasse (ist), Hersteller der Hauptelemente, Kosten der Einzelelemente |
    | LOI 400 | Angaben für Ausführung und Montage | Komponenten und Zubehör, Nachweise, Liefer-ID, Herstellungskosten |
    | LOI 500 | Dokumentation des gebauten Zustands für den Betrieb | Artikelnummer, Garantien, Wartungsinformation, Nummern der Betriebseinheiten |

    Zwei Wechsel lohnen einen zweiten Blick. Von LOI 200 zu LOI 300 wird aus einem Sollwert ein Istwert, zum Beispiel bei der Feuerwiderstandsklasse. Von LOI 400 zu LOI 500 wird aus der Planungsinformation eine Betriebsinformation. Genau an diesen Übergängen prüft der Auftraggeber in der Praxis am häufigsten nach.

??? punkt "Die Arbeitshilfe LOIN-Konzept des Bundes ordnet LOG 100 bis 500 den Leistungsphasen zu."
    Die Arbeitshilfe „LOIN-Konzept“ aus dem BIM-Handbuch „BIM für Bundesbauten“ (Stand August 2022) beschreibt die Geometrie mit den Stufen LOG 100 bis 500. Tabelle 6 der Arbeitshilfe beruht auf BIM4INFRA2020, Teil 7. Für das Architekturmodell gilt:

    | Stufe | Beschreibung nach Tabelle 6 der Arbeitshilfe, gekürzt | Leistungsphase |
    | --- | --- | --- |
    | LOG 100 | Einfaches Modell mit wesentlichen groben Bauwerksparametern, noch nicht zwingend mit allen Modellelementen. Dient dem Lösungskonzept, der städtebaulichen Einordnung und der Kommunikation mit dem Auftraggeber. Entspricht einem Vorentwurfsplan 1:100 oder 1:200. | 1–2 |
    | LOG 200 | Wesentliche Modellelemente typgerecht als Bauteile mit Dimension, Form, Lage, geografischer Referenz und Mengen sowie den erforderlichen alphanumerischen Informationen. Kostenermittlung und funktionale Ausschreibung sind möglich. Entspricht einem Entwurfsplan 1:100. | 3–4 |
    | LOG 300 | Modellelemente typgerecht und ausführungsreif mit präzisen Angaben. Mengen für die Leistungsverzeichnisse lassen sich ableiten. Entspricht einem Ausführungsplan 1:50. Details ab 1:20 dürfen als 2D-Plan entstehen. | 5–7 |
    | LOG 400 | Wie LOG 300, zusätzlich mit relevanten Montage- und Installationsdetails. Bau- und Montagemodell. | 8 |
    | LOG 500 | Je nach Bedarf LOG 300 oder 400, aber in Dimension, Form und Lage wie gebaut. Grundlage der Bauwerksdokumentation. | 9 |

    ![Ein Unterzug in fünf Stufen von LOG 100 als einfacher Quader bis LOG 500.](bilder/09-ah-unterzug.png "BIM für Bundesbauten, Arbeitshilfe LOIN-Konzept, Stand August 2022, Abbildung 6: Entwicklung des geometrischen Ausarbeitungsgrades eines Unterzugs")

    Die Zuordnung zum Maßstab ist eine Verständigungshilfe für Planende, die aus der 2D-Planung kommen. Das Modell selbst entsteht weiterhin im Maßstab 1:1.

??? punkt "Die Arbeitshilfe beschreibt die Alphanumerik als Merkmalliste und nicht mit LOI-Stufen."
    Für die alphanumerischen Informationen verwendet die Arbeitshilfe keine Stufenzahlen. Sie verlangt je Modellelement eine Liste von Merkmalen mit Bedingung, Beschreibung, Einschränkung, Mapping, Datentyp und Einheit. Für jedes Merkmal ist angekreuzt, zu welchem Meilenstein es geliefert wird. Tabelle 7 zeigt das für eine Tür.

    ![Tabelle für das Modellelement Tür (IfcDoor) mit drei Blöcken. Alphanumerische Informationen mit den Merkmalen Außenbauteil, Wärmedurchgangskoeffizient und Rauchschutz. Geometrische Informationen mit LOG 100 bis LOG 500, je einem Meilenstein zugeordnet. Dokumentation mit Datenblatt und Gewährleistung des Türschließers.](bilder/09-ah-tuer-loin.png "BIM für Bundesbauten, Arbeitshilfe LOIN-Konzept, Stand August 2022, Tabelle 7: Auszug aus dem Beispiel LOIN für Element „Tür“")

    Die Tabelle zeigt alle drei Informationsarten an einem Objekt. Das Merkmal „Außenbauteil“ ist ein Wahr-Falsch-Wert, der Wärmedurchgangskoeffizient eine Dezimalzahl in W/m²K. Der Rauchschutz ist eine Zeichenkette mit den zulässigen Werten RS, VDS und DS. Die Geometrie steigt von LOG 100 in der Vorplanung bis LOG 500 bei der Übergabe an den Betrieb. Das Datenblatt und die Gewährleistung des Türschließers werden erst ab der Bau- und Montageplanung verlangt, und nur dann, wenn die Tür einen Türschließer hat. Diese Bedingung steht in der Spalte „in Abhängigkeit Merkmal“.

    ![Tabelle mit fünf Projektphasen: Vorplanung LPH 1–2, Entwurfsplanung LPH 3–4, Ausführungsplanung LPH 5–7, Bau- und Montageplanung LPH 8.1 und Übergabe an den Betrieb LPH 8.2, jeweils mit Beschreibung.](bilder/09-ah-meilensteine.png "BIM für Bundesbauten, Arbeitshilfe LOIN-Konzept, Stand August 2022, Tabelle 4: Definition von Meilensteinen")

    Die Arbeitshilfe hält fünf Meilensteine für ausreichend. Das Fachmodell soll am Ende der genannten Phase die vereinbarte Informationsbedarfstiefe enthalten. Die Anzahl der Meilensteine lässt sich projektspezifisch anpassen.

??? punkt "Ein realer LOIN-Anhang: das Muster von BIM Deutschland für die Bauwerksdokumentation."
    BIM Deutschland hat zur Muster-AIA Hochbau einen prototypischen LOIN-Anhang veröffentlicht (Stand 06.04.2022). Er gilt für das Leistungsbild Objektplanung, das Architekturmodell und den Anwendungsfall 190 Bauwerksdokumentation. Für jedes Modellelement folgt eine Tabelle mit der geometrischen Detailtiefe (LOG) und der Informationstiefe (LOI). Die Spalten sind die Meilensteine LPH 1/2, LPH 3/4, LPH 5/6/7, LPH 8.1 und LPH 8.2. Ein Kreuz bedeutet „gefordert“.

    ![Erster Teil der LOIN-Tabelle für das Modellelement Tür: geometrische Detailtiefe mit dem Eintrag „Keine Anforderungen“, dann Informationstiefe mit Lage, Abmessungen und spezifischen Eigenschaften und Kreuzen je Meilenstein.](bilder/09-bimd-loin-tuer-1.png "BIM Deutschland, Prototypischer LOIN-Anhang Verwaltungsbau, Anwendungsfall 190 Bauwerksdokumentation, 06.04.2022, Seite 7")

    ![Zweiter Teil der Tabelle für die Tür mit Klimaklasse, Luftdurchlässigkeit, Öffnungsart, Sicherheitsklasse, technischer Ausstattung und Sicherheit.](bilder/09-bimd-loin-tuer-2.png "BIM Deutschland, Prototypischer LOIN-Anhang Verwaltungsbau, Anwendungsfall 190 Bauwerksdokumentation, 06.04.2022, Seite 8")

    Am Beispiel der Tür lassen sich drei Dinge ablesen. Erstens verlangt der Anhang für diesen Anwendungsfall keine Geometrie. Die Bauwerksdokumentation braucht von der Tür die Merkmale, die Geometrie regeln andere Anwendungsfälle. Zweitens wächst die Merkmalliste mit dem Projekt. Die Merkmale zur Lage wie Gebäude-, Geschoss- und Raumidentifikation sind ab LPH 1/2 gefordert. Anschlag, Anzahl der Flügel, Barrierefreiheit, Brandschutzanforderungen und Notausgang kommen ab LPH 3/4 hinzu. Türbreite, Türhöhe, Klimaklasse und Sicherheitsklasse folgen ab LPH 5/6/7. Die Glasflächen werden erst zur Übergabe in LPH 8.2 verlangt. Drittens steht in keiner Zeile eine Stufenzahl. Der Anhang beschreibt die Informationstiefe nur über die Merkmalliste.

??? punkt "Im BAP legen die Beteiligten LOG und LOI je Objekt und Meilenstein getrennt fest."
    ![Die Tabelle legt für jedes Objekt der Architektur LOG und LOI je Projektphase fest. Für die Fassade sind im Bauprojekt LOG 300 und LOI 400 markiert.](bilder/09-log-loi-matrix.png)

    Die Tabelle stammt aus Kapitel 7 der Publikation „Hochbau – Anwendung“. Sie trennt LOG und LOI, statt eine einzige Zahl zu vergeben. Die Phasen folgen dem Schweizer Leistungsmodell. Das Vorprojekt entspricht etwa der Vorplanung, das Bauprojekt etwa der Entwurfsplanung. <span class="pruefen">Zuordnung der Phasen zu prüfen</span> Eine LOI-Angabe von 0 bedeutet, dass zu diesem Meilenstein keine alphanumerischen Informationen geliefert werden.

??? punkt "LOG beschreibt die Detaillierungsstufe der Geometrie."
    ![Außenwand im Schnitt in vier Stufen: LOG 100 als gestricheltes Volumen, LOG 200 mit ungefährer Dicke, LOG 300 mit festgelegter Dicke und Öffnung, LOG 400 mit Schichten und Fensteranschluss.](abb/09-log-stufen.svg){.abb}

    Die Stufen reichen von einer symbolischen Darstellung bis zur montagefertigen Geometrie. Bei LOG 100 steht nur ein Volumen fest. Bei LOG 400 sind Schichten und Anschlüsse modelliert.

??? punkt "LOI beschreibt die alphanumerischen Informationen eines Bauteils."
    Alphanumerische Informationen sind Merkmale mit Werten, zum Beispiel die Feuerwiderstandsklasse F90 oder der Wärmedurchgangskoeffizient 0,24 W/(m²K). LOI ist unabhängig von LOG. Eine geometrisch einfache Tür kann bereits Brandschutzklasse, Schallschutzklasse und Hersteller tragen.

??? punkt "Die LOI-Stufen 100 bis 500 beschreiben, welche Art von Information hinzukommt. Beispiel: Bodenaufbau."
    ![Tabelle für den Bodenaufbau mit den Stufen 100 bis 500. Oben fünf Bilder des Bodens von der Gesamtfläche bis zu Belägen und Einbauten. Darunter Zeilen für Spezifikations-, Hersteller-, Kosten-, Energie- und Facilitydaten.](bilder/09-swiss-bodenaufbau.jpg "Deck 050, Folie 16, nach Bauen digital Schweiz und buildingSMART Switzerland, Swiss BIM LOIN-Definition (LOD), 07/2018")

    Die Schweizer Tabelle aus Deck 050, Folie 16, zeigt für den Bodenaufbau beide Achsen getrennt. Die Bilder und die Zeile darunter beschreiben die Geometrie. Die übrigen Zeilen beschreiben die alphanumerischen Informationen, gegliedert in fünf Gruppen. <span class="pruefen">In der Folie steht die Zeilenbeschriftung „LOI“ neben der Geometriebeschreibung; Zuordnung am Original prüfen</span>

    | | 100 | 200 | 300 | 400 | 500 |
    | --- | --- | --- | --- | --- | --- |
    | Geometrie | Gesamtfläche | Lage und Maße | Aufbau in Ebenen | Abschlüsse | Beläge im Detail, Einbauten |
    | Spezifikationsdaten | Nutzungsanforderung, Vorgaben Technikinstallation, Sicherheitsanforderungen | System, Brandschutzanforderung, Feuerwiderstandsklasse (soll), Lastannahmen, Vorgaben Akustik, Vorgaben Dichtheit | konstruktiver Aufbau, Anschlüsse, Belag, technische Spezifikationen, Ein- und Anbauteile, Rutschfestigkeitsklasse, Ableitfähigkeit, Feuerwiderstandsklasse (ist), Vorgaben Unterkonstruktion, Dampfsperrwert (ist) | Spezifikationen zur Ausführung, Anschlüsse Bauteil, Einbauzubehör, Unterkonstruktion | Dokumentation |
    | Hersteller- und Produktdaten | Vorgaben seitens Beteiligter | Systeme, Produkte | Hersteller- und Produktangaben der Hauptelemente | Hersteller- und Produktangaben der Komponenten und des Zubehörs, Nachweise | Artikelnummer |
    | Kostendaten | Flächenkosten | Flächenkosten Bauteil | Kosten Einzelelemente | Herstellungskosten gesamt | Gesamtkosten, Wartungskosten |
    | Energiedaten | geforderte Energiewerte | Anforderungen an die Bauteile, Wärmeleitfähigkeit (soll) | graue Energie, Wärmeleitfähigkeit (ist), Wärmekapazität (ist) | Nachweise | |
    | Facilitydaten | Vorgaben für den Betrieb | Leistungswerte, funktionale Einheiten | Elementnummern | Liefer-ID | Nummern der Betriebseinheiten, Garantien, Lebenszyklen, Wartungsinformation |

    Aus dieser Tabelle und dem Elementkatalog für die Innenwand lässt sich ablesen, was die LOI-Stufen allgemein bedeuten. Die folgende Zusammenfassung ist eine Ergänzung. Sie ist keine Definition aus einer Norm.

    | Stufe | Was die Information beschreibt | Typische Merkmale |
    | --- | --- | --- |
    | LOI 100 | Anforderungen aus Nutzung und Bedarf | Nutzungsanforderung, geforderte Energiewerte, Flächenkosten |
    | LOI 200 | Systementscheidung mit Sollwerten | System, Feuerwiderstandsklasse (soll), Wärmeleitfähigkeit (soll), Kosten je Bauteil |
    | LOI 300 | Konstruktion und Spezifikation für die Ausschreibung, erste Istwerte | konstruktiver Aufbau, Material, Feuerwiderstandsklasse (ist), Hersteller der Hauptelemente, Kosten der Einzelelemente |
    | LOI 400 | Angaben für Ausführung und Montage | Komponenten und Zubehör, Nachweise, Liefer-ID, Herstellungskosten |
    | LOI 500 | Dokumentation des gebauten Zustands für den Betrieb | Artikelnummer, Garantien, Wartungsinformation, Nummern der Betriebseinheiten |

    Zwei Wechsel lohnen einen zweiten Blick. Von LOI 200 zu LOI 300 wird aus einem Sollwert ein Istwert, zum Beispiel bei der Feuerwiderstandsklasse. Von LOI 400 zu LOI 500 wird aus der Planungsinformation eine Betriebsinformation. Genau an diesen Übergängen prüft der Auftraggeber in der Praxis am häufigsten nach.

??? punkt "Die Arbeitshilfe LOIN-Konzept des Bundes stuft nur die Geometrie und beschreibt die Alphanumerik als Merkmalliste."
    Die Arbeitshilfe „LOIN-Konzept“ aus dem BIM-Handbuch „BIM für Bundesbauten“ (Stand August 2022) gliedert eine LOIN-Festlegung in Rahmenbedingungen, Geometrie, Alphanumerik und Dokumentation. Für die Geometrie verwendet sie die Stufen LOG 100 bis LOG 500. Stufen für die Alphanumerik verwendet sie nicht. Die alphanumerischen Anforderungen stehen dort als Liste von Merkmalen mit Bedingung, Beschreibung, Einschränkung, Datentyp und Einheit. Die Arbeitshilfe zeigt ein Beispiel-LOIN für eine Tür und die Geometriestufen eines Unterzugs. <span class="pruefen">Angaben aus der Textfassung der Arbeitshilfe übernommen; Tabellen 5 bis 7 und Abbildung 6 am PDF prüfen und als Bild einbinden</span>

    Für die Praxis folgt daraus: Eine LOI-Stufenzahl in einer AIA ist nur eine Überschrift. Prüfbar wird die Anforderung erst durch die Liste der Merkmale mit Wertebereich.

??? punkt "LOD fasst Geometrie und Information zu einer Stufenzahl zusammen."
    LOD steht hier für Level of Development. Die LOD-Spezifikation des BIMForum definiert die Stufen 100, 200, 300, 350, 400 und 500. Die Stufe 350 ergänzt die Anschlüsse zu anderen Gewerken. Die Stufe 500 bezeichnet ein auf der Baustelle geprüftes Bauteil.

??? punkt "Die LoG-Stufen lassen sich an einer Betontreppe ablesen."
    ![Betontreppe in vier Stufen: LoG 200 zeigt nur die beiden Podeste als Platten, LoG 300 den Lauf mit Stufen, LoG 350 zusätzlich Anschlussteile an den Podesten, LoG 400 die Bewehrung.](bilder/09-betontreppe.jpg "Deck 050, Folie 15. Ursprüngliche Bildquelle in der Folie nicht angegeben.")

    Deck 050, Folie 15, zeigt dieselbe Treppe in vier Stufen. Bei LoG 200 ist der Treppenlauf selbst noch gar nicht dargestellt. Das Modell enthält nur die beiden Podeste als Platten. Bei LoG 300 ist der Lauf mit seinen Stufen als Körper modelliert. Bei LoG 350 kommen die Anschlussteile an den Podesten hinzu, die mit den angrenzenden Bauteilen abgestimmt sind. Bei LoG 400 ist die Bewehrung modelliert. Das Beispiel zeigt, dass LoG 200 kein verkleinertes LoG 300 ist. In der Vorplanung genügt für die Treppe oft die Information, dass an dieser Stelle eine Verbindung zwischen zwei Ebenen liegt. <span class="pruefen">Bildinhalt LoG 350 aus der Folie gedeutet, Beschriftung fehlt</span>

??? punkt "An Wand, Träger und Stütze lässt sich die LoG-Stufe ohne Beschriftung bestimmen."
    ![Wand mit Öffnung in vier Stufen: LoG 100 als Drahtgitter, LoG 200 als Körper mit Öffnung, LoG 350 mit Sturz und Rahmen, LoG 400/500 mit einzelnen Steinen und Bewehrung.](bilder/09-uebung-wand.png "Deck 050, Folie 21")

    ![Stahlbetonträger in vier Stufen: LoG 100 als einfacher Körper, LoG 200 mit Querschnittsform, LoG 350 mit Aussparungen und Einbauteilen, LoG 400 mit Bewehrung.](bilder/09-uebung-traeger.png "Deck 050, Folie 23")

    ![Stütze in vier Stufen: LoG 100 als Quader, LoG 200 mit Konsole, LoG 350 mit Einbauteilen, LoG 400 mit Bewehrung.](bilder/09-uebung-stuetze.png "Deck 050, Folie 24")

    Deck 050, Folien 18 bis 24, und Deck 999, Folien 5 bis 12, üben das Bestimmen der Stufe an Bauteilbildern. Drei Merkmale helfen dabei. Erstens: Ist das Bauteil nur ein Platzhalter oder hat es seine endgültige Form? Zweitens: Sind Öffnungen, Aussparungen und Einbauteile vorhanden? Drittens: Sind Bewehrung, einzelne Schichten oder einzelne Steine modelliert? Ein Platzhalter spricht für LoG 100. Eine erkennbare Form mit ungefähren Maßen spricht für LoG 200. Aussparungen und abgestimmte Einbauteile sprechen für LoG 300 oder 350. Bewehrung und Einzelteile sprechen für LoG 400.

??? punkt "Eine Stufenzahl beschreibt eine Detaillierungsstufe, aber keinen Informationsbedarf."
    Die Angabe „LOD 300“ sagt nicht, welche Merkmale eine Tür tragen muss. Zwei Büros lesen dieselbe Stufe deshalb unterschiedlich. Viele deutsche AIA verwenden trotzdem LOD-Stufen. Ergänzen Sie diese Stufen immer um eine LOIN-Angabe mit Merkmalliste je Anwendungsfall.

??? punkt "Die Skalen sind in der europäischen Normung Geschichte, die Fragen dahinter nicht."
    BIM 2, Vorlesung 04, Folie 16, ordnet die bekannten Skalen der DIN EN ISO 7817-1 zu:

    | Begriff | Herkunft | Was die Zahl ausdrückt | Stand heute | Entsprechung in DIN EN ISO 7817-1 |
    | --- | --- | --- | --- | --- |
    | LOD 100–500 (Level of Development) | USA, AIA G202 und BIMForum LOD Specification; Ursprung in der Mengenermittlung aus 3D-Modellen | eine Zahl für Detaillierung und Verlässlichkeit zusammen; LOD 500 wird oft als „as built“ missverstanden | in den USA weiter gepflegt, in der europäischen Normung nicht übernommen, in Verträgen noch verbreitet | keine direkte; aufgeteilt in Detaillierung (6.2.2) und Metadaten Status und Zuverlässigkeit (6.1) |
    | LOD / LOI (Level of Detail / Information) | Vereinigtes Königreich, PAS 1192-2:2013 „level of model definition“ | geometrische Detailtiefe und Informationsumfang getrennt | PAS 1192-2 durch ISO 19650 ersetzt | geometrische Informationen (6.2) und Informationsgehalt (6.3.3) |
    | LoG / LoI (Level of Geometry / Information) | Deutschland, unter anderem BIM4INFRA2020 und Masterplan BIM Bundesfernstraßen | Geometrie und Information getrennt, je Leistungsphase in Tabellen | in vielen deutschen AIA und Musterdokumenten weiter in Gebrauch | geometrische und alphanumerische Informationen, ohne die Bedingungen und ohne Dokumentation |
    | LOA 10–50 (Level of Accuracy) | USA, USIBD Level of Accuracy Specification (Bestandserfassung) | Mess- und Darstellungsgenauigkeit, zum Beispiel LOA 30 etwa 15 mm | für Aufmaß und Punktwolken weiter gebräuchlich (Seite 14) | Lage (6.2.4) mit Toleranz und Genauigkeit als Metadaten (6.1); keine Skala |

    Steht in AIA oder Vertrag „LOD 300“ oder „LoG 3 / LoI 3“, ist die Zuordnung zur Informationsbedarfstiefe zu vereinbaren: Anwendungsziel, Meilenstein, Objekt und drei Informationsarten. Sonst bleibt die Anforderung nicht prüfbar. „LOD 300“ in AIA ist nicht prüfbar. „Zum Meilenstein DD1: Tür als Volumen in der Wandöffnung, mit Türnummer, Brandschutzanforderung und Feuerwiderstand“ ist prüfbar (Folie 15).

## 3 LOIN im Projekt: Außenwand der Grundschule {data-zeit="70" data-art="Inhalt"}

??? punkt "Eine LOIN-Festlegung lässt sich für ein Bauteil über alle Meilensteine durchspielen."
    Das Beispiel ist eine Ergänzung. Es zeigt eine LOIN-Festlegung für die Außenwand des Klassentrakts im Lehrprojekt Grundschule mit Sporthalle. Der Klassentrakt hat ein Erdgeschoss und ein Obergeschoss. Für das Beispiel wird eine tragende Außenwand mit Wärmedämmverbundsystem angenommen. Die Meilensteine folgen Tabelle 4 der Arbeitshilfe LOIN-Konzept des Bundes. Der Meilenstein Bau- und Montageplanung (LPH 8.1) fehlt im Beispiel, weil die Objektplanung für die Wand kein Montagemodell liefert.

    Jede Spalte beantwortet zuerst die vier Fragen aus Schritt 1: warum, wann, wer und was. Erst danach folgen Geometrie, Alphanumerik und Dokumentation aus Schritt 2. Die LOG-Stufen in Klammern folgen Tabelle 6 der Arbeitshilfe und sind nur eine Hilfe zur Verständigung. Für die Alphanumerik nennt das Beispiel wie die Arbeitshilfe keine Stufen, sondern Merkmale.

??? punkt "Schritt 1 legt für jeden Meilenstein Zweck, Akteure und Objekt fest."
    | | Vorplanung (LPH 1–2) | Entwurfsplanung (LPH 3–4) | Ausführungsplanung (LPH 5–7) | Übergabe an den Betrieb (LPH 8.2) |
    | --- | --- | --- | --- | --- |
    | Anwendungsziel | Kostenschätzung, Variantenvergleich | Kostenberechnung, Wärmeschutznachweis, Koordination mit dem Tragwerk | Ausschreibung und Werkplanung, Kollisionsprüfung mit der TGA | Bewirtschaftung und Instandhaltung |
    | liefert | Objektplanung | Objektplanung | Objektplanung | ausführende Firma über die Objektplanung |
    | empfängt | Kostenplanung des Auftraggebers | BIM-Koordination, Tragwerksplanung, Bauphysik | BIM-Koordination, Ausschreibende, TGA-Planung | Betreiber |
    | Objekt | Außenwand (IfcWall), Kostengruppe 330 | Außenwand (IfcWall), Kostengruppe 331 | Außenwand (IfcWall), Kostengruppen 331 und 335 | Außenwand (IfcWall) |

??? punkt "Schritt 2 beschreibt je Meilenstein Geometrie, Alphanumerik und Dokumentation."
    | | Vorplanung (LPH 1–2) | Entwurfsplanung (LPH 3–4) | Ausführungsplanung (LPH 5–7) | Übergabe an den Betrieb (LPH 8.2) |
    | --- | --- | --- | --- | --- |
    | Geometrie (LOG) | Wand als einfacher Körper mit grober Dicke, Öffnungen schematisch, Lage absolut, 3D (100) | Wand typgerecht mit Dicke, Öffnungen und Lage, Mengen auswertbar (200) | ausführungsreif mit Schichten, Anschlüssen an Fenster und Decke, Aussparungen für die TGA abgestimmt (300) | in Dimension, Form und Lage wie gebaut (500) |
    | Identifikation | Name, Geschoss, Kostengruppe | zusätzlich Wandtyp | zusätzlich Position im Leistungsverzeichnis | zusätzlich Anlagen- oder Bauteilnummer des Betreibers |
    | Informationsgehalt (LOI) | IsExternal, LoadBearing, Basismengen NetSideArea und NetVolume | zusätzlich FireRating (soll), ThermalTransmittance (soll), Material der tragenden Schicht | zusätzlich Dämmstoff, Putzsystem, FireRating (ist) | zusätzlich Hersteller, Gewährleistung bis, Prüf- und Wartungsintervall |
    | Dokumentation | keine | Regeldetail Wandaufbau | Werkpläne, Leistungsbeschreibung | Abnahmeprotokoll, Produktdatenblätter |
    | Prüfung | Basismengen bei jeder Außenwand vorhanden | Merkmale vorhanden und Werte im vereinbarten Format | Kollisionsfreiheit mit der TGA, Merkmale vollständig | Abgleich mit dem Bestand, Daten für das AIM vollständig |

    Die Merkmalnamen stammen aus den Property Sets `Pset_WallCommon` und `Qto_WallBaseQuantities` des IFC-Standards. Seite 11 behandelt diese Property Sets.

??? punkt "Das Beispiel zeigt drei Regeln für jede LOIN-Festlegung."
    Erstens wächst die Information nicht gleichmäßig. Die Wand braucht für die Kostenschätzung kaum Geometrie, aber zuverlässige Basismengen. Ohne Basismengen im IFC-Export scheitert die Mengenermittlung, auch wenn die Wand geometrisch richtig modelliert ist (Seite 16).

    Zweitens bestimmt der Empfänger den Bedarf. Die Bauphysik braucht den Wärmedurchgangskoeffizienten, die Kostenplanung braucht ihn nicht. Jeder Merkmalwunsch braucht deshalb einen Empfänger in der Zeile „empfängt“.

    Drittens ist jede Zelle prüfbar formuliert. Statt „LOD 300“ steht dort zum Beispiel: „Zum Meilenstein Entwurfsplanung trägt jede Außenwand die Merkmale IsExternal, LoadBearing, FireRating und ThermalTransmittance mit Wert.“ Auf Seite 12 wird aus diesem Satz eine IDS-Regel.

## 4 Modellierungsrichtlinie und Unsicherheit {data-zeit="80" data-art="Inhalt"}

??? punkt "Die Modellierungsrichtlinie legt fest, wie ein Bauteil modelliert wird."
    Sie regelt Geschosszuordnung, Bauteilklasse, Benennung und Aufteilung von Bauteilen. Ein Beispiel ist die Regel, dass Wände geschossweise getrennt werden. Ohne diese Regel ergibt die Mengenermittlung je Geschoss falsche Werte.

    ![Deckblatt des Leitfadens für die BIM-Modellierung in Revit, Version 1.04, des Büros mayarchitekten ebner hofmann.](bilder/09-leitfaden-modellierung.jpg)

    Viele Büros führen eine eigene Modellierungsrichtlinie. Die Abbildung zeigt das Beispiel eines Architekturbüros. Die Richtlinie eines Projekts geht der Büroregel vor, wenn der BAP das festlegt.

??? punkt "Es gibt allgemeine, bürospezifische und projektspezifische Modellierungsrichtlinien."
    Allgemeine Modellierungsrichtlinien stammen von Softwarefirmen, Verbänden und Organisationen. Bürospezifische Richtlinien gelten im eigenen Büro. Auftraggeber- oder projektspezifische Richtlinien gelten für ein Projekt. Für die Zusammenarbeit mit externen Planungspartnern gibt es noch keine allgemeingültige Modellierungsrichtlinie. Eine Modellierungsrichtlinie regelt typischerweise die Benennung der Elemente, den Schichtenaufbau, Parametrik und Property Sets, die Modellierungstiefe (LOG) und den Datenaustausch (IFC). Die Richtlinie erstellt und schreibt die BIM-Koordination fort (Deck 050, Folien 25 und 26; Deck 020, Folie 36).

??? punkt "Ein Bauteil wird nur so genau dargestellt, wie die Planung entschieden ist."
    Ein hoch detailliertes Bauteil erweckt den Eindruck einer festgelegten Planung. Wenn der Wandaufbau noch offen ist, sollte die Wand keine Schichten zeigen. Andernfalls übernehmen Beteiligte Annahmen als feste Planung.

??? punkt "Die Unsicherheit eines Bauteils wird im Modell als Merkmal gekennzeichnet."
    DIN EN ISO 7817-1 verlangt in Abschnitt 6.1, dass Status, Toleranz, Genauigkeit und Zuverlässigkeit über Metadaten verwaltet werden. Manche Projekte verwenden dafür ein Merkmal „Planungsstand“ mit den Werten „Annahme“ und „abgestimmt“. Der Empfänger erkennt damit, welchen Werten er vertrauen kann. Die Regel gehört in die Modellierungsrichtlinie.

??? punkt "In der Praxis bleibt oft unklar, wie tief modelliert wird."
    Typische Fragen sind: Wird die Fase am Betonfertigteil modelliert? Werden Bewehrungseisen und Körbe modelliert? Werden PE-Folie und Abdichtungsfolien modelliert? Werden alle Aussparungen und Schlitze modelliert? Wo liegt die Schnittstelle zwischen Autorenprogramm und AVA-Software? Büros und Anwender müssen solche Fragen oft selbst in Pilotprojekten klären. Hilfreich sind Schulungsvideos mit Best-Practice-Beispielen und mehr Klarheit in den Normen.

    Eine Frage ist eindeutig zu beantworten: Alle Schlitze und Durchbrüche werden modelliert und sind damit im Modell verortet (Deck 050, Folie 27).

??? punkt praxis "Praxisproblem: Die AIA verlangt LOD 300, der BAP übernimmt die Zahl ohne Merkmalliste."
    **Befund.** Zum Ende der Leistungsphase 3 importiert die Kostenplanung das Modell in NOVA AVA. Die Wände tragen keine Kostengruppe nach DIN 276, und die Zuordnung zu Kostenelementen scheitert. Das Büro verweist darauf, dass das Modell LOD 300 erfüllt.

    **Ursache.** Weder AIA noch BAP haben festgelegt, welche Merkmale für den Anwendungsfall Kostenermittlung nötig sind. Die Stufenzahl ließ beide Lesarten zu.

    **Abhilfe.** Der BAP ergänzt jede LOD-Angabe der AIA um eine LOIN-Tabelle je Anwendungsfall. Ein Testimport in NOVA AVA vor dem Meilenstein zeigt fehlende Merkmale rechtzeitig.

## Übung 09: LOG bestimmen und LOIN festlegen {.uebung data-zeit="95" data-art="Übung" data-dauer="ca. 50 min, Einzelarbeit"}

Die Übung prüft die Lernziele 1.4 und 3.1. Für Teil c nutzen Sie Plannerly oder eine Tabellenkalkulation.

??? punkt "Material: acht Bauteilbeschreibungen"
    1. Außenwand als Quader mit 30 cm Dicke, Lage exakt, ohne Schichten.
    2. Fenster als Öffnung mit ungefährer Größe, Lage noch verschiebbar.
    3. Betontreppe mit exakter Stufenanzahl, Laufbreite und Podest, ohne Bewehrung.
    4. Lüftungskanal als Volumenkörper „Platzhalter Technik“ im Schacht.
    5. Stahlstütze HEB 200 mit Fußplatte, Ankerbolzen und Schweißnähten.
    6. Innentür mit Zarge, Türblatt und Beschlag, Anschlagrichtung festgelegt.
    7. Geschossdecke mit festgelegter Dicke, Aussparungen für Schächte noch nicht modelliert.
    8. Außenwand mit Schichten aus Beton, Dämmung und Putz sowie modelliertem Fensteranschluss.

    <span class="pruefen">Die Übung aus Deck 050 nutzt Abbildungen. Abbildungen aus Deck 050 können die Beschreibungen ergänzen.</span>

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Bestimmen Sie für die acht Bauteilbeschreibungen die Detaillierungsstufe der Geometrie (LOG) nach den Stufen des BIMForum. | Acht Zuordnungen mit Stufe |
| b | Begründen Sie bei Bauteil 7, warum die Stufe nicht höher liegt. | Ein Satz mit dem fehlenden Inhalt |
| c | Legen Sie in Plannerly für die Bauteilklasse Innentür eine LOIN-Anforderung für das Anwendungsziel Brandschutznachweis zum Meilenstein „Ende Leistungsphase 4“ an. | Ein Eintrag mit Anwendungsziel, Meilenstein, Akteuren, Geometrie und drei Merkmalen |
| d | Nennen Sie ein Merkmal aus Teil c, das eine LOD-Angabe nicht festlegt. | Ein Merkmal mit Begründung |

??? punkt loesung "Musterlösung"
    **Teil a.** Die Zuordnung ist eine Einschätzung. Eine Abweichung um eine Stufe ist vertretbar, wenn die Begründung stimmt.

    | Nr. | Bauteil | LOG |
    | --- | --- | --- |
    | 1 | Außenwand als Quader, Lage exakt | 300 |
    | 2 | Fenster mit ungefährer Größe | 200 |
    | 3 | Betontreppe ohne Bewehrung | 300 |
    | 4 | Lüftungskanal als Platzhalter | 100 |
    | 5 | Stahlstütze mit Fußplatte und Ankerbolzen | 400 |
    | 6 | Innentür mit Zarge und Beschlag | 400 |
    | 7 | Decke ohne Aussparungen | 300 |
    | 8 | Außenwand mit Schichten und Anschluss | 400, mit Bezug auf den Fensteranschluss auch 350 |

    **Teil b.** Die Decke liegt nicht höher als LOG 300, weil die Aussparungen für die Schächte fehlen. Die Abstimmung mit der Technischen Gebäudeausrüstung (TGA) ist damit nicht abgebildet.

    **Teil c.** Erwarteter Eintrag:

    | Angabe | Inhalt |
    | --- | --- |
    | Anwendungsziel | Brandschutznachweis |
    | Meilenstein | Ende Leistungsphase 4 |
    | Akteure | Objektplanung liefert, Brandschutzplanung empfängt |
    | Geometrie | Lage und lichtes Öffnungsmaß festgelegt, Darstellung vereinfacht |
    | Merkmale | FireRating, SelfClosing, IsExternal aus Pset_DoorCommon |

    **Teil d.** Das Merkmal FireRating legt eine LOD-Angabe nicht fest. Die LOD-Stufe sagt nur, dass Informationen vorhanden sein sollen, aber nicht, welche.

    **Bewertung.** Teil a ergibt 8 Punkte, je richtige Zuordnung 1 Punkt. Teil b ergibt 1 Punkt. Teil c ergibt 5 Punkte, je 1 Punkt für Anwendungsziel, Meilenstein, Akteure, Geometrie und Merkmale. Teil d ergibt 1 Punkt. Die Übung ist ab 9 von 15 Punkten bestanden.

    **Häufiger Fehler in Teil a.** Studierende stufen Bauteil 1 als LOG 400 ein, weil die Dicke exakt ist. Die exakte Dicke allein ergibt LOG 300. Für LOG 400 fehlen Schichten und Anschlüsse.
