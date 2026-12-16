---
title: Visualisierung aus dem Bauwerksmodell
teil: E
teil_titel: Anwendungsfälle in der Praxis
seite: 15
ue: 2
foundation: {freiwillig: true, selbststudium: 90, hinweis: "Freiwillige Vertiefung, nicht prüfungsrelevant"}
einleitung: >-
  Visualisierung ist für viele Büros der erste Anwendungsfall, den sie mit
  einem Bauwerksmodell umsetzen. Diese Einheit behandelt Visualisierung als
  Anwendungsfall mit Ziel und Adressat. Sie wählen für einen Adressaten die
  passende Darstellungsmethode und leiten die Darstellung aus dem Modell ab.
lernziele:
  - lo: "4.5"
    text: Visualisierung als Anwendungsfall mit Ziel, Adressat und benötigten Modellinformationen beschreiben.
  - lo: "4.5"
    text: für einen Adressaten eine geeignete Darstellungsmethode auswählen und die Wahl begründen.
  - lo: "4.5"
    text: Anforderungen an die Modellqualität benennen, die eine Visualisierung voraussetzt.
ablauf:
  - start: 0
    dauer: 10
    titel: Einstieg
  - start: 10
    dauer: 25
    titel: Ziel, Adressat und Methode
  - start: 35
    dauer: 10
    titel: Ableitung aus dem Modell
  - start: 45
    dauer: 35
    titel: "Übung 15: Darstellung für Adressaten ableiten"
    art: uebung
  - start: 80
    dauer: 10
    titel: Quiz
quiz_zeit: 10
quiz:
  - lo: "4.5"
    frage: Warum gehört Visualisierung zu den häufigsten ersten Anwendungsfällen in Planungsbüros?
    antworten:
      - text: Der Nutzen ist für Bauherren sofort sichtbar, und das Büro benötigt dafür kaum Abstimmung mit anderen Beteiligten.
        richtig: true
        rueck: Visualisierung lässt sich im eigenen Büro umsetzen. Koordination oder Mengenermittlung setzen dagegen Regeln zwischen mehreren Beteiligten voraus.
      - text: Visualisierung ist in der HOAI als Grundleistung für alle Leistungsphasen festgelegt.
        rueck: Visualisierungen sind in der Regel Besondere Leistungen. Die Einordnung ist im Vertrag zu regeln.
      - text: Für eine Visualisierung muss das Modell keine Geometrie enthalten.
        rueck: Die Visualisierung beruht gerade auf der Geometrie und den Materialien des Modells.
      - text: Visualisierung ersetzt die Genehmigungsplanung.
        rueck: Die Genehmigungsplanung folgt den Vorgaben der Bauvorlagenverordnung. Eine Visualisierung ersetzt sie nicht.
  - lo: "4.5"
    frage: Ein Gemeinderat entscheidet über die Kubatur eines Neubaus in einem Ortskern. Welche Darstellung eignet sich am besten?
    antworten:
      - text: Ein Rendering aus Fußgängerperspektive mit der Nachbarbebauung im Umfeld.
        richtig: true
        rueck: Der Gemeinderat beurteilt die Wirkung im Ortsbild. Dafür sind Augenhöhe und Umgebung entscheidend.
      - text: Ein Werkplan im Maßstab 1:50.
        rueck: Werkpläne sind für Ausführende bestimmt und für Laien schwer lesbar.
      - text: Eine Kollisionsliste aus der Modellprüfung.
        rueck: Die Kollisionsliste dient der Koordination der Fachplanung.
      - text: Eine Raumliste mit Flächen.
        rueck: Flächen beantworten nicht die Frage nach der Wirkung im Ortsbild.
  - lo: "4.5"
    frage: Ein Rendering zeigt eine Fassade aus Klinker. Im Modell ist die Außenwand mit dem Material „Standard“ belegt. Was folgt daraus?
    antworten:
      - text: Die Darstellung ist nachträglich im Visualisierungsprogramm entstanden und nicht aus dem Modell abgeleitet.
        richtig: true
        rueck: Ändert sich das Modell, muss die Darstellung von Hand nachgeführt werden. Materialien gehören deshalb ins Modell.
      - text: Das Modell ist korrekt, weil das Rendering Klinker zeigt.
        rueck: Das Rendering beweist nichts über den Inhalt des Modells.
      - text: Klinker lässt sich in einem Bauwerksmodell nicht abbilden.
        rueck: Material ist eine Eigenschaft des Bauteils und lässt sich zuweisen.
      - text: Das Material spielt für die Visualisierung keine Rolle.
        rueck: Das Material bestimmt Farbe, Textur und Reflexion im Rendering.
  - lo: "4.5"
    frage: Welche Frage beantworten Sie zuerst, wenn Sie eine Visualisierung planen?
    antworten:
      - text: Wer soll auf Grundlage der Darstellung welche Entscheidung treffen?
        richtig: true
        rueck: Adressat und Entscheidung bestimmen Methode, Detaillierung und Aufwand.
      - text: Welche Render-Software hat die beste Bildqualität?
        rueck: Das Werkzeug folgt aus dem Ziel und nicht umgekehrt.
      - text: Wie viele Bilder lassen sich in einem Tag erzeugen?
        rueck: Der Aufwand folgt aus Ziel und Adressat.
      - text: Welche Auflösung hat der Bildschirm des Bauherrn?
        rueck: Die Auflösung ist eine Detailfrage der Ausgabe.
begriffe:
  - begriff: Rendering
    text: Berechnung eines Bildes aus einem 3D-Modell mit Licht, Material und Kamera.
  - begriff: Echtzeit-Rendering
    text: Rendering, das während der Navigation im Modell laufend neu berechnet wird.
  - begriff: Adressat
    text: Person oder Gremium, das auf Grundlage der Darstellung eine Entscheidung trifft.
quellen:
  - text: Deck 080 Visualisierung (Version 02.0 vom 27.05.2025)
  - text: Wettbewerbsbeitrag Hubland Terrassenpark, mayarchitekten (aus Deck 080 und Vortrag)
    pruefen: zu prüfen
  - text: HOAI 2021, Anlage 10, Besondere Leistungen der Objektplanung
    pruefen: zu prüfen
---

## Einstieg: Wer entscheidet worüber? {data-zeit="0" data-art="Einstieg"}

??? punkt "Dieselbe Planung wird drei verschiedenen Gremien vorgestellt."
    Ein Büro plant eine Kindertagesstätte am Ortsrand. In derselben Woche stehen drei Termine an. Der Gemeinderat stimmt über die Gestaltung ab. Der Träger der Kita prüft die Gruppenräume. Die TGA-Planung klärt die Lage der Lüftungszentrale.

??? punkt "Jeder Termin verlangt eine andere Darstellung."
    Der Gemeinderat benötigt die Wirkung im Ortsbild. Der Träger möchte die Räume aus Sicht der Nutzer sehen. Die TGA-Planung braucht Maße und Bauteilbezüge. Ein einziges Rendering beantwortet keine dieser Fragen vollständig.

??? punkt "Visualisierung ist ein Anwendungsfall mit Ziel und Adressat."
    | Merkmal | Visualisierung |
    | --- | --- |
    | Ziel | Eine Entscheidung des Adressaten vorbereiten |
    | Zeitpunkt | Wettbewerb, Leistungsphase 2 bis 3, Vermarktung |
    | Beteiligte | Objektplanung, Bauherr, Gremien, Öffentlichkeit |
    | Benötigte Informationen | Geometrie, Material, Umgebung, Kamerastandpunkt |

## Ziel, Adressat und Methode {data-zeit="10" data-art="Inhalt"}

??? punkt "Visualisieren heißt, etwas für andere visuell wahrnehmbar zu machen."
    Erste Gedanken, Konzepte oder Entwürfe werden mit unterschiedlichen Methoden veranschaulicht. Beispiele sind perspektivische Skizzen, Fotomontagen, Renderings, Augmented Reality, Virtual Reality und gebaute oder 3D-gedruckte Modelle. Alle Visualisierungsarten lassen sich miteinander kombinieren (Deck 080, Folien 4 und 7).

    Visualisierung gilt als Anwendungsfall von BIM. Sie ist oft eine der ersten BIM-Anwendungen, weil die Software ausgereift ist. Bei richtiger Voreinstellung im Modell ist ein großer Teil der Arbeit bereits erledigt. Oft müssen nur noch Staffage wie Bäume, Menschen und Autos sowie Licht ergänzt werden (Deck 080, Folie 5).

??? punkt "Eine Visualisierung verfolgt drei Ziele: Vermitteln, Kommunikation und Überzeugen."
    | Ziel | Bedeutung |
    | --- | --- |
    | Vermitteln | Das häufigste Ziel. Das Gegenüber soll das eigene Konzept, die eigene Idee verstehen. |
    | Kommunikation | Planer und Team verständigen sich mit der Visualisierung schneller und sehen selbst besser, was gefällt. Das reicht von der Raumwirkung ohne Material bis zur fotorealistischen Darstellung mit Material und Licht. |
    | Überzeugen, Präsentieren, Vermarkten | Meist steht die Zustimmung des anderen im Vordergrund. Deshalb werden Visualisierungen in Präsentationen vor Kunden eingesetzt. |

    Um ein Ziel zu erreichen, muss die Visualisierung beim Betrachter eine Wirkung erzielen. Wer die Visualisierung erstellt, beginnt deshalb mit der Frage, wer sie betrachtet (Deck 080, Folie 6).

??? punkt "Die Methoden reichen von der Skizze bis zum Echtzeit-Rendering."
    | Methode | Stärke | Grenze |
    | --- | --- | --- |
    | Handskizze | schnell, lässt Spielraum für Varianten | keine Maßhaltigkeit |
    | Schnitt und Grundriss aus dem Modell | maßhaltig, fachlich eindeutig | für Laien schwer lesbar |
    | Axonometrie oder Schnittperspektive | zeigt Raumzusammenhang und Konstruktion | abstrakt |
    | Fotorealistisches Rendering | starke Wirkung auf Laien | erzeugt Erwartungen an Details, die noch nicht geplant sind |
    | Echtzeit-Rendering, VR | freie Bewegung im Modell | hoher Anspruch an Modellqualität |
    | Augmented Reality (AR) | blendet das Modell in das reale Bild ein, zum Beispiel über Tablet oder Datenbrille | genaue Verortung im realen Raum nötig |
    | Mixed Reality (MR) | Datenbrille mit Durchsicht verbindet Modell und Umgebung, das Modell lässt sich im Raum bedienen | spezielle Hardware wie eine MR-Brille |
    | Walk-Through, Animation | geführter Rundgang als Film | feste Kameraführung, keine freie Bewegung |
    | Modell im Viewer auf dem Tablet | vor Ort und in Besprechungen verfügbar | geringe Darstellungsqualität |

    Deck 080, Folie 7, ordnet die Erzeugung einer Visualisierung drei Wegen zu. Eine Zeichnung oder Skizze entsteht auf Papier und wird bei Bedarf in einem Bildbearbeitungsprogramm wie Photoshop weiterbearbeitet. Ein physisches Modell entsteht im 3D-Druck oder wird gebaut. Ein 3D-Modell im Rechner entsteht aus dem BIM-Modell, und eine Rendersoftware erzeugt daraus Bilder und Filme. Alle Wege lassen sich miteinander kombinieren.

??? punkt "Die Darstellungsart prägt die Aussage des Bildes."
    Deck 080 zeigt auf den Folien 8 bis 13 Beispiele für unterschiedliche Darstellungsarten.

    | Darstellungsart | Beispiel auf der Folie | Wirkung |
    | --- | --- | --- |
    | Kombination von Bild und Text (Folie 8) | Arbeitsmodell mit handschriftlichen Notizen und Maßlinien | erklärt den Gedanken hinter dem Entwurf |
    | Fotomontage (Folien 9 und 10) | Foto einer Baulücke in einer Straßenzeile, danach dasselbe Foto mit eingefügtem Neubau | zeigt den Neubau im realen Kontext |
    | Gemälde und Rendering mit Textur und Schatten (Folie 11) | gerendertes Haus vor einer gemalten Landschaft | verbindet atmosphärischen Hintergrund mit genauem Gebäude |
    | Abstraktion mit ausschließlich Texturflächen (Folie 12) | Collage aus Flächen mit Material- und Bildtexturen | betont Stimmung und Material statt Detail |
    | Perspektivische Regeln nutzen (Folie 13) | Hofraum mit Fluchtpunkt und Personen als Maßstab | lenkt den Blick und macht Größen lesbar |

??? punkt "Ein fotorealistisches Bild wirkt als Zusage."
    Laien lesen ein Rendering als verbindliches Ergebnis. Zeigt das Bild eine Holzfassade, erwartet der Bauherr eine Holzfassade. Für frühe Leistungsphasen ist deshalb eine abstrakte Darstellung oft ehrlicher. Sie kennzeichnet offene Entscheidungen als offen.

??? punkt "Eine Visualisierung erzeugt immer Emotionen."
    Ein Bild, ein Modell oder ein Film erzeugt Gefühle, die zu Zustimmung oder Ablehnung führen. Diese Wirkung lässt sich bis zu einem gewissen Grad steuern: über Licht, Staffage wie Menschen, Tiere und Pflanzen, Materialität, Wetter, Tageszeit und Fokussierung (Deck 080, Folie 14).

    Deck 080, Folie 16, zeigt dasselbe Gebäude in sechs Varianten. Das Modell bleibt gleich. Himmel, Lichtstimmung, Jahreszeit und Staffage ändern sich, und mit ihnen die Wirkung des Bildes. Folie 15 zeigt ein Gebäude in Nebel und Winterstimmung. Die Folien 17 bis 23 zeigen fotorealistische Renderings für unterschiedliche Aufgaben: ein Stadtquartier mit Menschen auf der Straße, ein Wohnhaus im Garten, ein Haus am See in der Dämmerung, ein Bürogebäude bei Regen, einen Wohnraum, eine Brücke in der Landschaft als Beispiel aus dem Infrastrukturbau und eine Hotellobby.

??? punkt "Für Fachplaner zählt die Information und nicht das Bild."
    Fachplaner benötigen Schnitte, Maße und Bauteilbezüge. Ein Viewer wie Dalux oder Solibri zeigt das Modell mit Bauteileigenschaften. Fachplaner klicken ein Bauteil an und lesen seine Eigenschaften ab. Diese Darstellung ersetzt in Koordinationsbesprechungen das gerenderte Bild.

## Ableitung aus dem Modell {data-zeit="35" data-art="Inhalt"}

??? punkt "Eine Visualisierung aus dem Modell bleibt beim nächsten Planstand aktuell."
    Revit erzeugt Kameraansichten direkt aus dem Modell. Echtzeit-Programme wie Twinmotion übernehmen das Modell über eine Verknüpfung und aktualisieren es. Deck 080, Folie 24, nennt Twinmotion als Echtzeit-Rendering, das für Revit-Nutzer kostenfrei nutzbar ist. <span class="pruefen">Lizenzbedingungen von Twinmotion für Revit-Nutzer und Hochschulen aktuell zu prüfen</span> Ein separat nachgebautes Modell müssen Sie bei jeder Planänderung von Hand nachführen.

??? punkt "Das Modell muss Materialien und Umgebung enthalten."
    Eine Visualisierung zeigt Fehler im Modell sofort. Fehlende Materialien, offene Wandanschlüsse oder schwebende Bauteile fallen im Rendering auf. Deshalb prüfen Sie das Modell vor der Visualisierung in einer 3D-Ansicht. Das Gelände und die Nachbarbebauung liegen oft nicht im Modell und sind zu ergänzen.

??? punkt praxis "Praxisproblem: Das Gebäude steht im Rendering neben dem Gelände."
    **Befund.** Im Visualisierungsprogramm schwebt das Gebäude über dem Hang und ist gegenüber dem Lageplan verdreht.

    **Ursache.** Das Geländemodell des Vermessungsbüros liegt in Landeskoordinaten. Das Gebäudemodell liegt am lokalen Ursprung und ist nach Projektnord statt nach geografischem Nord ausgerichtet.

    **Abhilfe.** Der BAP legt Georeferenzierung und Nordrichtung fest, die alle Beteiligten beim Export verwenden. Eine Korrektur von Hand im Visualisierungsprogramm geht beim nächsten Planstand verloren.

??? punkt "Die Detaillierung des Modells begrenzt die Aussage der Visualisierung."
    Ein Modell in Leistungsphase 2 enthält keine Fensterprofile und keine Geländerdetails. Ein Rendering mit Nahaufnahme zeigt diese Lücken. Wählen Sie Kamerastandpunkt und Abstand passend zur Informationstiefe des Modells (Seite 09).

## Übung 15: Darstellung für Adressaten ableiten {.uebung data-zeit="45" data-art="Übung" data-dauer="ca. 35 min, Einzelarbeit"}

??? punkt "Material: Übungsmodell Kita, Revit und Viewer"
    - Übungsmodell Kita `assets/uebung-15-kita.rvt` und als IFC `assets/uebung-15-kita.ifc`
    - Revit (Hochschullizenz)
    - Dalux Viewer oder Solibri Anywhere für die IFC-Datei <span class="pruefen">zu prüfen, je nach Hochschullizenz</span>

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Wählen Sie für drei Adressaten je eine Darstellungsmethode: Gemeinderat (Abstimmung über die Gestaltung), Träger der Kita (Prüfung der Gruppenräume), TGA-Planung (Lage der Lüftungszentrale). Begründen Sie jede Wahl in einem Satz. | Drei Zuordnungen mit je einem Begründungssatz |
| b | Erstellen Sie in Revit für den Gemeinderat eine Kameraansicht aus Fußgängerperspektive von der Straße. Exportieren Sie die Ansicht als Bild. | Eine Bilddatei mit Kamerahöhe 1,60 m bis 1,80 m |
| c | Öffnen Sie die IFC-Datei im Viewer. Erstellen Sie für die TGA-Planung einen Schnitt durch die Lüftungszentrale. Notieren Sie Raumhöhe und Bauteil-ID der Decke über der Zentrale. | Screenshot des Schnitts, ein Höhenwert, eine ID |
| d | Nennen Sie zwei Mängel im Modell, die in der Kameraansicht aus Teil b sichtbar werden. | Zwei Mängel mit Bauteilbezug |

??? punkt loesung "Musterlösung"
    **Teil a.** Beispiel für eine richtige Zuordnung:

    | Adressat | Methode | Begründung |
    | --- | --- | --- |
    | Gemeinderat | Rendering aus Fußgängerperspektive mit Nachbarbebauung | Der Gemeinderat beurteilt die Wirkung im Ortsbild und benötigt dafür die Sicht eines Passanten. |
    | Träger der Kita | Innenraumperspektive oder Echtzeit-Rundgang durch die Gruppenräume | Der Träger prüft die Nutzung aus Sicht von Kindern und Personal und muss die Räume erleben. |
    | TGA-Planung | Schnitt und 3D-Ansicht im Viewer mit Bauteileigenschaften | Die TGA-Planung benötigt Maße und Bauteilbezüge und keine Bildwirkung. |

    Andere Methoden sind richtig, wenn die Begründung die Entscheidung des Adressaten nennt. Ein Rendering für die TGA-Planung ist falsch.

    **Teil b.** Die Kamera steht auf der Straße in 1,60 m bis 1,80 m Höhe. Das Bild zeigt die Straßenfassade und, soweit im Modell enthalten, die Nachbarbebauung. Eine Vogelperspektive erfüllt die Aufgabe nicht.

    **Teil c.** Für das Übungsmodell gelten diese Werte: lichte Raumhöhe der Lüftungszentrale 3,20 m, Decke über der Zentrale mit der GlobalId aus dem Übungsmodell <span class="pruefen">zu prüfen, nach Erstellung des Übungsmodells einzutragen</span>.

    **Teil d.** Das Übungsmodell enthält absichtlich diese Mängel: Die Außenwände der Straßenfassade tragen das Material „Standard“. Das Vordach schwebt 10 cm über der Stütze. Weitere sichtbare Mängel sind richtig, wenn das Bauteil benannt ist.

    | Teil | Punkte | Kriterium |
    | --- | --- | --- |
    | a | 3 | Je Adressat 1 Punkt für Methode mit zutreffender Begründung |
    | b | 2 | Fußgängerperspektive (1), Bildexport (1) |
    | c | 3 | Schnitt (1), Höhe (1), ID (1) |
    | d | 2 | Je Mangel mit Bauteilbezug 1 Punkt |
    | Summe | 10 | Bestanden ab 6 Punkten |
