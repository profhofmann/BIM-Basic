---
title: Nutzen von BIM in Planung, Bau und Betrieb
teil: A
teil_titel: Grundlagen
seite: 3
ue: 2
foundation: {termin: 1, praesenz: 30, selbststudium: 40, hinweis: "Vorführung Solibri ca. 10 min, Übung 03 gekürzt"}
einleitung: >-
  Ein Konflikt zwischen Lüftungskanal und Unterzug fällt auf der Baustelle auf, obwohl beide Informationen in der Planung vorlagen.
  Diese Einheit zeigt die Folgen eines unzureichenden Informationsmanagements und den Nutzen von BIM für Planungsbüros,
  ausführende Firmen, Bauherren und Betreiber. Eine Vorführung in Solibri zeigt, unter welchen Voraussetzungen eine Kollisionsprüfung funktioniert.
zeichnung: abb/03-beeinflussbarkeit.svg
lernziele:
  - {lo: "2.2", text: "Folgen eines unzureichenden Informationsmanagements beschreiben."}
  - {lo: "2.4", text: "den Nutzen von BIM für Planungsbüros und ausführende Firmen benennen."}
  - {lo: "2.5", text: "den Nutzen von BIM für Bauherren und Betreiber benennen."}
ablauf:
  - {start: 0, dauer: 5, titel: Einstieg}
  - {start: 5, dauer: 15, titel: Folgen}
  - {start: 20, dauer: 15, titel: Planung und Ausführung}
  - {start: 35, dauer: 10, titel: Vorführung Solibri}
  - {start: 45, dauer: 10, titel: Betrieb}
  - {start: 55, dauer: 25, titel: Übung 03, art: uebung}
  - {start: 80, dauer: 10, titel: Quiz}
unterlagen:
  - {titel: "Übungsblatt (PDF)", datei: "unterlagen/03-uebungsblatt.pdf"}
  - {titel: "Seite als PDF", datei: "unterlagen/03-seite.pdf"}
  - {titel: "Übungsmaterial", datei: "../material/index.html"}
quiz_zeit: 80
quiz:
  - lo: "2.2"
    frage: Welche Folge ist typisch für einen Planversand per E-Mail ohne gemeinsame Datenumgebung?
    antworten:
      - {text: "Die Dateien werden größer.", rueck: "Die Dateigröße ist nicht das Problem."}
      - {text: "Die Beteiligten arbeiten mit unterschiedlichen Planständen.", richtig: true, rueck: "Ohne vereinbarten Ablageort gilt der Stand, der zuletzt im eigenen Postfach lag."}
      - {text: "Die Pläne lassen sich nicht drucken.", rueck: "Der Druck ist unabhängig vom Versandweg."}
      - {text: "Die Fachplanungen benötigen dieselbe Software.", rueck: "Der Versandweg verlangt keine gemeinsame Software."}
  - lo: "2.2"
    frage: Ein Betreiber erhebt nach der Übergabe alle Raumflächen neu. Welche Ursache ist am wahrscheinlichsten?
    antworten:
      - {text: "Die Räume waren im Modell nicht modelliert.", rueck: "Das ist möglich, ist aber selbst eine Folge fehlender Anforderungen."}
      - {text: "Der Auftraggeber hat die Raumdaten nicht als Übergabeinformation gefordert.", richtig: true, rueck: "Ohne Anforderung liefert das Projektteam die Daten nicht in der benötigten Form."}
      - {text: "Das CAFM-System kann keine Flächen speichern.", rueck: "Flächenverwaltung ist eine Grundfunktion von CAFM-Systemen."}
      - {text: "Flächen ändern sich im Betrieb ständig.", rueck: "Flächen ändern sich nur bei Umbauten."}
  - lo: "2.4"
    frage: Welcher Nutzen entsteht für ein Planungsbüro, wenn Pläne und Listen aus einem Modell abgeleitet werden?
    antworten:
      - {text: "Die Planung wird unabhängig von Normen.", rueck: "Normen gelten unverändert."}
      - {text: "Pläne, Schnitte und Listen widersprechen sich nicht.", richtig: true, rueck: "Alle Ableitungen beruhen auf denselben Objekten."}
      - {text: "Die Haftung für Planungsfehler entfällt.", rueck: "Die Haftung bleibt bestehen."}
      - {text: "Die Abstimmung mit den Fachplanungen entfällt.", rueck: "Die Abstimmung bleibt erforderlich."}
  - lo: "2.5"
    frage: Welche Information benötigt ein Betreiber für die Wartungsplanung einer Lüftungsanlage?
    antworten:
      - {text: "Die Farbe der Kanäle in der Modelldarstellung.", rueck: "Die Darstellung ist für die Wartung ohne Bedeutung."}
      - {text: "Die Wartungsintervalle der Anlagenteile.", richtig: true, rueck: "Daraus erzeugt das CAFM-System die Wartungsaufträge."}
      - {text: "Das Datum der Werkplanung.", rueck: "Das Datum betrifft den Projektverlauf."}
      - {text: "Die Anzahl der Planindizes.", rueck: "Planindizes betreffen den Projektverlauf."}
  - lo: "2.5"
    frage: Unter welcher Voraussetzung profitiert ein Betreiber von BIM?
    antworten:
      - {text: "Das Projektteam hat eine BIM-Software eingesetzt.", rueck: "Software allein liefert keine Betriebsdaten."}
      - {text: "Der Auftraggeber hat die benötigten Betriebsinformationen vorab festgelegt.", richtig: true, rueck: "Ohne Anforderung fehlen die Daten, auch wenn die Geometrie vollständig ist."}
      - {text: "Das Modell ist vollständig in 3D modelliert.", rueck: "Geometrie allein reicht für den Betrieb nicht."}
      - {text: "Die Übergabe erfolgt auf einem USB-Stick.", rueck: "Der Datenträger ist ohne Bedeutung."}
begriffe:
  - {begriff: Kollisionsprüfung, text: "Automatische Prüfung, ob sich Bauteile verschiedener Fachmodelle räumlich überschneiden."}
  - {begriff: Solibri, text: "Software zur regelbasierten Prüfung von IFC-Modellen."}
  - {begriff: CAFM, text: "Computer-Aided Facility Management. Software zur Verwaltung von Flächen, Anlagen und Wartungsaufgaben."}
  - {begriff: MacLeamy-Kurve, text: "Erklärungsmodell: Die Beeinflussbarkeit von Kosten sinkt, die Kosten einer Änderung steigen mit dem Projektfortschritt."}
quellen:
  - {text: "buildingSMART: LOF-bSI-Basis-D, Version 4.1, Lernziele 2.2, 2.4 und 2.5", url: "https://www.bht-berlin.de/fileadmin/oe/fsi/Dateien_BIM/Lernziele_Foundation.pdf"}
  - {text: "MacLeamy, P.: Kurve zur Beeinflussbarkeit von Kosten und Änderungsaufwand", pruefen: "Erstveröffentlichung und Quelle zu prüfen"}
  - {text: "Anteil von Ausführung und Betrieb an den Lebenszykluskosten (Deck 020, Folie 4: etwa 95 %)", pruefen: "Quelle fehlt, zu belegen"}
  - {text: "BIM 2, Arbeitsanweisung Lageprüfung -03.0- (Fehlerbild „Gemeinsam genutzte Koordinaten“, Dialog Modellpositionen in Solibri)"}
  - {text: "Deck 020 Basiswissen Koordination (Folien 4, 10 bis 14, 20, 23)"}
---

## Einstieg: Wer wusste es zuerst? {data-zeit="0" data-art="Einstieg"}

Auf der Baustelle einer Grundschule passt ein Lüftungskanal nicht unter einen Unterzug im 1. Obergeschoss. Der Lüftungsbauer meldet den Konflikt am Montag. Bis zur Lösung stehen zwei Monteure drei Tage still.

??? punkt "Arbeitsauftrag: notieren, wer im Projekt den Konflikt am frühesten hätte erkennen können."
    Die TGA-Planung kannte die Kanalhöhe. Die Tragwerksplanung kannte die Unterzughöhe. Niemand hat beide Informationen zusammengeführt und geprüft.

??? punkt "Der Konflikt ist eine Folge des Informationsmanagements, kein Fehler einer einzelnen Fachplanung."
    Beide Fachplanungen haben richtig geplant. Es fehlte die Regel, wer wann welche Stände zusammenführt und prüft. Übung 03 rekonstruiert den Verlauf an einem E-Mail-Verkehr.

## 1 Folgen eines unzureichenden Informationsmanagements {data-zeit="5" data-art="Inhalt"}

??? punkt "An jeder Übergabe verliert das Projekt Informationen, wenn Format, Inhalt und Zeitpunkt nicht vereinbart sind."
    Ein Projekt übergibt Informationen von der Planung an die Ausschreibung, an die Ausführung und an den Betrieb. Im Betrieb werden dann Bestandsdaten neu erhoben, die im Projekt bereits vorlagen.

??? punkt "Ohne gemeinsame Ablage arbeitet jeder Beteiligte mit dem Stand, der zuletzt in seinem Postfach lag."
    Pläne werden als PDF per E-Mail verschickt und lokal gespeichert. Welcher Stand gilt, lässt sich nur durch Nachfragen klären. Ausführende Firmen bauen dadurch nach überholten Plänen.

??? punkt "Entscheidungen im Messenger fehlen später in Plänen, Protokollen und Modellen."
    Die Entscheidung steht im Chatverlauf eines Mobiltelefons. Bei einem Streit über Mehrkosten lässt sie sich kaum belegen. Inhalte aus Messengern lassen sich nicht zentral verwalten.

??? punkt "Der Status quo ist die 2D-basierte Koordination mit PDF, DWG und E-Mail."
    Deck 020, Folien 10 bis 12, beschreibt den aktuellen Stand vieler Projekte. Tragwerksplanung, Fachplanung, Architektur und TGA stimmen sich jeweils direkt miteinander ab. Pläne gehen als PDF oder DWG per E-Mail an die Beteiligten und mit Anmerkungen zurück. Telefonate erfolgen meist nur zwischen zwei Beteiligten. E-Mail, WhatsApp und andere Messenger-Dienste bringen Informationen, die sich nicht zentral verwalten lassen, und reichen für eine zentrale Dokumentation nicht aus. Die Folie bewertet diese Koordination als ineffizient und mit hoher Fehleranfälligkeit.

??? punkt "Ein 3D-Format allein ändert den Austauschprozess nicht."
    Deck 020, Folie 13, beschreibt den Stand, wenn keine zentrale Projektplattform vorhanden ist. Statt 2D-Dateien wird jetzt ein 3D-Dateiformat wie IFC verschickt. Der Austauschprozess bleibt aber der gleiche, und die Projektinformationen bleiben unstrukturiert. Hinzu kommen weitere Probleme: IFC-Export, Import, Anpassung und erneuter Export, mögliche Datenverluste an jeder Übergabe und eine hohe Komplexität.

    Die Lösung ist eine zentralisierte Datenhaltung. Die Folie nennt als Hoffnung außerdem KI mit MCP-Servern. Ein MCP-Server (Model Context Protocol) ist eine Schnittstelle, über die ein KI-Sprachmodell auf Daten und Werkzeuge anderer Systeme zugreift (Ergänzung).

??? punkt "Workshops und bauteilbezogene Meldungen verbessern die Koordination."
    Deck 020, Folie 14, zeigt, wie es besser laufen kann. Workshops verbessern und zentralisieren die Kommunikation. Die Besprechungsergebnisse werden gleich im Modell dokumentiert oder als Ergebnisprotokoll in der gemeinsamen Datenumgebung (CDE) in Form von BCF-Meldungen abgelegt. BCF-Meldungen lassen sich bauteilorientiert erstellen. Seite 12 behandelt das Format BCF.

    Deck 020, Folien 15 bis 18, stellt das modellbasierte Arbeiten als Organisation dar. In der Mitte stehen das BIM-Modell und die Datenmodelle. Um sie herum stehen Bauherr, Bauunternehmen, TGA-Planung, Tragwerksplanung, Architektur, Baustellenmanagement, Simulation und Facility Management. Alle Beteiligten arbeiten mit derselben Datengrundlage, statt Pläne untereinander auszutauschen. Die Folien 16 und 17 zeigen, dass ein Generalübernehmer oder eine Arbeitsgemeinschaft (ARGE) beziehungsweise ein Generalplaner mehrere dieser Beteiligten unter einem Vertrag zusammenfasst.

??? punkt "Typische Mängel haben typische Folgen."
    | Mangel im Informationsmanagement | Folge im Projekt |
    | --- | --- |
    | Kein vereinbarter Ablageort | Ausführung nach überholtem Planstand |
    | Keine Prüfung vor der Weitergabe | Kollisionen werden erst auf der Baustelle entdeckt |
    | Keine festgelegten Übergabeinformationen | Betreiber erhebt Bestandsdaten neu |
    | Entscheidungen nur in E-Mail und Messenger | Nachträge lassen sich nicht belegen |

## 2 Nutzen in Planung und Ausführung {data-zeit="20" data-art="Inhalt"}

??? punkt "BIM soll Entscheidungen in frühe Phasen verlagern, in denen Änderungen wenig kosten."
    ![Zwei Kurven über die Leistungsphasen: Die Beeinflussbarkeit der Kosten fällt, die Kosten einer Änderung steigen. Die Planung mit BIM verschiebt den Aufwand nach vorn.](abb/03-beeinflussbarkeit.svg){.abb}

    Deck 020, Folie 4, zeigt die Veränderung des Planungsverlaufs und der Kostenentwicklung bei BIM-Projekten in Anlehnung an MacLeamy. Die Folie trägt den Satz „BIM verändert Prozesse“. Über die Phasen Grundlagen, Entwurfsplanung, Ausführungsplanung, Bauphase und Betrieb sinkt der Einfluss auf die Kosten. Die Kosten für Änderungen steigen. Die Kurven der Planungsentscheidungen zeigen: Traditionell fallen die meisten Entscheidungen in der Ausführungsplanung, mit BIM bereits in der Entwurfsplanung. Aus der Verlagerung der Entscheidungen entsteht ein Kostenvorteil.

    In frühen Projektphasen bestehen die größten Möglichkeiten, die Kosten zu optimieren. Je weiter das Projekt realisiert ist, desto weniger Einfluss bleibt den Beteiligten. Spätestens in der Bauausführung ist die Einflussmöglichkeit in der Regel minimal. Planung, Ausführung und Betrieb sind heute meist stark getrennt, obwohl Ausführung und Betrieb nach den Notizen zu Deck 020, Folie 4, 95 % der Gesamtkosten ausmachen. BIM verlangt frühere und konkretere Planungsentscheidungen. Frühere Entscheidungen bedeuten eine bessere Vorbereitung des Projekts und weniger Ad-hoc-Arbeiten in der Ausführung.

    Die Kurve nach MacLeamy ist ein Erklärungsmodell und keine gemessene Kennlinie. Die Verlagerung hat eine Kehrseite: Ausführende Firmen werden oft erst spät beteiligt, ihr Wissen fehlt dann in den frühen Entscheidungen.

    <span class="pruefen">Quelle der Kurve und Anteil von 95 % zu prüfen; Deck 020, Folie 4, nennt als Quelle W. Markgraf GmbH & Co KG</span>

??? punkt "Planungsbüros leiten Pläne, Listen und Mengen aus demselben Modell ab."
    Pläne, Schnitte und Listen widersprechen sich dadurch nicht. Kollisionen zwischen Fachmodellen werden vor der Ausführung erkannt. Varianten lassen sich mit Kennzahlen wie Kosten je m² BGF vergleichen.

??? punkt "Ausführende Firmen kalkulieren Mengen nachvollziehbar und erfassen Mängel mit Bauteilbezug."
    Mengen für die Kalkulation lassen sich aus dem Modell ableiten. Montageabläufe lassen sich am Modell planen. Mängel und offene Punkte werden am Bauteil erfasst und bis zur Erledigung verfolgt.

??? punkt "Der Nutzen entsteht erst, wenn Ziele, Anwendungsfälle und Informationsanforderungen vereinbart sind."
    Software allein erzeugt keinen Nutzen. Seite 05 zeigt, wie aus einem Ziel ein Anwendungsfall und aus dem Anwendungsfall eine Informationsanforderung wird.

## 3 Vorführung in Solibri: Kollisionsprüfung {data-zeit="35" data-art="Beispiel"}

Die Lehrperson öffnet in Solibri das Architekturmodell, das Tragwerksmodell und das TGA-Modell des Lehrprojekts Grundschule als IFC-Dateien ([Übungsmaterial](../material/index.md)). Notieren Sie, welche Angaben die Meldung zur Kollision enthält.

??? punkt "Solibri prüft die Modelle mit einem Regelsatz für Kollisionen zwischen Tragwerk und TGA."
    Die Modelle werden den Disziplinen Statik und Gebäudetechnik zugeordnet. Ohne diese Zuordnung prüft Solibri TGA nicht gegen Tragwerk. Die Prüfung meldet die Überschneidung von Lüftungskanal und Unterzug im 1. OG.

??? punkt "Eine Kollision wird als Meldung mit Ansicht, Bauteilbezug und Verantwortlichem weitergegeben."
    Die Meldung zeigt die Stelle im Modell und nennt die beteiligten Bauteile. Sie wird an die TGA-Planung adressiert und mit einer Frist versehen. Seite 12 behandelt das Format BCF für solche Meldungen.

??? punkt praxis "Praxisproblem: Die Kollisionsprüfung meldet keine einzige Kollision."
    **Befund.** Solibri meldet null Kollisionen zwischen TGA und Tragwerk. Der Dialog Modellpositionen zeigt, dass das TGA-Modell weit neben den anderen Modellen liegt.

    **Ursache.** Die TGA-Planung hat aus Revit mit der Einstellung „Gemeinsam genutzte Koordinaten“ exportiert. Vereinbart war der Projektbasispunkt. Das Modell liegt dadurch Tausende Kilometer vom Gebäude entfernt.

    **Abhilfe.** Die BIM-Koordination prüft die Lage jedes Modells vor allen weiteren Prüfungen. Sie verschiebt das Modell nicht selbst, sondern meldet den Befund an die TGA-Planung. Seite 08 zeigt die Prüfung vor dem Statuswechsel.

??? punkt "Solibri prüft nur, was in den Modellen enthalten ist."
    Fehlt der Lüftungskanal im TGA-Modell, meldet Solibri keine Kollision. Die Prüfung setzt voraus, dass die Fachmodelle zum vereinbarten Zeitpunkt, in der vereinbarten Lage und mit der vereinbarten Detaillierung vorliegen.

## 4 Nutzen für Bauherren und Betreiber {data-zeit="45" data-art="Inhalt"}

??? punkt "Für den Betreiber entscheidet die Qualität der übergebenen Informationen über den Aufwand im Betrieb."
    Ein Gebäude verursacht über seine Nutzungsdauer Betriebs- und Instandhaltungskosten, die die Errichtungskosten deutlich übersteigen können. Konkrete Verhältniszahlen schwanken je nach Gebäudetyp und Quelle stark.

    <span class="pruefen">Verhältniszahl vor Verwendung belegen</span>

??? punkt "Ein CAFM-System übernimmt Raumdaten, Anlagenlisten und Wartungsintervalle aus dem Modell."
    CAFM (Computer-Aided Facility Management) bezeichnet Software zur Verwaltung von Flächen, Anlagen und Wartungsaufgaben. Liegen die Daten strukturiert im übergebenen Modell vor, lassen sie sich übernehmen. Andernfalls erfasst der Betreiber sie nach der Übergabe von Hand.

??? punkt "Der Bauherr erkennt Planungsstände und Kostenänderungen am Modell."
    Der Bauherr versteht den Entwurf am Modell, ohne Pläne lesen zu müssen. Kostenänderungen lassen sich auf Mengenänderungen zurückführen. Der Projektstand ist in der gemeinsamen Datenumgebung nachvollziehbar.

??? punkt "Informationsorientierte Zusammenarbeit verbindet Planen, Bauen, Betreiben und Rückbau."
    Deck 020, Folie 5, zeigt das Informationsmanagement als Kreislauf über den Lebenszyklus mit den Phasen Planen, Bauen, Betreiben und Rückbau. Das Bauwerk steht dabei in Wechselwirkung mit Umwelt, urbanem Kontext, natürlichen Ressourcen, Energieversorgung, Mobilität, Gesundheit und Telekommunikation. Digitale Werkzeuge und digitale Zwillinge verbinden diese Bereiche. Ein digitaler Zwilling ist ein digitales Abbild eines Bauwerks, das im Betrieb mit aktuellen Daten fortgeschrieben wird (Ergänzung). Quelle des Bildes: Ulrich Hartmann, Oracle Deutschland B.V. & Co. KG.

??? punkt "Der Betreiber erhält nur die Informationen, die der Auftraggeber vorab angefordert hat."
    Fordert der Bauherr keine Betriebsinformationen, liefert das Projektteam sie nicht. Ein Landratsamt, das für 1.200 Räume die Reinigungsflächen ausschreiben will, braucht Fläche und Bodenbelag je Raum. Seite 06 behandelt diese Anforderungen.

## Übung 03: Informationsverlust erkennen und Nutzen zuordnen {.uebung data-zeit="55" data-art="Übung" data-dauer="ca. 25 min, Einzelarbeit"}

Die Übung prüft die Lernziele 2.2, 2.4 und 2.5.

??? punkt "Material: E-Mail-Verlauf zum Lüftungskanal"
    | Nr. | Datum | Von | An | Inhalt |
    | --- | --- | --- | --- | --- |
    | 1 | 03.02. | TGA-Planung | Architektur | Kanal Zuluft 1. OG Achse C–D: Querschnitt 800 × 400 mm. Plan TGA-1OG-Lüftung Index b anbei. |
    | 2 | 05.02. | Architektur | Tragwerksplanung | Bitte Unterzug Achse C–D prüfen, Kanal braucht 400 mm Höhe. Plan TGA Index b anbei. |
    | 3 | 12.02. | Tragwerksplanung | Architektur | Unterzug kann auf 450 mm Höhe reduziert werden. Schalplan Index c folgt. |
    | 4 | 19.02. | TGA-Planung | Architektur, Bauleitung | Querschnitt Zuluft 1. OG geändert auf 800 × 500 mm wegen höheren Luftvolumenstroms. Plan Index c anbei. |
    | 5 | 26.02. | Tragwerksplanung | Bauleitung, Rohbau | Schalplan 1. OG Index c freigegeben. |
    | 6 | 14.04. | Lüftungsbau | Bauleitung | Kanal passt nicht unter Unterzug Achse C–D. Montage gestoppt. |

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Bestimmen Sie die Nachricht, nach der eine Information nicht an alle Betroffenen gelangt ist. | Eine Nachrichtennummer |
| b | Begründen Sie Ihre Antwort aus Teil a. Benennen Sie die Partei, der die Information gefehlt hat. | Zwei bis drei Sätze mit Partei |
| c | Beschreiben Sie, wie eine Kollisionsprüfung der Fachmodelle den Konflikt erkannt hätte. Nennen Sie den spätesten sinnvollen Zeitpunkt der Prüfung. | Zwei Sätze mit Datum oder Ereignis |
| d | Nennen Sie zwei Informationen zur Lüftungsanlage, die der Betreiber nach der Übergabe benötigt. Geben Sie zu jeder Information den Zweck an. | Zwei Informationen mit Zweck |

??? punkt loesung "Musterlösung"
    **Teil a.** Nachricht 4 vom 19.02.

    **Teil b.** Die TGA-Planung hat den vergrößerten Querschnitt nur an Architektur und Bauleitung geschickt. Die Tragwerksplanung hat die Änderung nicht erhalten und den Schalplan am 26.02. mit 450 mm Unterzughöhe freigegeben. Gefehlt hat die Information der Tragwerksplanung, eine Regel für die Weitergabe bestand nicht.

    **Teil c.** Werden das TGA-Modell mit 800 × 500 mm und das Tragwerksmodell in einem Koordinationsmodell zusammengeführt, meldet die Prüfung eine Kollision zwischen Kanal und Unterzug. Die Prüfung muss spätestens vor der Freigabe des Schalplans am 26.02. stattfinden. Die Antwort „nach dem 19.02. und vor dem 26.02.“ ist ebenfalls richtig.

    **Teil d.** Zwei der folgenden Antworten mit Zweck: Hersteller und Typ des Lüftungsgeräts für die Ersatzteilbeschaffung. Wartungsintervalle für die Wartungsplanung im CAFM-System. Lage der Brandschutzklappen für die wiederkehrende Prüfung. Luftvolumenströme je Raum für die Einregulierung nach Nutzungsänderungen. Filterklassen und Filtermaße für den Filterwechsel.

    **Bewertung.** Teil a 1 Punkt, Teil b 3 Punkte (Verteiler, Tragwerksplanung, fehlende Regel oder Folge), Teil c 3 Punkte (2 Punkte Ablauf, 1 Punkt Zeitpunkt), Teil d 2 Punkte. Summe 9 Punkte, bestanden ab 5 Punkten.

    **Häufiger Fehler in Teil a.** Studierende nennen Nachricht 6. Nachricht 6 meldet die Folge, der Informationsverlust liegt in Nachricht 4.
