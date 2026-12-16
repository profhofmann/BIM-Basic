---
title: "Informationstiefe: LOIN, LOD, LoG und LoI"
teil: B
teil_titel: "Ziele, Anwendungsfälle und Informationsmanagement"
seite: 9
ue: 3
foundation: {termin: 2, praesenz: 65, selbststudium: 35, hinweis: "Übung 09 auf ca. 45 min gekürzt"}
einleitung: >-
  Ein Bauteil braucht im Vorentwurf andere Informationen als in der Ausführungsplanung.
  Diese Einheit zeigt, wie Sie die erforderliche Informationstiefe je Zweck, Meilenstein und Beteiligtem festlegen.
  Sie lernen, warum eine einzelne LOD-Zahl dafür nicht ausreicht.
zeichnung: abb/09-log-stufen.svg
lernziele:
  - {lo: "1.4", text: "die Begriffe LOIN, LOD, LoG und LoI voneinander abgrenzen."}
  - {lo: "1.4", text: "den LoG-Reifegrad eines Bauteils anhand seiner Beschreibung bestimmen."}
  - {lo: "3.1", text: "für ein Bauteil eine LOIN-Anforderung mit Zweck, Meilenstein, Beteiligten und Informationsumfang formulieren."}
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
      - {text: "LOIN legt fest, welche Informationen ein Beteiligter zu einem Meilenstein für einen Zweck benötigt.", richtig: true, rueck: "LOIN geht vom Bedarf aus und umfasst geometrische Informationen, alphanumerische Informationen und Dokumentation."}
      - {text: "LOIN ist eine Skala von 100 bis 500 für die Modellgenauigkeit.", rueck: "Diese Skala stammt aus der LOD-Spezifikation des BIMForum. LOIN arbeitet ohne feste Stufen."}
      - {text: "LOIN beschreibt ausschließlich die geometrische Detaillierung eines Bauteils.", rueck: "Die Geometrie ist nur ein Teil. LOIN umfasst zusätzlich alphanumerische Informationen und Dokumentation."}
  - lo: "1.4"
    frage: Eine Außenwand ist als einschichtiger Körper mit endgültiger Dicke und Lage modelliert. Schichten und Anschlüsse fehlen. Welcher LoG-Reifegrad trifft am ehesten zu?
    antworten:
      - {text: "LoG 100", rueck: "LoG 100 entspricht einem Volumen oder Symbol ohne festgelegte Abmessungen."}
      - {text: "LoG 300", richtig: true, rueck: "Größe, Lage und Form sind festgelegt. Der Schichtaufbau ist noch nicht modelliert."}
      - {text: "LoG 400", rueck: "LoG 400 setzt Informationen für Herstellung und Montage voraus, etwa Schichten und Anschlüsse."}
  - lo: "1.4"
    frage: Was unterscheidet LoI von LoG?
    antworten:
      - {text: "LoI beschreibt die alphanumerischen Informationen eines Bauteils, LoG die geometrische Darstellung.", richtig: true, rueck: "Eine Tür kann geometrisch einfach dargestellt sein und trotzdem Brandschutzklasse und Hersteller tragen."}
      - {text: "LoI ist eine andere Abkürzung für LoG.", rueck: "Beide Begriffe bezeichnen verschiedene Inhalte: Information und Geometrie."}
      - {text: "LoI gilt nur im Betrieb, LoG nur in der Planung.", rueck: "Beide Begriffe gelten in allen Phasen. Die Anforderungen ändern sich je Meilenstein."}
  - lo: "3.1"
    frage: Warum reicht die Vorgabe „Modell in LOD 300“ in einer AIA nicht aus?
    antworten:
      - {text: "Die Vorgabe nennt weder Zweck noch Merkmale. Ein Bauteil benötigt für verschiedene Anwendungsfälle unterschiedliche Informationen.", richtig: true, rueck: "LOIN verlangt die Angabe je Anwendungsfall, Meilenstein und Bauteilklasse."}
      - {text: "LOD 300 ist in Deutschland nicht zulässig.", rueck: "Es gibt kein Verbot. Die Vorgabe ist nur zu ungenau, um prüfbar zu sein."}
      - {text: "LOD 300 ist für jede Leistungsphase zu hoch.", rueck: "Die Höhe der Stufe ist nicht das Problem. Es fehlt die Bindung an Zweck und Merkmale."}
  - lo: "3.1"
    frage: Welcher Inhalt gehört in eine Modellierungsrichtlinie?
    antworten:
      - {text: "Regeln zur Geschosszuordnung, zur Bauteilklasse und zur Benennung von Bauteilen.", richtig: true, rueck: "Die Modellierungsrichtlinie legt fest, wie modelliert wird, damit Auswertungen zuverlässig sind."}
      - {text: "Das Honorar der Fachplaner.", rueck: "Das Honorar regelt der Vertrag."}
      - {text: "Die BIM-Ziele des Auftraggebers.", rueck: "BIM-Ziele stehen in der AIA. Die Modellierungsrichtlinie setzt sie technisch um."}
begriffe:
  - {begriff: LOIN, text: "Level of Information Need. Festlegung, welche Informationen ein Beteiligter zu einem Meilenstein für einen Zweck benötigt."}
  - {begriff: LOD, text: "Level of Development. Stufenmodell des BIMForum von 100 bis 500, das Geometrie und Information zu einem Reifegrad zusammenfasst."}
  - {begriff: LoG, text: "Level of Geometry. Geometrischer Detaillierungsgrad eines Bauteils."}
  - {begriff: LoI, text: "Level of Information. Umfang der alphanumerischen Informationen eines Bauteils, also Merkmale mit Werten."}
  - {begriff: Modellierungsrichtlinie, text: "Projektdokument mit Regeln, wie Bauteile modelliert, benannt, klassifiziert und Geschossen zugeordnet werden."}
quellen:
  - {text: "DIN EN ISO 7817-1: Bauwerksinformationsmodellierung – Informationsbedarfstiefe – Teil 1: Konzepte und Grundsätze", url: "https://www.dinmedia.de/de/norm/din-en-iso-7817-1/382382712", pruefen: "Ausgabedatum und Nachfolge von DIN EN 17412-1 zu prüfen"}
  - {text: "BIMForum: Level of Development (LOD) Specification", url: "https://bimforum.org/resource/lod-level-of-development-lod-specification/", pruefen: "aktuelle Ausgabe zu prüfen"}
  - {text: "Deck 050 Detaillierungsgrade (Version 01.2, 24.01.2025)"}
  - {text: "Plannerly, Modul Scope", url: "https://plannerly.com/", pruefen: "Menübezeichnungen und kostenfreier Funktionsumfang zu prüfen"}
---

## Einstieg: Wie genau ist genau genug? {data-zeit="0" data-art="Einstieg"}

??? punkt "Ein Modell enthält die Informationen, die zu einem Zeitpunkt für einen Zweck nötig sind."
    Ein Wettbewerbsmodell zeigt eine Außenwand als einfachen Körper. Ein Ausführungsmodell zeigt dieselbe Wand mit Schichten und Anschlüssen. Beide Modelle sind für ihren Zweck richtig. Fehler entstehen, wenn ein Beteiligter vom Modell mehr erwartet, als vereinbart wurde.

??? punkt "Zu wenig Information verhindert eine Auswertung, zu viel Information kostet Planungszeit."
    Die Tragwerksplanung braucht in der Entwurfsplanung keine Türbeschläge. Wenn das Architekturbüro sie trotzdem modelliert, steigen Aufwand und Dateigröße. Fehlt dagegen die Angabe „tragend“ an einer Wand, kann die Tragwerksplanung das Modell nicht filtern.

??? punkt "Die Informationstiefe wird vor Planungsbeginn vereinbart."
    Die Vereinbarung steht in der AIA und wird im BAP konkretisiert. Seite 06 und Seite 07 behandeln diese Dokumente. Diese Seite liefert die Begriffe, mit denen Sie die Informationstiefe beschreiben.

## 1 LOD, LoG und LoI in der Praxis {data-zeit="10" data-art="Inhalt"}

??? punkt "LoG beschreibt die geometrische Detaillierung eines Bauteils."
    ![Außenwand im Schnitt in vier Stufen: LoG 100 als gestricheltes Volumen, LoG 200 mit ungefährer Dicke, LoG 300 mit festgelegter Dicke und Öffnung, LoG 400 mit Schichten und Fensteranschluss.](abb/09-log-stufen.svg){.abb}

    Die Stufen reichen von einer symbolischen Darstellung bis zur montagefertigen Geometrie. Bei LoG 100 steht nur ein Volumen fest. Bei LoG 400 sind Schichten und Anschlüsse modelliert.

??? punkt "LoI beschreibt die alphanumerischen Informationen eines Bauteils."
    Alphanumerische Informationen sind Merkmale mit Werten, zum Beispiel die Feuerwiderstandsklasse F90 oder der Wärmedurchgangskoeffizient 0,24 W/(m²K). LoI ist unabhängig von LoG. Eine geometrisch einfache Tür kann bereits Brandschutzklasse, Schallschutzklasse und Hersteller tragen.

??? punkt "LOD fasst Geometrie und Information zu einer Stufenzahl zusammen."
    Die LOD-Spezifikation des BIMForum definiert die Stufen 100, 200, 300, 350, 400 und 500. Die Stufe 350 ergänzt die Anschlüsse zu anderen Gewerken. Die Stufe 500 bezeichnet ein auf der Baustelle geprüftes Bauteil.

    | Stufe | Geometrie | Beispiel Betontreppe |
    | --- | --- | --- |
    | 100 | Volumen oder Symbol, Lage ungefähr | Quader im Treppenhaus |
    | 200 | Größe, Form und Lage ungefähr | Lauf mit Podest, Steigung geschätzt |
    | 300 | Größe, Form und Lage festgelegt | Lauf mit exakter Stufenanzahl und Laufbreite |
    | 400 | zusätzlich Angaben für Herstellung und Montage | Bewehrung, Auflager, Fugen |

??? punkt "Eine LOD-Zahl beschreibt einen Reifegrad, aber keinen Informationsbedarf."
    Die Angabe „LOD 300“ sagt nicht, welche Merkmale eine Tür tragen muss. Zwei Büros lesen dieselbe Stufe deshalb unterschiedlich. Viele deutsche AIA verwenden trotzdem LOD-Stufen. Diese Stufen sollten Sie immer mit einer Merkmalliste ergänzen.

## 2 LOIN als Bezugsrahmen {data-zeit="35" data-art="Inhalt"}

??? punkt "LOIN geht vom Bedarf aus und nicht von einer Stufe."
    LOIN steht für Level of Information Need, deutsch Informationsbedarfstiefe. Die Norm DIN EN ISO 7817-1 beschreibt das Konzept und ersetzt die frühere DIN EN 17412-1. <span class="pruefen">Ausgabestand zu prüfen</span> LOIN fragt, welche Informationen ein Beteiligter für einen Zweck benötigt.

??? punkt "Jede LOIN-Angabe nennt Zweck, Meilenstein, Beteiligte und Objekt."
    Der Zweck ist der Anwendungsfall, zum Beispiel die Kostenermittlung in NOVA AVA. Der Meilenstein ist ein Zeitpunkt, zum Beispiel das Ende der Leistungsphase 3. Die Beteiligten sind der Liefernde und der Empfangende der Information. Das Objekt ist die Bauteilklasse, zum Beispiel Innentür.

    ![Die Tabelle legt für jedes Objekt der Architektur LoG und LoI je Projektphase fest. Für die Fassade sind im Bauprojekt LoG 300 und LoI 400 markiert.](bilder/09-log-loi-matrix.png)

    Die Tabelle trennt LoG und LoI, statt eine LOD-Zahl zu vergeben. Sie kann zu Projektbeginn als Teil der AIA festgelegt werden. Quelle: Verständigungspapier der Verbände Bauen digital Schweiz und buildingSMART Switzerland. <span class="pruefen">Titel und Jahr zu prüfen</span>

??? punkt "LOIN unterscheidet geometrische Informationen, alphanumerische Informationen und Dokumentation."
    Die geometrischen Informationen umfassen Detaillierung, Dimensionalität, Lage, Erscheinung und parametrisches Verhalten. Die alphanumerischen Informationen umfassen Identifikation und Merkmale. Die Dokumentation umfasst zugehörige Dokumente wie Datenblätter oder Prüfzeugnisse.

??? punkt "Aus einer LOIN-Angabe lässt sich eine prüfbare Anforderung ableiten."
    Die Tabelle zeigt eine LOIN-Angabe für eine Innentür. Die Merkmale mit Wertebereich werden auf Seite 12 zu einer maschinenlesbaren Prüfregel im Format IDS. Eine reine LOD-Zahl lässt sich dagegen nicht automatisch prüfen.

    | Angabe | Innentür im Brandabschnitt |
    | --- | --- |
    | Zweck | Brandschutznachweis |
    | Meilenstein | Ende Leistungsphase 4 |
    | Liefernder | Objektplanung |
    | Empfangender | Brandschutzplanung |
    | Geometrie | Lage und Öffnungsmaß festgelegt, Darstellung vereinfacht |
    | Merkmale | FireRating (z. B. T30), SelfClosing, IsExternal aus Pset_DoorCommon |
    | Dokumentation | keine zu diesem Meilenstein |

## 3 Modellierungsrichtlinie und Unsicherheit {data-zeit="60" data-art="Inhalt"}

??? punkt "Die Modellierungsrichtlinie legt fest, wie ein Bauteil modelliert wird."
    Sie regelt Geschosszuordnung, Bauteilklasse, Benennung und Aufteilung von Bauteilen. Ein Beispiel ist die Regel, dass Wände geschossweise getrennt werden. Ohne diese Regel ergibt die Mengenermittlung je Geschoss falsche Werte.

    ![Deckblatt des Leitfadens für die BIM-Modellierung in Revit, Version 1.04, des Büros mayarchitekten ebner hofmann.](bilder/09-leitfaden-modellierung.jpg)

    Viele Büros führen eine eigene Modellierungsrichtlinie. Die Abbildung zeigt das Beispiel eines Architekturbüros. Die Richtlinie eines Projekts geht der Büroregel vor, wenn der BAP das festlegt.

??? punkt "Ein Bauteil wird nur so genau dargestellt, wie die Planung entschieden ist."
    Ein hoch detailliertes Bauteil erweckt den Eindruck einer festgelegten Planung. Wenn der Wandaufbau noch offen ist, sollte die Wand keine Schichten zeigen. Andernfalls übernehmen Beteiligte Annahmen als feste Planung.

??? punkt "Die Unsicherheit eines Bauteils kennzeichnen Sie im Modell als Merkmal."
    Manche Projekte verwenden dafür ein Merkmal „Planungsstand“ mit den Werten „Annahme“ und „abgestimmt“. Der Empfänger erkennt damit, welchen Werten er vertrauen kann. Die Regel gehört in die Modellierungsrichtlinie.

??? punkt praxis "Praxisproblem: Die AIA verlangt LOD 300, der BAP übernimmt die Zahl ohne Merkmalliste."
    **Befund.** Zum Ende der Leistungsphase 3 importiert die Kostenplanung das Modell in NOVA AVA. Die Wände tragen keine Kostengruppe nach DIN 276, und die Zuordnung zu Kostenelementen scheitert. Das Büro verweist darauf, dass das Modell LOD 300 erfüllt.

    **Ursache.** Weder AIA noch BAP haben festgelegt, welche Merkmale für den Anwendungsfall Kostenermittlung nötig sind. Die Stufenzahl ließ beide Lesarten zu.

    **Abhilfe.** Der BAP ergänzt jede LOD-Angabe der AIA um eine LOIN-Tabelle je Anwendungsfall. Ein Testimport in NOVA AVA vor dem Meilenstein zeigt fehlende Merkmale rechtzeitig.

## Übung 09: LoG bestimmen und LOIN festlegen {.uebung data-zeit="75" data-art="Übung" data-dauer="ca. 50 min, Einzelarbeit"}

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
| a | Bestimmen Sie für die acht Bauteilbeschreibungen den LoG-Reifegrad nach BIMForum. | Acht Zuordnungen mit Stufe |
| b | Begründen Sie bei Bauteil 7, warum die Stufe nicht höher liegt. | Ein Satz mit dem fehlenden Inhalt |
| c | Legen Sie in Plannerly für die Bauteilklasse Innentür eine LOIN-Anforderung für den Zweck Brandschutznachweis zum Meilenstein „Ende Leistungsphase 4“ an. | Ein Eintrag mit Zweck, Meilenstein, Beteiligten, Geometrie und drei Merkmalen |
| d | Nennen Sie ein Merkmal aus Teil c, das eine LOD-Angabe nicht festlegt. | Ein Merkmal mit Begründung |

??? punkt loesung "Musterlösung"
    **Teil a.** Die Zuordnung ist eine Einschätzung. Eine Abweichung um eine Stufe ist vertretbar, wenn die Begründung stimmt.

    | Nr. | Bauteil | LoG |
    | --- | --- | --- |
    | 1 | Außenwand als Quader, Lage exakt | 300 |
    | 2 | Fenster mit ungefährer Größe | 200 |
    | 3 | Betontreppe ohne Bewehrung | 300 |
    | 4 | Lüftungskanal als Platzhalter | 100 |
    | 5 | Stahlstütze mit Fußplatte und Ankerbolzen | 400 |
    | 6 | Innentür mit Zarge und Beschlag | 400 |
    | 7 | Decke ohne Aussparungen | 300 |
    | 8 | Außenwand mit Schichten und Anschluss | 400, mit Bezug auf den Fensteranschluss auch 350 |

    **Teil b.** Die Decke liegt nicht höher als LoG 300, weil die Aussparungen für die Schächte fehlen. Die Abstimmung mit der Technischen Gebäudeausrüstung (TGA) ist damit nicht abgebildet.

    **Teil c.** Erwarteter Eintrag:

    | Angabe | Inhalt |
    | --- | --- |
    | Zweck | Brandschutznachweis |
    | Meilenstein | Ende Leistungsphase 4 |
    | Liefernder | Objektplanung |
    | Empfangender | Brandschutzplanung |
    | Geometrie | Lage und lichtes Öffnungsmaß festgelegt, Darstellung vereinfacht |
    | Merkmale | FireRating, SelfClosing, IsExternal aus Pset_DoorCommon |

    **Teil d.** Das Merkmal FireRating legt eine LOD-Angabe nicht fest. Die LOD-Stufe sagt nur, dass Informationen vorhanden sein sollen, aber nicht, welche.

    **Bewertung.** Teil a ergibt 8 Punkte, je richtige Zuordnung 1 Punkt. Teil b ergibt 1 Punkt. Teil c ergibt 5 Punkte, je 1 Punkt für Zweck, Meilenstein, Beteiligte, Geometrie und Merkmale. Teil d ergibt 1 Punkt. Die Übung ist ab 9 von 15 Punkten bestanden.

    **Häufiger Fehler in Teil a.** Studierende stufen Bauteil 1 als LoG 400 ein, weil die Dicke exakt ist. Die exakte Dicke allein ergibt LoG 300. Für LoG 400 fehlen Schichten und Anschlüsse.
