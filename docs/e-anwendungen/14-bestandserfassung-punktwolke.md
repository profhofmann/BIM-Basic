---
title: Bestandserfassung mit Punktwolke
teil: E
teil_titel: Anwendungsfälle in der Praxis
seite: 14
ue: 2
foundation: {termin: 3, praesenz: 10, selbststudium: 20, hinweis: "Pflicht: Abschnitte Verfahren sowie Genauigkeit und Leistungsbeschreibung. Übrige Abschnitte und Übung 14 freiwillig"}
einleitung: >-
  Ein Umbau beginnt mit der Frage, was tatsächlich gebaut steht. Diese Einheit
  zeigt, wie eine Punktwolke den Bestand erfasst, welche Angaben das
  Vermessungsbüro dafür benötigt und wie Sie die Punktwolke in Revit als
  Grundlage für das Bestandsmodell nutzen.
zeichnung: abb/14-prozess-bestandserfassung.svg
lernziele:
  - lo: "4.5"
    text: den Anwendungsfall Bestandserfassung mit Ziel, Zeitpunkt, Beteiligten und benötigten Informationen beschreiben.
  - lo: "4.5"
    text: Laserscan, Photogrammetrie und mobiles LiDAR nach Genauigkeit und Aufwand unterscheiden.
  - lo: "4.5"
    text: aus dem Zweck einer Bestandserfassung die erforderliche Genauigkeit ableiten und eine Leistungsbeschreibung für das Vermessungsbüro formulieren.
  - lo: "4.5"
    text: eine Punktwolke in Revit einfügen und Maße aus ihr ermitteln.
ablauf:
  - start: 0
    dauer: 10
    titel: Einstieg
  - start: 10
    dauer: 15
    titel: Verfahren
  - start: 25
    dauer: 10
    titel: Genauigkeit und Leistungsbeschreibung
  - start: 35
    dauer: 10
    titel: Von der Punktwolke zum Bestandsmodell
  - start: 45
    dauer: 35
    titel: "Übung 14: Raum scannen und auswerten"
    art: uebung
  - start: 80
    dauer: 10
    titel: Quiz
quiz_zeit: 10
quiz:
  - lo: "4.5"
    frage: Ein Architekturbüro plant den Umbau einer Schule. Für den Bauantrag benötigt es Grundrisse und Schnitte. Welche Angabe muss die Leistungsbeschreibung für das Vermessungsbüro zuerst enthalten?
    antworten:
      - text: Den Zweck der Erfassung und die daraus abgeleitete Genauigkeit.
        richtig: true
        rueck: Aus dem Zweck folgen Genauigkeit, Umfang und Lieferform. Alle weiteren Angaben bauen darauf auf.
      - text: Das Modell des Laserscanners.
        rueck: Das Gerät wählt das Vermessungsbüro. Der Auftraggeber beschreibt das Ergebnis, das er benötigt.
      - text: Die Anzahl der Scanstandpunkte.
        rueck: Die Standpunkte plant das Vermessungsbüro aus Umfang und Genauigkeit.
      - text: Die Farbe der Punktwolke.
        rueck: Farbinformation ist eine Option. Sie ersetzt keine Angabe zu Zweck und Genauigkeit.
  - lo: "4.5"
    frage: In welchem Fall reicht Photogrammetrie mit einer Drohne für die Bestandserfassung aus?
    antworten:
      - text: Für die Dachflächen und die Fassade eines Gebäudes, wenn eine Genauigkeit im Zentimeterbereich genügt.
        richtig: true
        rueck: Photogrammetrie eignet sich für große, gut belichtete Außenflächen. Für Innenräume mit wenig Struktur ist der Laserscan zuverlässiger.
      - text: Für die Lage von Leitungen hinter einer Wandbekleidung.
        rueck: Kein optisches Verfahren erfasst verdeckte Bauteile. Dafür sind Bauteilöffnungen oder Ortungsverfahren nötig.
      - text: Für die Fertigung von Fassadenelementen mit Millimetertoleranz.
        rueck: Für Fertigungsmaße ist ein terrestrischer Laserscan mit Kontrollpunkten erforderlich.
      - text: Für dunkle Innenräume ohne Tageslicht.
        rueck: Photogrammetrie benötigt gut belichtete und strukturierte Oberflächen.
  - lo: "4.5"
    frage: Was ist eine Punktwolke?
    antworten:
      - text: Eine Menge von Messpunkten mit Koordinaten und optional Farbe oder Intensität.
        richtig: true
        rueck: Die Punktwolke enthält Messwerte. Bauteile mit Eigenschaften entstehen erst durch Modellierung.
      - text: Ein Bauwerksinformationsmodell mit Bauteilen.
        rueck: Die Punkte tragen keine Bauteilbedeutung. Wand und Decke erkennt erst der Mensch oder eine Auswertesoftware.
      - text: Eine Sammlung von Fotos.
        rueck: Fotos können Ausgangsmaterial sein. Die Punktwolke ist das berechnete Ergebnis.
      - text: Ein IFC-Modell im Format E57.
        rueck: E57 ist ein Austauschformat für Punktwolken und kein IFC-Format.
  - lo: "4.5"
    frage: Sie fügen eine Punktwolke in Revit ein, und sie liegt 400 m neben dem Projekt. Welche Ursache ist am wahrscheinlichsten?
    antworten:
      - text: Die Punktwolke ist in Landeskoordinaten georeferenziert, das Projekt ist lokal positioniert.
        richtig: true
        rueck: Die Positionierung ist vor dem Einfügen festzulegen. Seite 11 behandelt Projektnullpunkt und Koordinatensysteme.
      - text: Die Punktwolke enthält zu viele Punkte.
        rueck: Die Punktzahl beeinflusst die Darstellung, nicht die Lage.
      - text: Revit kann keine Punktwolken darstellen.
        rueck: Revit fügt Punktwolken im Format RCP oder RCS ein.
      - text: Die Punktwolke wurde mit Photogrammetrie erzeugt.
        rueck: Das Verfahren bestimmt nicht das Koordinatensystem.
  - lo: "4.5"
    frage: Sie haben die Raumhöhe aus der Punktwolke mit 2,74 m ermittelt. Die Handmessung ergibt 2,76 m. Welche Aussage ist fachlich korrekt?
    antworten:
      - text: Die Abweichung von 2 cm ist zu bewerten, und zwar am Zweck der Erfassung.
        richtig: true
        rueck: Für eine Entwurfsplanung genügt diese Genauigkeit meist. Für Einbauteile nach Maß genügt sie nicht.
      - text: Die Punktwolke ist fehlerhaft und unbrauchbar.
        rueck: Jede Messung hat eine Genauigkeit. Ob sie ausreicht, entscheidet der Zweck.
      - text: Die Handmessung ist immer genauer.
        rueck: Auch die Handmessung hat Fehlerquellen, zum Beispiel einen schräg gehaltenen Laser-Entfernungsmesser.
      - text: Die beiden Werte sind identisch.
        rueck: Die Differenz beträgt 2 cm und ist zu dokumentieren.
begriffe:
  - begriff: Punktwolke
    text: Menge von Messpunkten mit räumlichen Koordinaten, optional mit Farbe und Intensität. Eine Punktwolke enthält keine Bauteile.
  - begriff: Registrierung
    text: Zusammenführung mehrerer Einzelscans in ein gemeinsames Koordinatensystem.
  - begriff: Georeferenzierung
    text: Bezug der Punktwolke auf ein amtliches Lage- und Höhensystem.
  - begriff: Scan-to-BIM
    text: Modellierung eines Bestandsmodells auf Grundlage einer Punktwolke.
  - begriff: E57
    text: Herstellerneutrales Austauschformat für Punktwolken.
quellen:
  - text: Deck 070 Bestandserfassung, Punktwolke (Stand 13.05.2024)
  - text: Autodesk Revit Hilfe, Punktwolkendatei einfügen
    url: https://help.autodesk.com/cloudhelp/2025/ENU/Revit-Model/files/GUID-B89AD692-C705-458F-A638-EE7DD83D694C.htm
  - text: ASTM E2807, Standard Specification for 3D Imaging Data Exchange (E57)
    pruefen: zu prüfen
  - text: USIBD Level of Accuracy Specification Guide
    pruefen: zu prüfen
---

## Einstieg: Was steht tatsächlich? {data-zeit="0" data-art="Einstieg"}

??? punkt "Für eine Schule aus dem Jahr 1968 liegen nur Genehmigungspläne vor."
    Die Stadt plant den Umbau der Schule zu einer Ganztagsschule. Im Archiv liegen Genehmigungspläne im Maßstab 1:100. Zwei Umbauten aus den 1990er-Jahren sind darin nicht eingetragen. Niemand weiß, ob die Wandlagen und Deckenhöhen in den Plänen stimmen.

??? punkt "Eine Planung auf falschem Bestand verursacht Mehrkosten in der Ausführung."
    Stimmt eine Wandlage nicht, passen Fertigteile, Türen oder Lüftungskanäle nicht. Der Fehler fällt häufig erst auf der Baustelle auf. Nachträge und Bauzeitverlängerung sind die Folge.

??? punkt "Bestandserfassung ist ein eigener Anwendungsfall mit Ziel, Zeitpunkt und Beteiligten."
    Seite 05 hat Anwendungsfälle als Steckbrief eingeführt. Für die Bestandserfassung lautet der Steckbrief:

    | Merkmal | Bestandserfassung |
    | --- | --- |
    | Ziel | Verlässliche Geometrie des Bestands als Planungsgrundlage |
    | Zeitpunkt | Leistungsphase 1 bis 2, vor der Entwurfsplanung |
    | Beteiligte | Auftraggeber, Objektplanung, Vermessungsbüro |
    | Benötigte Informationen | Zweck, Umfang, Genauigkeit, Koordinatenbezug, Lieferform |

## Verfahren der Punktwolkenerzeugung {data-zeit="10" data-art="Inhalt"}

??? punkt "Eine Punktwolke ist eine Menge gemessener Punkte und noch kein Modell."
    Jeder Punkt trägt Koordinaten im Raum. Viele Verfahren speichern zusätzlich Farbe oder Intensität. Die Punktwolke enthält keine Wände und keine Decken. Diese Bauteile entstehen erst, wenn Sie auf der Punktwolke modellieren.

??? punkt "Der terrestrische Laserscan misst Entfernungen von festen Standpunkten aus."
    Der Scanner steht auf einem Stativ und tastet die Umgebung mit einem Laserstrahl ab. Mehrere Standpunkte werden anschließend zu einer Punktwolke registriert. Das Verfahren erreicht eine Genauigkeit im Millimeter- bis unteren Zentimeterbereich. Der Aufwand für Scan und Registrierung ist hoch. Ein spezieller Laser scannt georeferenziert. Ein Scan dauert etwa 2 bis 4 Minuten je Standpunkt. Für die Registrierung sind Referenzmarken erforderlich (Deck 070, Folie 5).

    Eine Punktwolke besteht aus Millionen von Punkten. Für die Bearbeitung unterteilen Sie sie gegebenenfalls in Innen und Außen, nach Geschossen oder nach Bauteilen (Deck 070, Folie 3).

??? punkt "Photogrammetrie berechnet Punkte aus überlappenden Fotos."
    Eine Software erkennt gleiche Bildpunkte in mehreren Fotos und berechnet daraus ihre Lage im Raum. Drohnen erfassen auf diese Weise Dächer und Fassaden. Die Genauigkeit hängt von Kamera, Abstand und Passpunkten ab. Gleichförmige oder dunkle Oberflächen liefern schlechte Ergebnisse.

    Die Kamera nimmt in festgelegtem Abstand wiederholt Bilder auf. Die Software errechnet aus den Perspektiven ein 3D-Modell und erzeugt daraus eine Punktwolke. Der Aufwand für die Nachbereitung ist hoch. Photogrammetrie ist derzeit das Hauptmesssystem mit Drohnen. Bei 100 m Flughöhe liegt die Genauigkeit bei ca. 2,5 cm in der Lage und ca. 5 cm in der Höhe. Künftig wird Photogrammetrie mit LiDAR kombiniert (Deck 070, Folie 7). <span class="pruefen">Genauigkeitswerte zu prüfen</span>

??? punkt "Mobiles LiDAR in Tablets und Smartphones liefert schnelle, aber ungenaue Punktwolken."
    LiDAR (Light Detection and Ranging) ist eine lasergestützte Vermessungstechnologie. Man unterscheidet Rotations-LiDAR und Festkörper-LiDAR (Deck 070, Folie 9). Einige Tablets und Smartphones besitzen einen LiDAR-Sensor mit wenigen Metern Reichweite. Apps erzeugen damit in Minuten eine Punktwolke eines Raums. Die Abweichungen liegen im Zentimeterbereich und wachsen mit der Raumgröße <span class="pruefen">zu prüfen</span>. Das Verfahren eignet sich für Raumbuch, Vorentwurf und Dokumentation, nicht für Ausführungsmaße.

    Deck 070, Folie 11, zeigt den Scan einer Punktwolke live mit einem LiDAR-fähigen iPhone. Geeignete Apps sind zum Beispiel Scaniverse und Polycam.

    | Verfahren | Genauigkeit (Richtwert) | Aufwand | Typischer Einsatz |
    | --- | --- | --- | --- |
    | Terrestrischer Laserscan | mm bis 1 cm | hoch | Bestandsmodell für Umbau, Fertigung |
    | Photogrammetrie mit Drohne | 1 bis 5 cm | mittel | Dach, Fassade, Gelände |
    | Mobiles LiDAR (Smartphone) | 1 bis 5 cm | gering | Raumaufnahme, Vorentwurf |

    Die Richtwerte stammen aus Deck 070. <span class="pruefen">Richtwerte zu prüfen</span> Maßgeblich ist die Angabe des Vermessungsbüros für das konkrete Projekt.

## Genauigkeit und Leistungsbeschreibung {data-zeit="25" data-art="Inhalt"}

??? punkt "Die erforderliche Genauigkeit folgt aus dem Zweck der Erfassung."
    Für eine Machbarkeitsstudie genügen wenige Zentimeter. Für vorgefertigte Fassadenelemente sind Millimeter nötig. Eine höhere Genauigkeit als nötig erhöht die Kosten, ohne die Planung zu verbessern. Deshalb beschreiben Sie zuerst den Zweck und leiten daraus die Genauigkeit ab.

??? punkt "Das Vermessungsbüro benötigt eine eindeutige Leistungsbeschreibung."
    Das Vermessungsbüro benötigt zuerst den Zweck, zum Beispiel Gebäude oder Gelände. Die Genauigkeit und damit die Art der Vermessung hängen vom Einsatzzweck ab: tachymetrisch oder mittels Punktwolke. Bei einer Punktwolke aus dem Laserscan ist außerdem festzulegen, ob sie farbig oder schwarz-weiß geliefert wird (Deck 070, Folie 10).

    Die Leistungsbeschreibung enthält mindestens diese Angaben:

    - Zweck der Erfassung und geplante Nutzung der Ergebnisse
    - Umfang: Geschosse, Räume, Fassaden, Dach, Außenanlagen
    - Genauigkeit und Punktdichte
    - Koordinatensystem und Höhenbezug
    - Lieferform: Punktwolke im Format E57 oder RCP, zusätzlich 2D-Pläne oder Bestandsmodell mit festgelegter Informationstiefe (Seite 09)
    - Registrierungsbericht mit erreichter Genauigkeit
    - Zugänglichkeit der Räume und Termine

    Für die Genauigkeitsklassen existieren Spezifikationen wie der USIBD Level of Accuracy Guide <span class="pruefen">zu prüfen</span>. Ob eine solche Klasse vertraglich vereinbart wird, entscheidet das Projekt.

??? punkt "Der Registrierungsbericht belegt die erreichte Genauigkeit."
    Bei der Registrierung gleicht die Software die Einzelscans über Passpunkte oder gemeinsame Flächen ab. Der Bericht nennt die verbleibenden Abweichungen zwischen den Scans. Sie vergleichen diese Werte mit der vereinbarten Genauigkeit. Fehlt der Bericht, lässt sich die Qualität der Punktwolke nicht nachweisen.

## Von der Punktwolke zum Bestandsmodell {data-zeit="35" data-art="Inhalt"}

??? punkt "Revit fügt Punktwolken als Verknüpfung im Format RCP oder RCS ein."
    Sie fügen die Punktwolke über Einfügen > Punktwolke ein. Revit indiziert Rohformate wie E57 beim Einfügen und legt eine RCP-Datei an. Die Punktwolke bleibt eine externe Datei und wird nicht Teil des Projekts. Die Positionierung wählen Sie beim Einfügen: Ursprung zu Ursprung oder über gemeinsame Koordinaten.

    ![Prozesskette: Zweck und Genauigkeit festlegen, vor Ort scannen, Einzelscans registrieren, Punktwolke in Revit einfügen, Bestandsmodell modellieren. Die ersten Schritte sind Messung, der letzte ist Modellierung.](abb/14-prozess-bestandserfassung.svg){.abb .breit}

??? punkt praxis "Praxisproblem: Die Punktwolke liegt in Revit mehrere Kilometer neben dem Projekt."
    **Befund.** Nach dem Einfügen mit „Ursprung zu Ursprung“ ist die Punktwolke in keiner Ansicht zu sehen. Revit warnt vor Elementen weit vom Ursprung entfernt.

    **Ursache.** Das Vermessungsbüro hat die Punktwolke in Landeskoordinaten geliefert, zum Beispiel UTM mit Rechtswerten von mehreren hunderttausend Metern. Das Revit-Projekt liegt am internen Ursprung. Eine Vereinbarung zur Lage fehlt.

    **Abhilfe.** Die Leistungsbeschreibung nennt das Koordinatensystem und einen lokalen Bezugspunkt. Der BAP legt Projektbasispunkt und Vermessungspunkt für alle Fachmodelle fest (Seite 07 und Seite 11). Wer die Punktwolke von Hand verschiebt, verschiebt sie bei jeder Nachlieferung erneut.

??? punkt "Schnitte durch die Punktwolke zeigen Wandlagen und Höhen."
    In einem Grundriss oder Schnitt begrenzt der Ansichtsbereich die sichtbaren Punkte. Sie modellieren Wände und Decken direkt auf den Punkten. Die Bemaßung zwischen Modellelementen liefert Maße, die Sie mit Handmessungen vergleichen können.

??? punkt "Das Bestandsmodell ist eine Interpretation der Messung."
    Die Modellierenden entscheiden, wo eine unebene Wand ihre Achse hat. Diese Entscheidung ist zu dokumentieren, zum Beispiel mit einer zulässigen Modellierungstoleranz. Verdeckte Bauteile wie Leitungen in der Wand erfasst kein optisches Verfahren. Für diese Bauteile kennzeichnen Sie im Modell die Herkunft der Information.

??? punkt "Gaussian Splatting erzeugt fotorealistische Darstellungen aus Fotos oder Video."
    Das Verfahren berechnet aus Bildern eine Szene, die sich frei betrachten lässt. Für Dokumentation und Kommunikation des Bestands ist es hilfreich. Als Messgrundlage ist es nach heutigem Stand nicht etabliert <span class="pruefen">zu prüfen</span>.

## Übung 14: Raum scannen und auswerten {.uebung data-zeit="45" data-art="Übung" data-dauer="ca. 35 min, Zweiergruppen"}

??? punkt "Material: Scangerät, Punktwolke und Revit"
    - Smartphone oder Tablet mit LiDAR-Sensor und einer Scan-App, die E57 oder PTS exportiert (Beispiel: Polycam, 3D Scanner App; Exportfunktionen <span class="pruefen">zu prüfen</span>)
    - Alternative ohne LiDAR-Gerät: bereitgestellte Punktwolke `assets/punktwolke-seminarraum.e57`
    - Laser-Entfernungsmesser oder Zollstock
    - Revit (Hochschullizenz)
    - Vorlage `assets/uebung-14-messprotokoll.xlsx`

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Formulieren Sie für den Seminarraum den Zweck einer Bestandserfassung: Der Raum soll eine neue abgehängte Decke erhalten. Leiten Sie daraus die erforderliche Genauigkeit ab. | Ein Satz zum Zweck, ein Genauigkeitswert in cm mit Begründung |
| b | Scannen Sie den Raum mit dem LiDAR-Gerät und exportieren Sie die Punktwolke im Format E57. Ohne Gerät verwenden Sie die bereitgestellte Datei. | E57-Datei |
| c | Fügen Sie die Punktwolke in ein leeres Revit-Projekt ein. Erstellen Sie einen Schnitt in Raummitte. Ermitteln Sie die lichte Raumhöhe an zwei Stellen. | Zwei Höhenwerte in m, Screenshot des Schnitts |
| d | Messen Sie die lichte Höhe an denselben zwei Stellen von Hand. Berechnen Sie die Abweichungen in cm. | Messprotokoll mit vier Werten und zwei Abweichungen |
| e | Beurteilen Sie anhand der Abweichungen, ob die Punktwolke für den Zweck aus Teil a ausreicht. | Eine begründete Aussage in zwei bis drei Sätzen |

??? punkt loesung "Musterlösung"
    **Teil a.** Zweck: Die Punktwolke liefert die lichte Höhe und die Deckenuntersicht des Seminarraums als Grundlage für die Planung einer abgehängten Decke mit Abhängehöhe. Erforderliche Genauigkeit: etwa 2 cm. Begründung: Die Abhänger werden auf der Baustelle eingestellt und gleichen Abweichungen dieser Größenordnung aus. Werte zwischen 1 und 3 cm sind mit schlüssiger Begründung richtig.

    **Teil b.** Die Datei liegt im Format E57 vor und lässt sich öffnen. Bewertet wird die Vollständigkeit: Boden und Decke müssen an beiden Messstellen erfasst sein.

    **Teil c.** Für die bereitgestellte Punktwolke gelten diese Werte: Messstelle 1 (Fensterseite) 2,98 m, Messstelle 2 (Flurseite) 3,01 m <span class="pruefen">zu prüfen, nach Testlauf mit der Datei einzutragen</span>. Bei eigenem Scan sind die Werte individuell. Der Screenshot zeigt den Schnitt mit Bemaßung zwischen Bodenpunkt und Deckenpunkt.

    **Teil d.** Beispiel für ein vollständiges Messprotokoll:

    | Messstelle | Punktwolke | Handmessung | Abweichung |
    | --- | --- | --- | --- |
    | 1 Fensterseite | 2,98 m | 2,99 m | 1 cm |
    | 2 Flurseite | 3,01 m | 3,03 m | 2 cm |

    **Teil e.** Beispiel: „Die Abweichungen von 1 und 2 cm liegen innerhalb der geforderten Genauigkeit von 2 cm. Für die Planung der abgehängten Decke reicht die Punktwolke aus. Für die Bestellung von Deckenplatten nach Maß wären die Werte vor Ort zu prüfen.“ Liegt die Abweichung über dem Wert aus Teil a, lautet die richtige Aussage, dass die Punktwolke für diesen Zweck nicht ausreicht.

    | Teil | Punkte | Kriterium |
    | --- | --- | --- |
    | a | 2 | Zweck als Satz (1), Genauigkeit mit Begründung (1) |
    | b | 1 | Datei vollständig |
    | c | 3 | Zwei Werte (2), Schnitt mit Bemaßung (1) |
    | d | 2 | Vier Werte und zwei korrekt berechnete Abweichungen |
    | e | 2 | Aussage folgt aus dem Vergleich von Teil a und Teil d |
    | Summe | 10 | Bestanden ab 6 Punkten |

    Häufiger Fehler: Die Punktwolke liegt nach dem Einfügen weit vom Projekt entfernt. Die Positionierung „Ursprung zu Ursprung“ behebt das bei lokalen Scans aus dem Smartphone.
