---
title: AVA mit BIM in NOVA AVA
teil: E
teil_titel: Anwendungsfälle in der Praxis
seite: 16
ue: 6
foundation: {freiwillig: true, selbststudium: 300, hinweis: "Freiwillige Vertiefung, nicht prüfungsrelevant"}
einleitung: >-
  Kosten aus dem Modell abzuleiten ist der Anwendungsfall, den Marketing gern
  als „5D“ bezeichnet. Diese Einheit führt ihn auf die konkrete Aufgabe
  zurück: eine Kostenschätzung nach DIN 276 aus den Mengen eines IFC-Modells.
  Sie prüfen das Modell in Solibri, übernehmen es in NOVA AVA, ordnen
  Kostenelemente zu und beurteilen das Ergebnis.
zeichnung: abb/16-prozess-kostenermittlung.svg
lernziele:
  - lo: "2.4"
    text: den Nutzen und die Grenzen einer modellbasierten Kostenermittlung für Planung und Bau begründen.
  - lo: "4.3"
    text: die Informationen benennen, die ein IFC-Modell für eine Kostenermittlung enthalten muss.
  - lo: "4.3"
    text: ein IFC-Modell vor der Übernahme in die AVA auf Klassifizierung, Mengen und Geschosszuordnung prüfen.
  - lo: "2.4"
    text: in NOVA AVA Bauteilen Kostenelemente zuordnen, eine Kostenschätzung nach DIN 276 erzeugen und sie auf Plausibilität prüfen.
ablauf:
  - start: 0
    dauer: 10
    titel: Einstieg
  - start: 10
    dauer: 25
    titel: Kostenermittlung als Anwendungsfall
  - start: 35
    dauer: 15
    titel: Was das Modell liefern muss
  - start: 50
    dauer: 10
    titel: Modell vor der Übernahme prüfen
  - start: 60
    dauer: 15
    titel: Ablauf in NOVA AVA
  - start: 75
    dauer: 180
    titel: "Übung 16: Kostenschätzung aus dem Modell"
    art: uebung
  - start: 255
    dauer: 15
    titel: Quiz
quiz_zeit: 15
quiz:
  - lo: "2.4"
    frage: Was bezeichnet „5D“ im Sinne dieses Kurses?
    antworten:
      - text: Den Anwendungsfall, Kosten mit Mengen und Bauteilen des Modells zu verknüpfen.
        richtig: true
        rueck: Seite 05 führt die „Dimensionen“ auf Anwendungsfälle zurück. 5D ist keine Eigenschaft des Modells, sondern eine Nutzung.
      - text: Ein Modell, das fünf Fachmodelle zusammenführt.
        rueck: Die Zahl der Fachmodelle hat mit dem Begriff nichts zu tun.
      - text: Eine Norm für die Kostenermittlung.
        rueck: Die Kostenermittlung regelt DIN 276. „5D“ ist kein Normbegriff.
      - text: Eine Dateiversion von IFC.
        rueck: IFC-Versionen heißen zum Beispiel IFC2x3 oder IFC4.
  - lo: "4.3"
    frage: Im Modell sind alle Wände als „IfcWall“ exportiert. Wie unterscheidet die AVA Außenwände (KG 330) von Innenwänden (KG 340)?
    antworten:
      - text: Über eine Eigenschaft wie IsExternal oder eine Klassifizierung nach DIN 276 am Bauteil.
        richtig: true
        rueck: Die IFC-Klasse allein unterscheidet nicht nach Kostengruppen. Die Eigenschaft muss im Modell gepflegt sein.
      - text: Über die Farbe der Wand im Modell.
        rueck: Die Darstellungsfarbe ist keine auswertbare Eigenschaft.
      - text: Die AVA erkennt das automatisch an der Geometrie.
        rueck: Die AVA wertet Eigenschaften aus. Eine Erkennung aus der Geometrie ist unsicher und nicht nachvollziehbar.
      - text: Gar nicht, Außen- und Innenwände gehören zur selben Kostengruppe.
        rueck: DIN 276 trennt KG 330 und KG 340.
  - lo: "4.3"
    frage: Welcher Modellfehler führt zu einer zu großen Wandfläche in der Kostenermittlung?
    antworten:
      - text: Wände überlappen sich an den Ecken doppelt.
        richtig: true
        rueck: Doppelte oder überlappende Bauteile erzeugen doppelte Mengen. Die Modellprüfung deckt sie auf.
      - text: Die Wände haben keine Farbe.
        rueck: Farbe hat keinen Einfluss auf Mengen.
      - text: Die Wände sind dem richtigen Geschoss zugeordnet.
        rueck: Eine korrekte Geschosszuordnung ist eine Voraussetzung und kein Fehler.
      - text: Die Fenster sind als IfcWindow exportiert.
        rueck: Das ist korrekt. Die Fensteröffnung wird von der Wandfläche abgezogen, wenn die Netto-Fläche verwendet wird.
  - lo: "2.4"
    frage: Welche Kosten lassen sich nicht aus dem Bauwerksmodell ableiten?
    antworten:
      - text: Baunebenkosten wie Honorare und Gebühren (KG 700).
        richtig: true
        rueck: Diese Kosten hängen nicht an Bauteilen. Sie werden in der AVA als Pauschale oder Prozentsatz ergänzt.
      - text: Die Kosten der Außenwände.
        rueck: Außenwände sind Bauteile mit Fläche und lassen sich aus dem Modell ermitteln.
      - text: Die Kosten der Decken.
        rueck: Decken sind Bauteile mit Fläche und Volumen.
      - text: Die Kosten der Dachflächen.
        rueck: Dachflächen sind Bauteile mit Fläche.
  - lo: "2.4"
    frage: Ihre Kostenschätzung ergibt für KG 300 einen Kennwert von 4.800 €/m² BGF. Der vorgegebene Referenzwert liegt bei 1.900 €/m² BGF. Was tun Sie zuerst?
    antworten:
      - text: Ich prüfe Mengen und Zuordnungen auf Fehler, bevor ich das Ergebnis weitergebe.
        richtig: true
        rueck: Eine Abweichung dieser Größe deutet meist auf doppelte Mengen, falsche Einheiten oder falsche Zuordnungen hin.
      - text: Ich gebe das Ergebnis weiter, weil es aus dem Modell stammt.
        rueck: Ein Ergebnis aus dem Modell ist nur so gut wie das Modell und die Zuordnung.
      - text: Ich passe den Referenzwert an.
        rueck: Der Referenzwert dient der Kontrolle und wird nicht an das Ergebnis angepasst.
      - text: Ich ziehe pauschal 50 % ab.
        rueck: Ein pauschaler Abzug verdeckt den Fehler.
  - lo: "4.3"
    frage: Warum prüfen Sie das Modell vor dem Import in die AVA und nicht erst danach?
    antworten:
      - text: Weil Fehler im Modell in der AVA nur schwer zu finden sind und beim nächsten Import erneut auftreten.
        richtig: true
        rueck: Der Fehler ist im Modell zu beheben. Eine Korrektur nur in der AVA geht beim nächsten Planstand verloren.
      - text: Weil NOVA AVA keine Modelle anzeigen kann.
        rueck: NOVA AVA zeigt das Modell an. Die Prüfung ist trotzdem im Prüfwerkzeug effizienter.
      - text: Weil DIN 276 eine Modellprüfung vorschreibt.
        rueck: DIN 276 regelt die Kostenermittlung, nicht die Modellprüfung.
      - text: Weil der Import ohne Prüfung technisch scheitert.
        rueck: Der Import gelingt meist auch mit fehlerhaftem Modell. Gerade das ist das Risiko.
begriffe:
  - begriff: AVA
    text: Ausschreibung, Vergabe und Abrechnung von Bauleistungen. Bezeichnet auch die Software für diese Aufgaben.
  - begriff: Kostenelement
    text: Baustein der Kostenermittlung mit Einheit und Einheitspreis, zum Beispiel „Außenwand Mauerwerk 36,5 cm, m²“.
  - begriff: Kostengruppe
    text: Gliederungseinheit der DIN 276, zum Beispiel KG 330 Außenwände.
  - begriff: Kostenkennwert
    text: Kosten bezogen auf eine Bezugsgröße, zum Beispiel €/m² BGF.
  - begriff: Mengenermittlung aus dem Modell
    text: Übernahme von Flächen, Volumen, Längen und Stückzahlen aus den Bauteilen eines Modells.
quellen:
  - text: Deck 200 AVA und BIM (Stand 14.04.2025)
  - text: DIN 276:2018-12, Kosten im Bauwesen (Ausgabe zu prüfen)
    pruefen: zu prüfen
  - text: NOVA AVA, Herstellerdokumentation zum IFC-Import (IFC-Version und Hochschulzugang zu prüfen)
    url: https://www.avanova.de
    pruefen: zu prüfen
  - text: baulinks (2019), IFC-Zertifizierung NOVA AVA
    url: https://www.baulinks.de/bausoftware/2019/0103.php4
  - text: Ruhr-Universität Bochum, Softwareübersicht NOVA AVA in der Lehre
    url: https://www.inf.bi.ruhr-uni-bochum.de/iib/service/software/nova_ava.html.en
  - text: buildingSMART, Quantity Sets in IFC4 (Qto_WallBaseQuantities u. a.)
    url: https://standards.buildingsmart.org/IFC/RELEASE/IFC4/ADD2_TC1/HTML/
    pruefen: zu prüfen
---

## Einstieg: Was kostet der Rohbau? {data-zeit="0" data-art="Einstieg"}

??? punkt "Der Bauherr fragt nach Abschluss des Vorentwurfs, ob das Budget reicht."
    Für ein kleines Mehrfamilienhaus steht ein Budget fest. Der Vorentwurf liegt als Bauwerksmodell vor. Der Bauherr möchte wissen, ob die Baukonstruktion im Rahmen bleibt. Die Antwort soll in zwei Tagen vorliegen.

??? punkt "Ohne Modell ermitteln Sie Mengen aus Plänen von Hand."
    Sie messen Wandlängen im Grundriss und multiplizieren mit Geschosshöhen. Öffnungen ziehen Sie einzeln ab. Ändert sich der Entwurf, beginnen Sie erneut. Fehler beim Abgreifen fallen selten auf.

??? punkt "Mit Modell übernehmen Sie die Mengen aus den Bauteilen."
    Jede Wand im Modell trägt Fläche und Volumen. Die AVA übernimmt diese Mengen und verknüpft sie mit Preisen. Ändert sich der Entwurf, aktualisieren Sie die Mengen durch einen neuen Import. Die Qualität des Ergebnisses hängt vollständig von der Qualität des Modells ab.

## Kostenermittlung als Anwendungsfall {data-zeit="10" data-art="Inhalt"}

??? punkt "Der Prozess ist in vielen Büros noch wenig digital."
    Über drei Viertel der Architektinnen, Architekten und Ingenieure ermitteln Massen und Mengen noch ohne 3D-Bauwerksinformationsmodell. Leistungsbeschreibungen werden aus gegebenenfalls veralteten Stamm-LVs kopiert. Die Mengen werden mit Taschenrechner oder in Excel berechnet und erst danach in das AVA-Programm übertragen. Bei jeder Planungsänderung ist händisches Nacharbeiten nötig. Ohne lückenlose grafische Dokumentation ist die Mengenermittlung nicht nachvollziehbar. Nur 24 % der Befragten setzen BIM-Funktionen in ihrer Baukostenmanagementsoftware ein (Deck 200, Folien 8 und 9). <span class="pruefen">Quelle der Umfragewerte zu ergänzen</span>

    Mengenlisten, die aus dem 3D-Modell generiert werden, sind ein Zwischenschritt. Sie sind meist gut mit dem Modell verknüpft, aber nicht mit dem AVA-System. Bei Änderungen bleibt händisches Nacharbeiten in Kostenermittlung und LV erforderlich (Deck 200, Folie 10).

??? punkt "„5D“ ist ein Anwendungsfall und keine Eigenschaft des Modells."
    Seite 05 hat die BIM-„Dimensionen“ auf Anwendungsfälle zurückgeführt. Hinter „5D“ steht der Anwendungsfall Kostenermittlung aus dem Modell. Er hat ein Ziel, einen Zeitpunkt und Beteiligte wie jeder andere Anwendungsfall.

    | Merkmal | Kostenermittlung aus dem Modell |
    | --- | --- |
    | Ziel | Kosten je Kostengruppe aus Modellmengen ermitteln und bei jedem Planstand fortschreiben |
    | Zeitpunkt | Leistungsphase 2 (Kostenschätzung) und 3 (Kostenberechnung) |
    | Beteiligte | Objektplanung, Kostenplanung, Bauherr |
    | Benötigte Informationen | Bauteilklasse, Kostengruppe, Mengen, Geschoss, Material oder Bauteiltyp |

??? punkt "DIN 276 gliedert die Kosten in Kostengruppen und Ebenen."
    DIN 276 legt Stufen der Kostenermittlung fest. Die Kostenschätzung in Leistungsphase 2 gliedert mindestens bis zur zweiten Ebene. Die Kostenberechnung in Leistungsphase 3 gliedert mindestens bis zur dritten Ebene. Die Übung arbeitet mit der zweiten Ebene der Kostengruppe 300.

    | KG | Bezeichnung (DIN 276:2018-12, <span class="pruefen">zu prüfen</span>) | Aus dem Modell ableitbar |
    | --- | --- | --- |
    | 320 | Gründung, Unterbau | ja, Bodenplatte und Fundamente |
    | 330 | Außenwände/Vertikale Baukonstruktionen, außen | ja |
    | 340 | Innenwände/Vertikale Baukonstruktionen, innen | ja |
    | 350 | Decken/Horizontale Baukonstruktionen | ja |
    | 360 | Dächer | ja |
    | 390 | Sonstige Maßnahmen für Baukonstruktionen | nein, Baustelleneinrichtung und Gerüste als Pauschale |

??? punkt "Ein Kostenelement verknüpft eine Bauteilmenge mit einem Preis."
    Ein Kostenelement beschreibt eine Bauleistung mit Einheit und Einheitspreis. Beispiel: „Außenwand Mauerwerk 36,5 cm, verputzt, m²“. Die AVA multipliziert die Modellmenge mit dem Einheitspreis. Das Kostenelement ist einer Kostengruppe zugeordnet, die AVA summiert die Kosten daher je Kostengruppe.

??? punkt "Ein Teil der Kosten hängt nicht an Bauteilen."
    Baustelleneinrichtung, Gerüste und Baunebenkosten haben keine Entsprechung im Modell. Auch Leistungen ohne Geometrie fehlen, zum Beispiel Abdichtungen, die nicht modelliert sind. Diese Kosten ergänzen Sie in der AVA als Pauschale oder als Zuschlag. Die modellbasierte Kostenermittlung ist deshalb nie vollständig automatisch.

## Was das Modell liefern muss {data-zeit="35" data-art="Inhalt"}

??? punkt "Die Informationsanforderung legt fest, was das Modell für die Kostenermittlung enthält."
    Seite 06 hat Informationsanforderungen eingeführt. Für diesen Anwendungsfall formulieren Sie sie konkret: Jedes Bauteil trägt eine IFC-Klasse, eine Geschosszuordnung, eine Kostengruppe und Basismengen. In Plannerly lassen sich solche Anforderungen je Bauteil und Leistungsphase als Teil des BAP festhalten. Das Modell wird dann gegen diese Anforderungen geprüft.

    ![Prozesskette: AIA und BAP legen Eigenschaften fest, das Modell liefert IFC mit Mengen, Solibri prüft, NOVA AVA ordnet zu, daraus entsteht die Kostenschätzung nach DIN 276. Mängel aus der Prüfung gehen an das Modell zurück.](abb/16-prozess-kostenermittlung.svg){.abb .breit}

??? punkt "Die IFC-Klasse ordnet Bauteile grob, die Eigenschaft unterscheidet sie fein."
    Alle Wände erscheinen als IfcWall. Ob eine Wand außen oder innen liegt, steht in der Eigenschaft IsExternal im Eigenschaftssatz Pset_WallCommon. Alternativ trägt das Bauteil eine Klassifizierung mit der Kostengruppe. Fehlt diese Information, ordnet die AVA alle Wände gleich ein.

??? punkt "Mengen stehen als Basismengen im IFC-Modell."
    IFC4 legt Mengensätze fest, zum Beispiel Qto_WallBaseQuantities mit NetSideArea und NetVolume <span class="pruefen">zu prüfen</span>. Das Autorenwerkzeug berechnet diese Mengen beim Export. In Revit aktivieren Sie dafür die Option zum Export der Basismengen. Fehlt diese Option, enthält das IFC-Modell keine Mengen.

## Modell vor der Übernahme prüfen {data-zeit="50" data-art="Inhalt"}

??? punkt "Typische Modellfehler erzeugen falsche Mengen."
    | Modellfehler | Wirkung in der Kostenermittlung |
    | --- | --- |
    | Doppelte Bauteile an derselben Stelle | doppelte Mengen |
    | Wände über mehrere Geschosse modelliert | falsche Geschosssummen |
    | Decke als Wand modelliert | Menge in falscher Kostengruppe |
    | Fehlende Eigenschaft IsExternal | Außen- und Innenwände nicht getrennt |
    | Basismengen nicht exportiert | keine Mengen in der AVA |

??? punkt praxis "Praxisproblem: Die AIA fordern Kosten aus dem Modell, der BAP regelt die nötigen Eigenschaften nicht."
    **Befund.** Die Kostenplanung erhält in Leistungsphase 2 ein IFC-Modell ohne Kostengruppen und ohne Eigenschaft IsExternal. Die Zuordnung in NOVA AVA ist nur von Hand möglich.

    **Ursache.** Die AIA nennen den Anwendungsfall „Kostenermittlung aus dem Modell“ in einer Zeile. Der BAP übernimmt diese Zeile, ohne Eigenschaft, Wertebereich und Verantwortliche festzulegen. Die Objektplanung weiß deshalb nicht, was sie liefern muss.

    **Abhilfe.** Der BAP nennt je Anwendungsfall die Eigenschaften mit Wertebereich, die verantwortliche Rolle und den Prüfzeitpunkt (Seite 07). Eine IDS-Datei macht diese Anforderung prüfbar (Seite 12). In Plannerly lassen sich die Anforderungen je Bauteil festhalten und den Beteiligten zuweisen.

??? punkt praxis "Praxisproblem: Das Modell kommt in falscher Lage oder in falschen Einheiten an."
    **Befund.** Der Viewer der AVA zeigt einen leeren Bildschirm, oder die Kostenschätzung weist für die Außenwände mehrere Millionen Euro aus.

    **Ursache.** Das IFC-Modell liegt Kilometer vom Ursprung entfernt. Oder die Zielsoftware liest die Einheitenangabe der IFC-Datei falsch und übernimmt Millimeter als Meter. Längen erscheinen dann tausendfach, Flächen millionenfach zu groß.

    **Abhilfe.** Sie prüfen Lage und Größenordnung der Mengen in Solibri vor dem Import. Nach dem Import vergleichen Sie eine bekannte Menge, zum Beispiel die BGF, mit dem Wert aus dem Modell.

??? punkt "Solibri prüft das Modell vor der Übernahme mit Regeln."
    Solibri öffnet das IFC-Modell und prüft es mit Regelsätzen. Regeln finden doppelte Bauteile, fehlende Eigenschaften und Bauteile ohne Geschoss. Mit der Informationsauswertung (Information Takeoff) zählen Sie Bauteile je Klasse und summieren Mengen <span class="pruefen">zu prüfen</span>, Bezeichnung in der aktuellen Version. Diese Zahlen dienen später als Kontrolle für den Import in die AVA.

## Ablauf in NOVA AVA {data-zeit="60" data-art="Beispiel"}

??? punkt "NOVA AVA ist eine Webanwendung mit Modellansicht."
    NOVA AVA läuft im Browser und benötigt keine lokale Installation. Das IFC-Modell wird in das Projekt geladen und im Viewer dargestellt. Bauteile und Mengen erscheinen in einer Liste neben dem Modell. Die IFC-Zertifizierung bezog sich 2019 auf IFC2x3. Ob der aktuelle Stand IFC4 importiert, ist <span class="pruefen">zu prüfen</span>.

??? punkt "Die Zuordnung verbindet Bauteile mit Kostenelementen."
    Sie wählen im Modell oder in der Liste eine Gruppe gleichartiger Bauteile aus. Dieser Gruppe ordnen Sie ein Kostenelement zu. Die Auswahl gelingt über Filter auf IFC-Klasse und Eigenschaften. Eine Regel wie „IfcWall mit IsExternal = wahr → Außenwand Mauerwerk“ lässt sich beim nächsten Planstand wiederverwenden <span class="pruefen">zu prüfen</span>, Funktionsumfang in NOVA AVA.

??? punkt "Die Kostenschätzung entsteht als Auswertung nach Kostengruppen."
    NOVA AVA summiert die Kosten der Kostenelemente je Kostengruppe. Sie ergänzen Pauschalen für Kosten ohne Bauteil. Die Auswertung exportieren Sie als PDF. Die Schrittanleitung mit Menüpfaden liegt als eigenes Dokument bei der Übung, weil sich die Oberfläche mit jeder Version ändert.

??? punkt "AVA im BIM-Prozess funktioniert und ist wirtschaftlich."
    Das Fazit aus der Praxis lautet (Deck 200, Folie 28): AVA im BIM-Prozess funktioniert, und BIM-unterstützte AVA ist wirtschaftlich. In modularer Standardbauweise ist der Prozess vollständig automatisierbar. Das Ergebnis hängt stark von der Modellqualität in Geometrie, Struktur und Information ab. Die BIM-Methode braucht aber nicht zwingend Modularität und standardisierte Geometrie. Anspruchsvolle Architektur bleibt möglich.

??? punkt "Die Plausibilitätsprüfung vergleicht den Kennwert mit einem Referenzwert."
    Sie teilen die Kosten der KG 300 durch die Brutto-Grundfläche (BGF). Den Kennwert in €/m² BGF vergleichen Sie mit einem Referenzwert für vergleichbare Gebäude. Referenzwerte stammen aus Kostendatenbanken wie dem BKI oder aus eigenen abgerechneten Projekten. Eine Abweichung über 30 % ist zu begründen oder zu korrigieren.

## Übung 16: Kostenschätzung aus dem Modell {.uebung data-zeit="75" data-art="Übung" data-dauer="4 UE, Zweiergruppen"}

??? punkt "Material: Übungsmodell, Solibri, NOVA AVA und Kostenelementkatalog"
    - Übungsmodell Mehrfamilienhaus `assets/uebung-16-mfh.ifc` (IFC4 oder IFC2x3, je nach Importfähigkeit von NOVA AVA <span class="pruefen">zu prüfen</span>)
    - Solibri (Hochschullizenz) mit dem Regelsatz `assets/uebung-16-regeln.cset`
    - NOVA AVA mit Projektvorlage und Kostenelementkatalog `assets/uebung-16-kostenelemente.xlsx`
    - Schrittanleitung NOVA AVA `assets/uebung-16-anleitung.pdf` (wird nach Testlauf erstellt)
    - BGF des Übungsmodells: 640 m² (<span class="pruefen">zu prüfen</span>, aus Übungsmodell zu übernehmen)
    - Referenzwert KG 300: wird von der Lehrperson vorgegeben

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Prüfen Sie das Übungsmodell in Solibri mit dem bereitgestellten Regelsatz. Dokumentieren Sie die gefundenen Mängel mit Bauteil-ID und Auswirkung auf die Kostenermittlung. | Mängelliste mit mindestens drei Einträgen |
| b | Ermitteln Sie in Solibri die Anzahl der Bauteile je IFC-Klasse für IfcWall, IfcSlab, IfcRoof, IfcWindow und IfcDoor. | Tabelle mit fünf Zahlen |
| c | Importieren Sie das Übungsmodell in NOVA AVA. Vergleichen Sie die Anzahl der importierten Bauteile je Klasse mit Teil b. | Importprotokoll als Tabelle mit Soll, Ist und Differenz |
| d | Ordnen Sie den Bauteilen der Kostengruppen 330 bis 360 Kostenelemente aus dem Katalog zu. Berücksichtigen Sie die Mängel aus Teil a. | Zuordnung in NOVA AVA, alle Bauteile der KG 330 bis 360 zugeordnet |
| e | Erzeugen Sie eine Kostenschätzung bis zur zweiten Ebene der DIN 276. Ergänzen Sie KG 390 als Pauschale von 8 % der KG 330 bis 360. Exportieren Sie das Ergebnis als PDF. | Kostenschätzung als PDF |
| f | Berechnen Sie den Kostenkennwert der KG 300 in €/m² BGF. Beurteilen Sie das Ergebnis im Vergleich zum Referenzwert. | Ein Kennwert und eine begründete Plausibilitätsaussage in drei bis vier Sätzen |
| g | Nennen Sie zwei Kostenanteile, die Sie nicht aus dem Modell ableiten konnten, und geben Sie an, wie Sie sie berücksichtigt haben. | Zwei Kostenanteile mit Vorgehen |

??? punkt loesung "Musterlösung"
    Die Musterlösung beruht auf dem Übungsmodell. Alle Zahlenwerte sind nach dem Testlauf mit dem endgültigen Modell zu bestätigen <span class="pruefen">zu prüfen</span>.

    **Teil a.** Das Übungsmodell enthält absichtlich diese Mängel:

    | Nr. | Mangel | Bauteil | Auswirkung |
    | --- | --- | --- | --- |
    | 1 | Doppelte Wand im 1. OG, Achse B | IfcWall, zwei Bauteile an derselben Stelle | Wandfläche KG 340 zu groß |
    | 2 | Außenwände im DG ohne Eigenschaft IsExternal | IfcWall, vier Bauteile | Zuordnung zu KG 330 unsicher |
    | 3 | Treppenhauswand über drei Geschosse modelliert | IfcWall, ein Bauteil im EG | Geschosssummen falsch, Gesamtmenge richtig |
    | 4 | Balkonplatte als IfcWall exportiert | ein Bauteil im 1. OG | Menge in falscher Kostengruppe |

    Drei der vier Mängel genügen für die volle Punktzahl. Andere zutreffende Mängel sind gleichwertig, wenn Bauteil und Auswirkung stimmen.

    **Teil b.** Erwartete Anzahl im Übungsmodell (Werte nach Testlauf einzutragen):

    | Klasse | Anzahl |
    | --- | --- |
    | IfcWall | 86 |
    | IfcSlab | 9 |
    | IfcRoof | 1 |
    | IfcWindow | 42 |
    | IfcDoor | 31 |

    **Teil c.** Soll und Ist stimmen überein, wenn der Import vollständig ist. Eine Differenz bei IfcRoof entsteht, wenn das Dach als Aggregat aus IfcSlab-Bauteilen exportiert ist. Die richtige Antwort benennt die Differenz und erklärt ihre Ursache.

    **Teil d.** Zuordnung nach Katalog:

    | Bauteilgruppe | Filter | Kostenelement | KG |
    | --- | --- | --- | --- |
    | Außenwände | IfcWall, IsExternal = wahr | Außenwand Mauerwerk 36,5 cm, verputzt | 330 |
    | Fenster | IfcWindow | Fenster Kunststoff, 3-fach verglast | 330 |
    | Innenwände tragend | IfcWall, IsExternal = falsch, LoadBearing = wahr | Innenwand Kalksandstein 17,5 cm | 340 |
    | Innenwände nicht tragend | IfcWall, IsExternal = falsch, LoadBearing = falsch | Trockenbauwand 12,5 cm | 340 |
    | Innentüren | IfcDoor, IsExternal = falsch | Innentür Röhrenspan | 340 |
    | Geschossdecken | IfcSlab, PredefinedType = FLOOR | Stahlbetondecke 20 cm | 350 |
    | Dach | IfcRoof oder IfcSlab, PredefinedType = ROOF | Flachdach Stahlbeton mit Abdichtung | 360 |

    Die doppelte Wand aus Teil a ist auszuschließen. Die Balkonplatte ist der KG 350 oder 360 nach Katalogvorgabe zuzuordnen, nicht der KG 330. Die Außenwände ohne IsExternal sind von Hand der KG 330 zuzuordnen.

    **Teil e.** Die Kostenschätzung zeigt die KG 330, 340, 350, 360 und 390 mit Summen sowie die Summe der KG 300. Die KG 390 beträgt 8 % der Summe der KG 330 bis 360. Die Werte hängen vom Preisstand des Katalogs ab und werden nach dem Testlauf eingetragen.

    **Teil f.** Rechenweg: Kennwert = Summe KG 300 / BGF. Rechenbeispiel mit fiktiven Werten: 1.152.000 € / 640 m² = 1.800 €/m² BGF. Beispielaussage: „Der Kennwert liegt 5 % unter dem Referenzwert von 1.900 €/m² BGF. Die Abweichung ist plausibel, weil KG 310 und 320 sowie die Technik nicht enthalten sind. Die doppelte Wand wurde vor der Auswertung ausgeschlossen. Die Kostenschätzung ist für die Budgetfrage verwendbar.“ Eine Aussage ist richtig, wenn sie die Abweichung beziffert und mindestens eine Ursache nennt.

    **Teil g.** Beispiele: KG 390 Baustelleneinrichtung und Gerüste als Pauschale (Teil e). Abdichtung der Bodenplatte als Zuschlag auf die Fläche der Bodenplatte, weil sie nicht modelliert ist. Baunebenkosten der KG 700 liegen außerhalb der Aufgabe und sind ebenfalls richtig.

    | Teil | Punkte | Kriterium |
    | --- | --- | --- |
    | a | 3 | Je Mangel mit Bauteil und Auswirkung 1 Punkt |
    | b | 2 | Fünf Zahlen, höchstens eine Abweichung |
    | c | 2 | Vergleichstabelle (1), Differenz erklärt (1) |
    | d | 5 | Vollständige Zuordnung (2), Mängel berücksichtigt (2), Kostengruppen korrekt (1) |
    | e | 3 | Gliederung zweite Ebene (1), KG 390 korrekt berechnet (1), PDF (1) |
    | f | 3 | Kennwert richtig berechnet (1), Abweichung beziffert (1), Ursache genannt (1) |
    | g | 2 | Je Kostenanteil mit Vorgehen 1 Punkt |
    | Summe | 20 | Bestanden ab 12 Punkten |

    Häufiger Fehler in Teil f: Studierende teilen die Kosten durch die Wohnfläche statt durch die BGF. Der Kennwert wird dadurch um etwa ein Viertel zu hoch und ist nicht mit dem Referenzwert vergleichbar.
