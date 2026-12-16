---
title: "Informationstiefe: LOIN, LOG, LOI und LOD"
teil: B
teil_titel: "Ziele, Anwendungsfälle und Informationsmanagement"
seite: 9
ue: 3
foundation: {termin: 2, praesenz: 60, selbststudium: 35, hinweis: "Übung 09 auf ca. 45 min gekürzt"}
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
  - {start: 10, dauer: 65, titel: Inhalt}
  - {start: 75, dauer: 50, titel: Übung 09, art: uebung}
  - {start: 125, dauer: 10, titel: Quiz}
quiz_zeit: 125
quiz:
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
  - {begriff: LOIN, text: "Level of Information Need, deutsch Informationsbedarfstiefe. Nach DIN EN ISO 7817-1, 3.5, eine Vorgabe, die Umfang und Tiefe der Information definiert."}
  - {begriff: Anwendungsziel, text: "Zweck, für den eine Information bereitgestellt wird. Das Anwendungsziel entspricht dem Anwendungsfall nach Seite 05."}
  - {begriff: Gliederungsstruktur, text: "Aufteilung eines Projekts in Objekte, zum Beispiel in Bauteilklassen oder Räume. Sie legt fest, wofür eine LOIN-Angabe gilt."}
  - {begriff: LOD, text: "Level of Development. Stufenmodell des BIMForum von 100 bis 500, das Geometrie und Information zu einer Stufenzahl zusammenfasst."}
  - {begriff: LOG, text: "Level of Geometry. Praxisbezeichnung für die Geometrie-Komponente von LOIN, oft mit Detaillierungsstufen von 100 bis 500."}
  - {begriff: LOI, text: "Level of Information. Praxisbezeichnung für die Alphanumerik-Komponente von LOIN, also Merkmale mit Werten."}
  - {begriff: Modellierungsrichtlinie, text: "Projektdokument mit Regeln, wie Bauteile modelliert, benannt, klassifiziert und Geschossen zugeordnet werden."}
quellen:
  - {text: "DIN EN ISO 7817-1:2024-11: Bauwerksinformationsmodellierung – Informationsbedarfstiefe – Teil 1: Konzepte und Grundsätze (ISO 7817-1:2024), ersetzt DIN EN 17412-1:2021-06. Genutzt: Einleitung, Abschnitte 3.5, 5, 6 und 7, Bilder 1 und 8 als eigene Nachzeichnung", url: "https://www.dinmedia.de/de/norm/din-en-iso-7817-1/382382712"}
  - {text: "DIN Media: DIN EN 17412-1:2021-06, zurückgezogen, ersetzt durch DIN EN ISO 7817-1:2024-11", url: "https://www.dinmedia.de/en/standard/din-en-17412-1/327868247"}
  - {text: "BIMForum: Level of Development Specification 2013 (Nachdruck, mit Entstehungsgeschichte ab AIA E202-2008)", url: "https://bimforum.org/wp-content/uploads/2022/06/BIMForum_LOD_2013_reprint.pdf"}
  - {text: "Bauen digital Schweiz / buildingSMART Switzerland: Level of Information Need – Grundlagen, Januar 2024 (Kapitel 7 bis 9 und 14; bezieht sich auf die Vorgängernorm SN EN 17412-1:2020)"}
  - {text: "Bauen digital Schweiz / buildingSMART Switzerland: Level of Information Need – Hochbau – Anwendung, Januar 2024 (Kapitel 5 bis 7, Elementkatalog Innenwand Ortbeton, Tabelle Architektur S. 43), Lizenz CC BY-NC-SA 4.0"}
  - {text: "BIMForum: Level of Development (LOD) Specification", url: "https://bimforum.org/resource/lod-level-of-development-lod-specification/", pruefen: "aktuelle Ausgabe zu prüfen"}
  - {text: "Deck 050 Detaillierungsgrade (Version 01.2, 24.01.2025)"}
  - {text: "Plannerly, Modul Scope", url: "https://plannerly.com/", pruefen: "Menübezeichnungen und kostenfreier Funktionsumfang zu prüfen"}
---

## Einstieg: Wie genau ist genau genug? {data-zeit="0" data-art="Einstieg"}

??? punkt "Ein Modell enthält die Informationen, die zu einem Zeitpunkt für einen Zweck nötig sind."
    Ein Wettbewerbsmodell zeigt eine Außenwand als einfachen Körper. Ein Ausführungsmodell zeigt dieselbe Wand mit Schichten und Anschlüssen. Beide Modelle sind für ihren Zweck richtig. Fehler entstehen, wenn ein Beteiligter vom Modell mehr erwartet, als vereinbart wurde.

??? punkt "Im Modell arbeiten Sie immer im Maßstab 1:1. An die Stelle des Maßstabs tritt die Detaillierung."
    Ein Modell enthält am Anfang keine Informationen, es ist ein „weißer Raum“. In der 2D-Planung bestimmte der Maßstab, wie viel ein Plan zeigt. Einen Maßstab für die Informationsdichte gibt es nach HOAI nicht. Er wurde mit dem geometrischen Maßstab verbunden und vom Planer selbst festgelegt oder vom Auftraggeber vorgegeben. Für die Detaillierung von Geometrie, Information und Koordination gibt es weltweit noch unterschiedliche Begriffe (Deck 050, Folie 4).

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

## 2 LOG, LOI und LOD in der Praxis {data-zeit="35" data-art="Inhalt"}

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

??? punkt "LOD fasst Geometrie und Information zu einer Stufenzahl zusammen."
    LOD steht für Level of Development. Die LOD-Spezifikation des BIMForum definiert die Stufen 100, 200, 300, 350, 400 und 500. Die Stufe 350 ergänzt die Anschlüsse zu anderen Gewerken. Die Stufe 500 bezeichnet ein auf der Baustelle geprüftes Bauteil.

    | Stufe | Geometrie | Beispiel Betontreppe |
    | --- | --- | --- |
    | 100 | Volumen oder Symbol, Lage ungefähr | Quader im Treppenhaus |
    | 200 | Größe, Form und Lage ungefähr | Lauf mit Podest, Steigung geschätzt |
    | 300 | Größe, Form und Lage festgelegt | Lauf mit exakter Stufenanzahl und Laufbreite |
    | 400 | zusätzlich Angaben für Herstellung und Montage | Bewehrung, Auflager, Fugen |

??? punkt "Neben LOG und LOI ist der Koordinationsstand eines Bauteils (LoC) bedeutend."
    LoC steht für Level of Coordination. In vielen Dokumentationen ist der Koordinationsstand nicht Teil des LOD. Für einen klaren Leistungsstand im BIM-Prozess kann er aber bedeutend sein: Ein Bauteil ist erst dann belastbar, wenn es mit den anderen Fachmodellen abgestimmt ist (Deck 050, Folien 8 und 9). Die Stufe 350 des BIMForum greift diesen Gedanken auf. Das Schweizer Verständigungspapier kennt keine Stufe 350, weil es die Koordination voraussetzt (Deck 050, Folie 16).

??? punkt "Eine Stufenzahl beschreibt eine Detaillierungsstufe, aber keinen Informationsbedarf."
    Die Angabe „LOD 300“ sagt nicht, welche Merkmale eine Tür tragen muss. Zwei Büros lesen dieselbe Stufe deshalb unterschiedlich. Viele deutsche AIA verwenden trotzdem LOD-Stufen. Ergänzen Sie diese Stufen immer um eine LOIN-Angabe mit Merkmalliste je Anwendungsfall.

## 3 Modellierungsrichtlinie und Unsicherheit {data-zeit="60" data-art="Inhalt"}

??? punkt "Die Modellierungsrichtlinie legt fest, wie ein Bauteil modelliert wird."
    Sie regelt Geschosszuordnung, Bauteilklasse, Benennung und Aufteilung von Bauteilen. Ein Beispiel ist die Regel, dass Wände geschossweise getrennt werden. Ohne diese Regel ergibt die Mengenermittlung je Geschoss falsche Werte.

    ![Deckblatt des Leitfadens für die BIM-Modellierung in Revit, Version 1.04, des Büros mayarchitekten ebner hofmann.](bilder/09-leitfaden-modellierung.jpg)

    Viele Büros führen eine eigene Modellierungsrichtlinie. Die Abbildung zeigt das Beispiel eines Architekturbüros. Die Richtlinie eines Projekts geht der Büroregel vor, wenn der BAP das festlegt.

??? punkt "Es gibt allgemeine, bürospezifische und projektspezifische Modellierungsrichtlinien."
    Allgemeine Modellierungsrichtlinien stammen von Softwarefirmen, Verbänden und Organisationen. Bürospezifische Richtlinien gelten im eigenen Büro. Auftraggeber- oder projektspezifische Richtlinien gelten für ein Projekt. Für die Zusammenarbeit mit externen Planungspartnern gibt es noch keine allgemeingültige Modellierungsrichtlinie. Eine Modellierungsrichtlinie regelt typischerweise die Benennung der Elemente, den Schichtenaufbau, Parametrik und Property Sets, die Modellierungstiefe (LOG) und den Datenaustausch (IFC). Die Richtlinie erstellt und schreibt die BIM-Koordination fort (Deck 050, Folien 25 und 26; Deck 020, Folie 36).

??? punkt "Ein Bauteil wird nur so genau dargestellt, wie die Planung entschieden ist."
    Ein hoch detailliertes Bauteil erweckt den Eindruck einer festgelegten Planung. Wenn der Wandaufbau noch offen ist, sollte die Wand keine Schichten zeigen. Andernfalls übernehmen Beteiligte Annahmen als feste Planung.

??? punkt "Die Unsicherheit eines Bauteils kennzeichnen Sie im Modell als Merkmal."
    DIN EN ISO 7817-1 verlangt in Abschnitt 6.1, dass Status, Toleranz, Genauigkeit und Zuverlässigkeit über Metadaten verwaltet werden. Manche Projekte verwenden dafür ein Merkmal „Planungsstand“ mit den Werten „Annahme“ und „abgestimmt“. Der Empfänger erkennt damit, welchen Werten er vertrauen kann. Die Regel gehört in die Modellierungsrichtlinie.

??? punkt "In der Praxis bleibt oft unklar, wie tief modelliert wird."
    Typische Fragen sind: Wird die Fase am Betonfertigteil modelliert? Werden Bewehrungseisen und Körbe modelliert? Werden PE-Folie und Abdichtungsfolien modelliert? Werden alle Aussparungen und Schlitze modelliert? Wo liegt die Schnittstelle zwischen Autorenprogramm und AVA-Software? Büros und Anwender müssen solche Fragen oft selbst in Pilotprojekten klären. Hilfreich sind Schulungsvideos mit Best-Practice-Beispielen und mehr Klarheit in den Normen.

    Eine Frage ist eindeutig zu beantworten: Alle Schlitze und Durchbrüche werden modelliert und sind damit im Modell verortet (Deck 050, Folie 27).

??? punkt praxis "Praxisproblem: Die AIA verlangt LOD 300, der BAP übernimmt die Zahl ohne Merkmalliste."
    **Befund.** Zum Ende der Leistungsphase 3 importiert die Kostenplanung das Modell in NOVA AVA. Die Wände tragen keine Kostengruppe nach DIN 276, und die Zuordnung zu Kostenelementen scheitert. Das Büro verweist darauf, dass das Modell LOD 300 erfüllt.

    **Ursache.** Weder AIA noch BAP haben festgelegt, welche Merkmale für den Anwendungsfall Kostenermittlung nötig sind. Die Stufenzahl ließ beide Lesarten zu.

    **Abhilfe.** Der BAP ergänzt jede LOD-Angabe der AIA um eine LOIN-Tabelle je Anwendungsfall. Ein Testimport in NOVA AVA vor dem Meilenstein zeigt fehlende Merkmale rechtzeitig.

## Übung 09: LOG bestimmen und LOIN festlegen {.uebung data-zeit="75" data-art="Übung" data-dauer="ca. 50 min, Einzelarbeit"}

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
