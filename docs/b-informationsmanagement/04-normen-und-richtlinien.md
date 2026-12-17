---
title: Normen und Richtlinien im Überblick
teil: B
teil_titel: Ziele, Anwendungsfälle und Informationsmanagement
seite: 4
ue: 2
foundation: {termin: 1, praesenz: 25, selbststudium: 55, hinweis: "Impuls in Präsenz, Übung 04 gekürzt als Hausarbeit, Quiz im Selbststudium"}
einleitung: >-
  Normen und Richtlinien legen fest, wie Informationen in einem BIM-Projekt angefordert, erzeugt, geprüft und übergeben werden.
  Diese Seite ordnet ISO 19650, VDI 2552 und DIN EN ISO 7817-1 ein und zeigt, welches Dokument welche Frage regelt.
lernziele:
  - lo: "1.3"
    text: die sechs Teile der Normenreihe ISO 19650 und ihren Gegenstand benennen.
  - lo: "1.5"
    text: die Reifestadien von BIM (Stage 0 bis 3) beschreiben und ISO 19650 einordnen.
  - lo: "2.3"
    text: ISO 19650 und VDI 2552 als Mittel gegen unzureichendes Informationsmanagement einordnen.
ablauf:
  - {start: 0, dauer: 5, titel: "Einstieg: Was fordert die Ausschreibung?"}
  - {start: 5, dauer: 5, titel: "Normungsebenen und Verbindlichkeit"}
  - {start: 10, dauer: 25, titel: "Die Normenreihe ISO 19650"}
  - {start: 35, dauer: 10, titel: "Die Richtlinienreihe VDI 2552"}
  - {start: 45, dauer: 5, titel: "Reifestadien von BIM"}
  - {start: 50, dauer: 25, titel: "Übung 04", art: uebung}
  - {start: 75, dauer: 15, titel: "Quiz"}
unterlagen:
  - {titel: "Übungsblatt (PDF)", datei: "unterlagen/04-uebungsblatt.pdf"}
  - {titel: "Seite als PDF", datei: "unterlagen/04-seite.pdf"}
quiz_zeit: 75
quiz:
  - lo: "1.3"
    frage: Welcher Teil der ISO 19650 regelt das Informationsmanagement in der Betriebsphase der Assets?
    antworten:
      - {text: "Teil 2", rueck: "Teil 2 regelt die Bereitstellungsphase mit Planung, Bau und Inbetriebnahme."}
      - {text: "Teil 3", richtig: true, rueck: "Teil 3 überträgt die Grundsätze auf die Betriebsphase."}
      - {text: "Teil 4", rueck: "Teil 4 regelt den Informationsaustausch und die Prüfung vor dem Statuswechsel."}
      - {text: "Teil 5", rueck: "Teil 5 regelt das sicherheitsbewusste Informationsmanagement."}
  - lo: "1.3"
    frage: Ein Auftraggeber will festlegen, wie mit Informationen über Zugangskontrollen eines Rechenzentrums umgegangen wird. Welcher Teil der ISO 19650 ist maßgeblich?
    antworten:
      - {text: "Teil 1", rueck: "Teil 1 legt Begriffe und Grundsätze fest, aber keine Sicherheitsmaßnahmen."}
      - {text: "Teil 4", rueck: "Teil 4 regelt den Austausch, nicht die Schutzbedürftigkeit von Informationen."}
      - {text: "Teil 5", richtig: true, rueck: "Teil 5 behandelt schutzbedürftige Informationen und Sicherheitsmaßnahmen."}
      - {text: "Teil 6", rueck: "Teil 6 behandelt Informationen zu Gesundheit und Arbeitssicherheit."}
  - lo: "1.5"
    frage: Welche Aussage beschreibt die Reifestadien von BIM (Stage 0 bis 3) zutreffend?
    antworten:
      - {text: "Die Stadien beschreiben die Detaillierung der Geometrie eines Modells.", rueck: "Das verwechselt die Reifestadien von BIM mit den Detaillierungsstufen von Bauteilen (Seite 09)."}
      - {text: "Die Stadien beschreiben, wie strukturiert und kollaborativ Informationen ausgetauscht werden, von 2D-Dateien bis zum vernetzten Modell-Ökosystem.", richtig: true, rueck: "Stage 2 entspricht dem kollaborativen Arbeiten nach ISO 19650."}
      - {text: "Die Stadien entsprechen den Leistungsphasen der HOAI.", rueck: "Die Stadien haben keinen Bezug zur HOAI."}
      - {text: "Die Stadien sind die acht Aktivitäten aus ISO 19650-2.", rueck: "Stage 0 bis 3 sind ein Reifegradmodell, keine Prozessschritte."}
  - lo: "2.3"
    frage: Wodurch erhält ISO 19650 in einem Planungsvertrag Verbindlichkeit?
    antworten:
      - {text: "Durch die Veröffentlichung als DIN EN ISO", rueck: "Eine Norm ist eine Empfehlung. Sie wird nicht durch die Veröffentlichung verbindlich."}
      - {text: "Durch die Vereinbarung im Vertrag, zum Beispiel über die AIA", richtig: true, rueck: "Erst die vertragliche Vereinbarung macht die Norm für die Parteien verbindlich."}
      - {text: "Durch die HOAI", rueck: "Die HOAI verweist nicht auf ISO 19650."}
      - {text: "Durch die Landesbauordnung", rueck: "Die Bauordnungen regeln kein Informationsmanagement."}
  - lo: "2.3"
    frage: Welcher Mangel im Informationsmanagement wird durch die Statuslogik der gemeinsamen Datenumgebung nach ISO 19650 adressiert?
    antworten:
      - {text: "Fehlende Bauteileigenschaften im Modell", rueck: "Bauteileigenschaften werden über Informationsanforderungen geregelt."}
      - {text: "Ungeklärte Frage, welcher Planstand gilt", richtig: true, rueck: "Der Status zeigt, ob ein Informationscontainer in Bearbeitung, geteilt oder veröffentlicht ist."}
      - {text: "Zu hohe Kosten der Software", rueck: "Die Norm regelt keine Softwarekosten."}
      - {text: "Fehlende Bauzeit", rueck: "Die Bauzeit ist kein Gegenstand der Statuslogik."}
begriffe:
  - {begriff: "Norm", text: "Von einer anerkannten Normungsorganisation im Konsens erarbeitetes Regelwerk. Eine Norm wird durch Vertrag oder gesetzlichen Verweis verbindlich."}
  - {begriff: "Richtlinie (VDI)", text: "Technische Regel des Vereins Deutscher Ingenieure. Sie konkretisiert den Stand der Technik und wird ebenfalls erst durch Vereinbarung verbindlich."}
  - {begriff: "Bereitstellungsphase", text: "Phase eines Projekts mit Planung, Bau und Inbetriebnahme."}
  - {begriff: "Betriebsphase", text: "Phase, in der ein Asset genutzt, betrieben und instand gehalten wird."}
quellen:
  - {text: "DIN Media: Inhaltsverzeichnis Paket BIM-Normen online (Ausgabestände DIN EN ISO 19650-1 bis -6), abgerufen am 10.12.2026", url: "https://www.dinmedia.de/resource/blob/1053828/f7735c385792dd3d3e32f9d22fc2aefa/bim-normen-online-inhalt-data.pdf"}
  - {text: "DIN Media: Inhaltsverzeichnis Paket VDI online (Ausgabestände VDI 2552), abgerufen am 10.12.2026", url: "https://www.dinmedia.de/resource/blob/1053826/103bf679b56ad039e46f5bd779eed508/paket-vdi-online-inhalt-data.pdf"}
  - {text: "ISO 19650-1, Edition 2 als Entwurf (DIS)", url: "https://www.iso.org/standard/89703.html"}
  - {text: "ISO 19650-6:2025 Health and safety information", url: "https://www.iso.org/standard/82705.html"}
  - {text: "DIN EN ISO 19650-1:2019-08, Bild zu den Reifegradstufen", pruefen: "zu prüfen"}
  - {text: "Normungsroadmap BIM von DIN und DKE, aktueller Stand", pruefen: "zu prüfen"}
  - {text: "Masterplan BIM für Bundesbauten, Stufen der BIM-Anwendung", url: "https://www.bimdeutschland.de/", pruefen: "zu prüfen"}
  - {text: "LOF-bSI-Basis-D, Version 4.1, Lernziele 1.3, 1.5, 2.3", url: "https://www.bht-berlin.de/fileadmin/oe/fsi/Dateien_BIM/Lernziele_Foundation.pdf"}
  - {text: "Deck 030 Einführung Normen und Deck 035 Vertiefung ISO 19650"}
---

## Einstieg: Was fordert die Ausschreibung? {data-zeit="0" data-art="Einstieg"}

??? punkt "Ein öffentlicher Auftraggeber schreibt Objektplanung „mit BIM nach ISO 19650 und VDI 2552“ aus."
    Die Bekanntmachung nennt zwei Regelwerke mit zusammen über 20 Teilen und Blättern. Welche Teile gelten und was sie regeln, steht nicht in der Bekanntmachung. Formulieren Sie zu zweit drei Fragen, die Sie dem Auftraggeber vor der Abgabe eines Angebots stellen würden. Übung 04 greift Ihre Fragen wieder auf.

    Mögliche Fragen sind: Welche Teile der ISO 19650 und welche Blätter der VDI 2552 gelten, in welchem Ausgabestand? Liegen Auftraggeber-Informationsanforderungen vor? Welche Anwendungsfälle sind gefordert?

??? punkt "Der Verweis auf eine Normenreihe ersetzt keine Anforderung."
    Ein Angebot lässt sich erst kalkulieren, wenn klar ist, welche Informationen wann und in welcher Form zu liefern sind. Diese Angaben stehen in den Auftraggeber-Informationsanforderungen (Seite 06). Die Normen legen den Rahmen fest, in dem diese Anforderungen formuliert werden.

## 1 Normungsebenen und Verbindlichkeit {data-zeit="5" data-art="Inhalt"}

??? punkt "BIM-Normen entstehen auf drei Ebenen: international bei ISO, europäisch bei CEN und national bei DIN."
    Bei ISO bearbeitet das Komitee ISO/TC 59/SC 13 die Normen zum Informationsmanagement. Bei CEN ist das Komitee CEN/TC 442 zuständig. Bei DIN spiegelt ein Arbeitsausschuss im Normenausschuss Bauwesen diese Arbeit <span class="pruefen">zu prüfen</span>. Eine Norm mit dem Kürzel DIN EN ISO gilt auf allen drei Ebenen.

    Der Fachbereich BIM bei DIN gliedert seine Arbeit in vier Arbeitsausschüsse: Strategie, Terminologie und Infrastruktur; Datenaustausch; Informationsmanagement mit BIM; Datenstrukturen für BIM-Kataloge (Deck 030, Folie 5). Alle derzeit gültigen und in Bearbeitung befindlichen Normen und Richtlinien listet buildingSMART Deutschland unter buildingsmart.de/normen-und-richtlinien. Über die Bibliothek der Hochschule haben Sie kostenlos Zugriff auf alle Normen.

??? punkt "VDI-Richtlinien ergänzen die Normen um Festlegungen für die deutsche Praxis."
    Der Verein Deutscher Ingenieure gibt mit VDI 2552 eine Richtlinienreihe zu BIM heraus. Einige Blätter entstehen gemeinsam mit buildingSMART Deutschland oder mit DIN. Das erkennen Sie an Kürzeln wie VDI/bS oder VDI/DIN.

??? punkt "Normen und Richtlinien werden erst durch Vereinbarung im Vertrag verbindlich."
    Eine Norm ist ein Regelwerk, das Fachleute im Konsens erarbeiten. Für BIM-Projekte gilt sie nur, wenn der Vertrag auf sie verweist. Der Verweis sollte den Teil und den Ausgabestand nennen. Ein allgemeiner Verweis auf „ISO 19650“ lässt offen, welche Anforderungen gemeint sind.

??? punkt praxis "Praxisproblem: Der Vertrag verweist auf „BIM nach ISO 19650“ ohne Teil und Ausgabestand."
    **Befund.** Auftraggeber und Architekturbüro streiten, ob eine Prüfung der Modelle vor dem Teilen geschuldet ist. Der Auftraggeber beruft sich auf ISO 19650-4, das Büro auf den Vertragstext.

    **Ursache.** Der Vertrag verweist auf die Normenreihe als Ganzes. Welche Teile gelten und in welcher Fassung, ist offen. Zu Teil 1 liegt zudem seit 2026 ein Entwurf einer Neufassung vor.

    **Abhilfe.** Der Vertrag nennt Teil und Ausgabestand, zum Beispiel DIN EN ISO 19650-2:2019-08, und verweist auf die AIA, die die Anforderungen konkretisieren. Auf Entwürfe wird nur verwiesen, wenn die Parteien das ausdrücklich vereinbaren.

## 2 Die Normenreihe ISO 19650 {data-zeit="10" data-art="Inhalt"}

??? punkt "ISO 19650 ist das Rahmenwerk für das Informationsmanagement mit BIM."
    ISO 19650 ist eine internationale Normenreihe für das Informationsmanagement mit BIM. Ihr Fokus liegt auf Organisation, Prozessen und Informationsflüssen. Sie gilt für Hochbau und Infrastruktur über den gesamten Lebenszyklus (Deck 035, Folie 7).

    BIM braucht verbindliche Regeln für Informationsbedarf, Prozesse und Verantwortung. Ziel der Norm sind zuverlässige, prüfbare und wiederverwendbare Informationen. Die Norm ist softwareneutral, lebenszyklusorientiert und für kleine wie große Projekte anwendbar (Deck 035, Folie 9).

    | ISO 19650 ist | ISO 19650 ist nicht |
    | --- | --- |
    | ein Rahmenwerk für Informationsmanagement mit Rollen, Prozessen, Informationscontainern und CDE | eine Modellierungsrichtlinie |
    | | ein Softwarestandard |
    | | ein Ersatz für LOD- oder LOI-Angaben |

    Das Ergebnis sind zwei verlässliche Informationsmodelle: das PIM für das Projekt und das AIM für den Betrieb (Deck 035, Folie 10).

    ![Ablauf nach ISO 19650: Aus den Zielen der Organisation (OIR) folgen Anforderungen für den Betrieb (AIR) und für das Projekt (PIR). Daraus entstehen die Austauschanforderungen (EIR, in Deutschland AIA) mit dem Informationsbedarf je Objekt. Im Projekt entsteht das PIM in der CDE. Bei der Übergabe wird es Grundlage des AIM. Darunter die Zuordnung der Teile 1 bis 6.](abb/04-iso19650-ueberblick.svg "Eigene Darstellung nach Deck 035, Folien 12, 13 und 15"){.abb .breit}

??? punkt "ISO 19650 besteht aus sechs veröffentlichten Teilen."
    | Teil | Gegenstand | Deutsche Ausgabe |
    | --- | --- | --- |
    | 1 | Begriffe und Grundsätze | DIN EN ISO 19650-1:2019-08 |
    | 2 | Planungs-, Bau- und Inbetriebnahmephase (Bereitstellungsphase) | DIN EN ISO 19650-2:2019-08 |
    | 3 | Betriebsphase der Assets | DIN EN ISO 19650-3:2021-03 |
    | 4 | Informationsaustausch | DIN EN ISO 19650-4:2023-06 |
    | 5 | Sicherheitsbewusstes Informationsmanagement | DIN EN ISO 19650-5:2021-03 |
    | 6 | Gesundheit und Sicherheit | DIN EN ISO 19650-6:2025-10 |

    Die Ausgabestände sind dem Inhaltsverzeichnis von DIN Media entnommen (Stand 10.12.2026). Eine Neufassung von Teil 1 liegt als Entwurf DIN EN ISO 19650-1:2026-04 vor.

??? punkt "Teil 1 legt Begriffe und Grundsätze fest, auf die alle anderen Teile aufbauen."
    Teil 1 ist die Grundlage der gesamten Normenreihe. Er enthält drei Kernideen (Deck 035, Folie 12):

    1. Die Informationsanforderungen bilden eine Kaskade von OIR über AIR und PIR bis zu den EIR. Die EIR sind das zentrale, vertragliche Dokument des Auftraggebers. In Deutschland heißen sie AIA (Seite 06).
    2. Informationen liegen in Informationscontainern mit Metadaten und Status in der CDE (Seite 08).
    3. PIM und AIM sind die zentralen Ergebnisse. Teil 1 enthält keine Prozessschritte.

??? punkt "Das PIM ist mehr als das 3D-Modell, das AIM wird im Betrieb fortgeschrieben."
    Das PIM (Projektinformationsmodell) ist die strukturierte Gesamtheit aller Informationen, die für Planung, Bau und Inbetriebnahme erforderlich sind und erzeugt werden. Ein 3D-Modell ist nur ein möglicher Bestandteil des PIM. Zum PIM gehören auch 2D-Pläne, Listen, Protokolle, Termin- und Kostendaten. Nicht jedes PIM ist nur ein Modell, aber jedes Modell kann Teil eines PIM sein (Deck 035, Folie 5).

    Mit dem Projektabschluss folgt eine kontrollierte Übergabe. Geprüfte Informationen werden übernommen und bilden die Grundlage des AIM (Asset-Informationsmodell) für den Betrieb. Das AIM ist kein Endstand. Es wird im Betrieb fortgeschrieben (Deck 035, Folie 15). Seite 02 vertieft PIM und AIM.

??? punkt "Wie viel Information ein Container enthalten muss, beschreibt der Informationsbedarf (LOIN)."
    ISO 19650-1 verwendet den Begriff Level of Information Need (LOIN), deutsch Informationsbedarfstiefe. Nach Abschnitt 11.2 wird die Informationsbedarfstiefe jeder Lieferung nach ihrem Zweck bestimmt, mit Qualität, Quantität und Granularität der Informationen. Maßgeblich ist die Mindestmenge an Informationen, die eine Anforderung erfüllt. Was darüber hinausgeht, bezeichnet die Norm als Verschwendung. Die EIR legen den Informationsbedarf je Austausch fest. Wie dieser Bedarf im Einzelnen beschrieben wird, regelt DIN EN ISO 7817-1:2024-11. Seite 09 behandelt LOIN ausführlich.

??? punkt "Teil 2 beschreibt die Prozessschritte der Bereitstellungsphase von der Bewertung des Bedarfs bis zum Projektabschluss."
    Teil 2 gilt für die Projektphase mit Planung, Bau und Inbetriebnahme. Er ist die normative Grundlage für AIA und BAP (Deck 035, Folie 16). Der Prozess lässt sich in vier Abschnitte gliedern (Deck 035, Folie 17):

    | Abschnitt | Inhalt |
    | --- | --- |
    | Bedarf und Anforderungen festlegen | Informationsbedarf des Auftraggebers |
    | Ausschreibung und Angebot | EIR, BAP vor der Beauftragung |
    | Beauftragung und Mobilisierung | BAP nach der Beauftragung, CDE, Rollen |
    | Kollaborative Informationserstellung | Erstellung, Prüfung, Übergabe |

    Die Norm selbst beschreibt in Abschnitt 5 acht Aktivitäten des Informationsmanagementprozesses: Bedarfsbewertung (5.1), Ausschreibung (5.2), Angebotsabgabe (5.3), Informationsbestellung (5.4), Mobilisierung (5.5), kollaborative Erzeugung von Informationen (5.6), Bereitstellung von Informationsmodellen (5.7) und Projektabschluss (5.8). Für jeden Schritt nennt Teil 2 die verantwortliche Partei.

    In der Mobilisierung (Abschnitt 5.5) legt das Team Rollen, Verantwortlichkeiten und Funktionen des Informationsmanagements fest. Es legt außerdem Struktur, Status, Benennung, Freigaben und Revisionen in der CDE fest sowie Methoden und Prüfregeln zur Qualitätssicherung (Deck 035, Folie 18).

    Bei der kollaborativen Erstellung erzeugt jede Disziplin Informationen in eigener Verantwortung, aber nach gemeinsamen Regeln. Die CDE ist die einzige verbindliche Quelle (Single Source of Truth). Sie ist kein Ablageordner, sondern ein kontrolliertes System mit Status: Informationscontainer mit Status statt „Dateien versenden“ (Deck 035, Folie 20). Die Seiten 06 und 07 greifen diese Schritte auf.

??? punkt "Teil 2 verlangt, dass das Bereitstellungsteam seine Fähigkeit und Kapazität nachweist."
    Nach Abschnitt 5.3.3 bewertet jedes Aufgabenteam bei der Angebotsabgabe seine Fähigkeit und Kapazität, die geforderten Informationen zu liefern. Abschnitt 5.3.4 fasst das für das gesamte Bereitstellungsteam zusammen. Das Team muss zeigen, dass es die Anforderungen fachlich und organisatorisch erfüllen kann. Diese Bewertung ist die Grundlage für Kompetenzabfragen in Vergaben, für Rollenbeschreibungen und für nachvollziehbare Qualifikationskriterien. Es geht dabei nicht nur um Softwarekenntnis. Es geht um die Fähigkeit, den Informationsprozess einzuhalten. Die Mobilisierung ist der Start des Systems. Dort entscheidet sich der Projekterfolg (Deck 035, Folien 18 und 19; Abschnittsnummern nach dem Normtext korrigiert).

??? punkt "Teil 3 überträgt die Logik auf die Betriebsphase."
    Projekte sind phasenorientiert, der Betrieb ist ereignisorientiert. Informationsbedarfe entstehen durch Wartungszyklen, Störungen, Umbauten, Inspektionen oder Compliance-Anforderungen. Das AIM ist im Betrieb die zentrale Informationsbasis. Es wird fortgeschrieben und muss organisatorisch gepflegt werden, mit Verantwortlichkeiten und Prozessen (Deck 035, Folien 21 und 22).

??? punkt "Teil 4 regelt, wie ein Informationscontainer vor dem Statuswechsel geprüft wird."
    Ein Informationscontainer wird geprüft, bevor er geteilt oder veröffentlicht wird. Teil 4 legt Kriterien für diese Prüfung fest. Die Prüfung verhindert, dass ungeprüfte Stände in den Umlauf gelangen (Seite 08).

    Deck 035, Folien 23 und 24, fasst Teil 4 in drei Aussagen: Er regelt den einzelnen Informationsaustausch, er legt die Status geteilt, veröffentlicht und archiviert fest, und er nennt Qualitätskriterien für Informationen. Die Status geteilt und veröffentlicht sind zentrale Kontrollpunkte. Geteilt bedeutet: Die Information steht dem Team zur Koordination zur Verfügung, ist aber noch nicht als Endstand akzeptiert. Veröffentlicht bedeutet: Die Information ist geprüft und akzeptiert und kann für den vorgesehenen Zweck verwendet werden, zum Beispiel für Ausschreibung, Ausführung oder Übergabe. Archiviert stellt die Nachvollziehbarkeit sicher. Entscheidend ist: Statuswechsel sind Entscheidungen, keine Dateibewegungen.

??? punkt "Die Teile wirken zusammen: Teil 1 ist die Sprache, Teil 2 und 3 sind die Prozesse, Teil 4 sichert die Qualität, Teil 5 die Sicherheit."
    Teil 1 definiert Begriffe, Prinzipien und die Informationslogik. Teil 2 und Teil 3 setzen den Prozess im Projekt und im Betrieb um. Teil 4 sichert die Qualität an den Austauschpunkten. Teil 5 ergänzt Sicherheitsanforderungen (Deck 035, Folie 26).

    Für die Praxis folgen daraus drei Kernaussagen (Deck 035, Folie 27). Erstens: Ohne klar definierte AIA gibt es keinen steuerbaren Prozess, und BIM wird zur Modellierungsübung. Zweitens: Die Mobilisierung ist ernst zu nehmen, einschließlich des Nachweises von Fähigkeit und Kapazität nach den Abschnitten 5.3.3 und 5.3.4. Drittens: Die CDE ist eine kontrollierte Umgebung mit Status und keine Dateiablage.

??? punkt "Teil 5 und Teil 6 behandeln besondere Arten von Informationen."
    Teil 5 behandelt Informationen, deren Veröffentlichung die Sicherheit eines Bauwerks oder seiner Nutzer gefährdet, zum Beispiel Lagepläne von Sicherheitseinrichtungen. Deck 035, Folie 25, nennt drei Kernpunkte: eine risikobasierte Festlegung der Sicherheitsbelange, den Schutz sensibler Informationen über den Lebenszyklus und die Lieferkette sowie die besondere Bedeutung bei öffentlichen Auftraggebern und kritischen Infrastrukturen (KRITIS). Der Schutzbedarf hängt vom Asset und vom Kontext ab. Die Norm verlangt, Risiken systematisch zu erkennen und angemessene Maßnahmen festzulegen, zum Beispiel ein Rollen- und Rechtekonzept, eine Klassifizierung der Informationen und Regeln für den Umgang mit sensiblen Plänen oder Betriebsdaten. Es geht nicht darum, alles maximal zu sperren, sondern angemessen und nachvollziehbar zu schützen. Seite 08 vertieft die Informationssicherheit. Teil 6 behandelt Informationen zu Gesundheit und Arbeitssicherheit über den Lebenszyklus, zum Beispiel Gefährdungen bei Wartungsarbeiten.

## 3 Die Richtlinienreihe VDI 2552 {data-zeit="35" data-art="Inhalt"}

??? punkt "VDI 2552 gliedert BIM in Blätter, die jeweils ein Thema für die deutsche Praxis regeln."
    | Blatt | Thema | Ausgabe |
    | --- | --- | --- |
    | 1 | Grundlagen | 2020-07 |
    | 2 | Begriffe | 2022-08 |
    | 3 | Modellbasierte Mengenermittlung | 2018-05 |
    | 4 | Anforderungen an den Datenaustausch | 2020-08 |
    | 5 | Datenmanagement | 2018-12 |
    | 6 | Betrieb | 2026-04 |
    | 7 | Prozesse | 2020-06 |
    | 8.1 bis 8.3 | Qualifikationen | 2019-01 bis 2022-10 |
    | 9 | Klassifikationssysteme | 2022-03 |
    | 10 | AIA und BAP | 2021-02 |
    | 11.x | Informationsaustauschanforderungen je Anwendungsfall | ab 2020-07 |
    | 12.1, 12.2 | Struktur und Metadaten von BIM-Anwendungsfällen | Entwurf 2022-10, 2024-03 |

    Stand nach dem Inhaltsverzeichnis von DIN Media vom 10.12.2026. Zu Blatt 4 und Blatt 8.1 liegen 2026 neue Entwürfe vor.

    Deck 030, Folie 8, beschreibt die Reihe so: VDI 2552 ist eine Richtlinie des Vereins Deutscher Ingenieure (VDI) und beschreibt die Anwendung von BIM in Planung, Konstruktion und Betrieb von Gebäuden und Infrastruktur. Sie dient als Leitfaden für die Nutzung von BIM in der Bauindustrie und legt fest, wie BIM-Modelle erstellt, genutzt und weitergegeben werden sollten. Sie sollte bei Planung und Durchführung von BIM-Projekten berücksichtigt werden, um eine hohe Qualität und Integrität der Modelle zu gewährleisten und eine effektive Zusammenarbeit zu ermöglichen. Die Folie nennt VDI 2552 eine „wichtige Norm“. Formal ist VDI 2552 eine Richtlinie und keine Norm.

??? punkt "Die Blätter 11.1 bis 11.8 beschreiben Informationsaustauschanforderungen für einzelne Anwendungsfälle."
    Deck 030, Folien 9 und 10, listet die Blätter der Reihe mit ihrem Bearbeitungsstand auf. Die Folie kennzeichnet Entwürfe mit (E) und Blätter in Planung mit (P).

    | Blatt | Thema nach Deck 030, Folie 10 |
    | --- | --- |
    | VDI/DIN EE 2552 | Struktur von BIM-Anwendungsfällen (P) |
    | 11.1 | Informationsaustauschanforderungen zu BIM-Anwendungsfällen |
    | 11.2 | Schlitz- und Durchbruchsplanung (E) |
    | 11.3 | Schalungs- und Gerüsttechnik (Ortbetonbauweise) |
    | 11.4 | Ökobilanzierung (P) |
    | 11.5 | Aufzugstechnik (E) |
    | 11.6 | Brandschutz (P) |
    | 11.7 | Türplanung (P) |
    | 11.8 | Fabrikplanung (P) |

    <span class="pruefen">Bearbeitungsstände nach Deck 030 (WS 2023/24); aktuelle Ausgaben bei DIN Media zu prüfen</span>

??? punkt "Blatt 2 sorgt für einheitliche Begriffe, Blatt 4 für einheitliche Regeln beim Datenaustausch."
    Blatt 2 erläutert Begriffe bei der Anwendung der BIM-Methodik für die an Planung, Bau und Betrieb Beteiligten. Gleichlautende Begriffe erlauben eine einheitliche und eindeutige Aussage und bauen Missverständnissen vor (Deck 030, Folie 11).

    Für Blatt 4 gilt grundsätzlich: „Alle Modelle und Modellelemente sind dem Zweck ihrer Nutzung entsprechend zu erstellen.“ (Deck 030, Folie 12). Deck 030, Folie 13, zitiert drei weitere Aussagen aus Blatt 4:

    - „Ein LOD ist erst vollständig, wenn sowohl LoG als auch LoI modelliert sind.“
    - „LoG und LoI können unterschiedliche Ausarbeitungsgrade je nach Anwendungsfall und Planungsphase aufweisen und sind im Bezug zueinander zu entwickeln.“
    - „Um die Modelle inhaltlich und datentechnisch nicht zu überfrachten und bei größeren Projekten handhabbar zu halten, ist bei Auftragsvergabe zu entscheiden, ob Modellelemente als 3-D-Modellkörper im Modell dargestellt werden oder ob sie als ergänzende Informationen zur Ausprägung eines Modellelements vorhanden sein können.“

    Deck 020, Folie 37, nennt die Anforderungen an den Datenaustausch nach Blatt 4: Koordinatensystem, Koordinatenursprungsmarkierung, Modellstruktur, ebenenweise erfolgende Gliederung, Lagezuordnung der Modellelemente, Bauteilschichten, Planmaßstäblichkeit, Modellierungsgenauigkeit, Elementkollision, Elementdopplung, Durchbrüche und Elementattributierung. Die Folie empfiehlt einen Testlauf am Projektbeginn. Seite 08 zeigt, wie ein solcher Testlauf die Lage der Modelle prüft.

    <span class="pruefen">Wortlaut nach Deck 030, Folien 12 und 13, am Richtlinientext zu prüfen</span>

??? punkt "Blatt 7 beschreibt Prozesse, Blatt 8.1 bis 8.3 die Qualifikationen."
    Ziel von Blatt 7 ist die Darstellung von Methoden zur Prozessbeschreibung eines BIM-Prozesses über den Lebenszyklus eines Bauwerks. Blatt 7 zeigt den Zusammenhang zwischen AIA, BAP und Informationslieferung (IL) auf. Die Anforderungen an den Informationsaustausch beschreibt es mit vier Kriterien: Aktualität, Quantität, Qualität und Terminierung (Deck 030, Folie 14).

    Blatt 8.1 definiert Grundlagen für die Aus-, Fort- und Weiterbildung von BIM-Basiskenntnissen. Es gibt Rahmenbedingungen für den Ablauf von Aus-, Fort- und Weiterbildungen vor, also Kompetenzen, Qualifikationen und Lehrinhalte. Blatt 8.2 beschreibt vertiefte Kenntnisse, Blatt 8.3 Fertigkeiten (Deck 030, Folien 15 und 16). Abschnitt 5 von Blatt 8.1 gliedert die Basiskenntnisse in zwölf Themen (Deck 030, Folie 16):

    | Abschnitt | Thema |
    | --- | --- |
    | 5.1 | Einführung |
    | 5.2 | Aktuelle und in Entwicklung befindliche Normen und Richtlinien |
    | 5.3 | Mehrwerte und Herausforderungen bei Einführung und Anwendung von BIM |
    | 5.4 | Anwendungsformen von BIM |
    | 5.5 | Objektorientierter Modellaufbau |
    | 5.6 | BIM-Implementierung im Unternehmen entlang der fünf BIM-Faktoren |
    | 5.7 | BIM-Implementierung im Projekt/Objekt |
    | 5.8 | Überblick BIM-Werkzeuge in lokalen und vernetzten Systemen |
    | 5.9 | Koordinierung |
    | 5.10 | Übergabe |
    | 5.11 | Rechtliche Aspekte |
    | 5.12 | Perspektiven |



??? punkt "Blatt 10 beschreibt Aufbau und Inhalt von AIA und BAP."
    Blatt 10 befasst sich mit den Prozessen rund um Beschaffung und Lieferung von Daten und Informationen an Planungs- und Bauvorhaben, konkret mit AIA und BAP, unter Berücksichtigung der Verwaltungsprozesse (Deck 030, Folie 17). Die AIA beschreiben die Anforderungen des Auftraggebers an die Informationslieferungen des Auftragnehmers zur Erreichung der definierten BIM-Ziele und -Anwendungsfälle. Dazu gehört, dass die Informationen zum festgelegten Zeitpunkt in der geforderten Quantität und Qualität zur gemeinschaftlichen Nutzung vorliegen. Es gilt Methodenfreiheit: Die AIA beschreiben die Informationen, die der Auftraggeber bekommen möchte. Der BAP beschreibt den Prozess zur Umsetzung der in den AIA gesetzten Anforderungen (Deck 030, Folie 18).

    Kurz gesagt: Die AIA beschreiben, welche Informationen der Auftraggeber benötigt. Der BAP beschreibt, wie das Projektteam diese Informationen liefert. Die Seiten 06 und 07 bauen auf Blatt 10 auf.

??? punkt "Die Blätter 11 und 12 verbinden Anwendungsfälle mit konkreten Austauschanforderungen."
    Blatt 12.1 beschreibt, wie ein Anwendungsfall strukturiert beschrieben wird. Die Blätter 11.x legen für einzelne Anwendungsfälle fest, welche Informationen ausgetauscht werden, zum Beispiel für die Schlitz- und Durchbruchsplanung. Seite 05 nutzt diese Struktur.

??? punkt "DIN EN ISO 7817-1 legt fest, wie die Informationstiefe beschrieben wird."
    Die Norm beschreibt die Methode für den Level of Information Need (LOIN), deutsch Informationsbedarfstiefe. LOIN beschreibt Geometrie, alphanumerische Information und Dokumentation getrennt. Die Ausgabe DIN EN ISO 7817-1:2024-11 ersetzt DIN EN 17412-1:2021-06. Ältere AIA und Fachartikel nennen deshalb noch die alte Nummer. Seite 09 behandelt LOIN ausführlich und zeigt die Entwicklung von den LOD-Stufen bis zur heutigen Norm.

## 4 Reifestadien von BIM {data-zeit="45" data-art="Inhalt"}

??? punkt "Der Reifegrad von BIM wird in vier Stadien beschrieben, Stage 0 bis Stage 3."
    | Stadium | Kennzeichen |
    | --- | --- |
    | Stage 0 | 2D, unstrukturiert, Austausch von Dateien und Plänen, keine gemeinsamen Standards |
    | Stage 1 | „Managed CAD“: Standards und Struktur je Organisation, gegebenenfalls gemeinsamer Datenraum, aber begrenzte Kollaboration |
    | Stage 2 | Kollaboratives Arbeiten mit CDE, definierten Informationsanforderungen, Rollen, Status und Revision, Qualitätssicherung; föderierte, koordinierte Modelle. Durchgängiger Einsatz von ISO 19650 |
    | Stage 3 | Voll integriertes, hochgradig vernetztes Modell-Ökosystem mit starker Datenintegration, „Single Source“ als Zielbild |

    Quelle: Deck 100b „BIM-Ziele der Ministerien“, Folie 9. DIN EN ISO 19650-1, Abschnitt 4.2 und Bild 1, zeigt die Stufen 1, 2 und 3. Die Norm wird hauptsächlich in Stufe 2 angewendet, die sie auch „BIM nach ISO 19650“ nennt. Stage 0 stammt aus dem britischen Reifegradmodell und kommt in der Norm nicht vor.

??? punkt "Stage 0 bis 3 sind ein Reifegradmodell und nicht die acht Aktivitäten aus ISO 19650-2."
    ISO 19650 beschreibt Prozesse, Rollen, CDE und Informationsanforderungen. Das entspricht dem, was Stage 2 unter „kollaborativ gemanagt“ versteht. Auch hier wird von „Reifegrad“ gesprochen, allerdings in Bezug auf BIM insgesamt. Verwechseln Sie diesen Begriff nicht mit den Detaillierungsstufen von Bauteilen im Modell (Seite 09). Treffender ist der Begriff Reifestadien von BIM.

??? punkt "Der Masterplan BIM des Bundes verwendet eigene Stufen, die nicht mit den Stufen der ISO 19650-1 übereinstimmen."
    Der Stufenplan von 2015 und der Masterplan BIM für Bundesbauten beschreiben, ab wann und in welchem Umfang der Bund BIM fordert. Diese Stufen beziehen sich auf die Einführung bei öffentlichen Auftraggebern. Seite 13 behandelt den Masterplan <span class="pruefen">zu prüfen: aktuelle Stufenbezeichnung im Masterplan</span>.

??? punkt "Ergänzung: Die Reifestadien gehen auf das britische Reifegradmodell zurück."
    Die Stadien 0 bis 3 aus Deck 100b „BIM-Ziele der Ministerien“, Folie 9, stammen aus dem Vereinigten Königreich. Mark Bew und Mervyn Richards haben 2008 ein Reifegradmodell für BIM vorgestellt, das als Bew-Richards-Keil bekannt ist. Die britische Regierung hat 2011 in ihrer Construction Strategy gefordert, dass öffentliche Projekte bis 2016 die Stufe 2 erreichen. Die britische Normenreihe PAS 1192 beschrieb diese Stufe 2. Aus PAS 1192 ist die ISO 19650 hervorgegangen. DIN EN ISO 19650-1, Abschnitt 4.2 mit Bild 1, übernimmt die Stufen 1 bis 3 und nennt die Stufe 2 „BIM nach ISO 19650“.

    | Stadium | Beispiel aus einem Planungsbüro |
    | --- | --- |
    | Stage 0 | Das Büro zeichnet in 2D-CAD und verschickt Pläne als PDF per E-Mail. Jede Fachplanung benennt Dateien nach eigenem Schema. |
    | Stage 1 | Das Büro modelliert in 3D und hat eigene Vorlagen und Benennungsregeln. Mit den Fachplanern tauscht es weiterhin PDF-Pläne aus. |
    | Stage 2 | Alle Fachplanungen liefern Fachmodelle als IFC in eine gemeinsame Datenumgebung. AIA, BAP, Status und Prüfregeln sind vereinbart. Die BIM-Koordination führt die Modelle zu einem Koordinationsmodell zusammen. |
    | Stage 3 | Alle Beteiligten arbeiten auf einer gemeinsamen, vernetzten Datenbasis, die vom Entwurf bis zum Betrieb fortgeschrieben wird. Dieses Stadium ist bisher ein Zielbild. |

    <span class="pruefen">Ergänzung, nicht aus den Folien. Angaben zu Bew/Richards 2008 und zur UK Construction Strategy 2011 an der Primärquelle zu prüfen; Beispiele sind eigene Beispiele</span>

## 5 Entwicklung von Leitfäden, Normen und Plänen in Deutschland {data-zeit="48" data-art="Inhalt"}

??? punkt "Seit 2013 haben Bund, Verbände und Normung BIM in Deutschland schrittweise vorangetrieben."
    Deck 030, Folien 6 und 7, zeigt die Entwicklung als Zeitstrahl.

    | Jahr | Ereignis nach Deck 030, Folien 6 und 7 |
    | --- | --- |
    | 2013 | BIM-Leitfaden für Deutschland des BMVBS, veröffentlicht im November 2013 |
    | 2015 | Gründung der Reformkommission Bau von Großprojekten; Gründung des DIN-Ausschusses zum Thema Building Information Modeling |
    | 2015/2016 | Stufenplan Digitales Planen und Bauen des BMVI (veröffentlicht im Dezember 2015): Ziel ist BIM bis 2020 als neuer Standard für Verkehrsinfrastrukturprojekte |
    | 2016 | BIM-Agenda: VDI-Richtlinien zur Zielerreichung, veröffentlicht im September 2016 |
    | 2017 | Erlass des Bundesbaus für Bauvorhaben über 5 Millionen Euro; BAK-Leitfaden „BIM für Architekten“, veröffentlicht im Oktober 2017 |
    | 2019 | AHO-Heft Nr. 11 „Leistungsbild BIM – BIM-Methode im Planungsprozess der HOAI“, Januar 2019 |
    | ab 2019 | BIM4INFRA2020: Leitfaden und Muster für AIA und BAP |
    | 2021 | Masterpläne, unter anderem Masterplan BIM im Bundesbau; BMVI und BMI starten das gemeinsame Kompetenzzentrum BIM Deutschland |

    Deck 030, Folie 6, ordnet den Stufenplan dem Jahr 2016 zu, Folie 7 nennt Dezember 2015 als Veröffentlichung. Seite 13 behandelt die Masterpläne und die Rolle von BIM Deutschland.

    <span class="pruefen">Jahreszahl Erlass Bundesbau und Jahr BIM4INFRA2020 zu prüfen</span>

## Übung 04: Fragen den Regelwerken zuordnen {.uebung data-zeit="50" data-art="Übung" data-dauer="ca. 25 min, Partnerarbeit"}

Die Übung prüft die Lernziele 1.3, 1.5 und 2.3.

??? punkt "Material"
    Ein Architekturbüro bereitet ein Angebot für die Ausschreibung aus dem Einstieg vor. Im Büro werden sechs Fragen gesammelt. Vergleichen Sie sie vor der Bearbeitung mit Ihren drei Fragen aus dem Einstieg.

    | Nr. | Frage des Büros |
    | --- | --- |
    | 1 | Welche Bedeutung hat der Begriff Informationscontainer in den Unterlagen? |
    | 2 | Welche Schritte sind zwischen Beauftragung und erster Lieferung durchzuführen? |
    | 3 | Wie wird ein Modell geprüft, bevor es für die Fachplanungen geteilt wird? |
    | 4 | Wie wird mit dem Lageplan der Einbruchmeldeanlage umgegangen? |
    | 5 | Welche Kapitel muss unser BIM-Abwicklungsplan enthalten? |
    | 6 | Wie wird beschrieben, welche Merkmale eine Tür in Leistungsphase 5 tragen muss? |

| Teil | Aufgabe | Erwartetes Ergebnis |
| --- | --- | --- |
| a | Ordnen Sie jeder Frage das Regelwerk und den Teil oder das Blatt zu, das die Frage beantwortet. | Sechs Zuordnungen mit Teil oder Blatt |
| b | Begründen Sie die Zuordnung zu Frage 3 und Frage 4 in je einem Satz. | Zwei Begründungssätze |
| c | Ordnen Sie die Arbeitsweise des Büros einem Reifestadium von BIM (Stage 0 bis 3) zu. Das Büro modelliert in Revit und verschickt Pläne als PDF per E-Mail. | Ein Stadium mit Begründung |
| d | Formulieren Sie den Verweis auf ISO 19650 so, dass er im Vertrag eindeutig ist. | Ein Satz mit Teil und Ausgabestand |

??? punkt loesung "Musterlösung"
    **Teil a**

    | Nr. | Regelwerk |
    | --- | --- |
    | 1 | DIN EN ISO 19650-1, Abschnitt Begriffe |
    | 2 | DIN EN ISO 19650-2, Prozessschritte der Mobilisierung |
    | 3 | DIN EN ISO 19650-4, Prüfung vor dem Statuswechsel |
    | 4 | DIN EN ISO 19650-5, schutzbedürftige Informationen |
    | 5 | VDI 2552 Blatt 10, Aufbau des BAP |
    | 6 | DIN EN ISO 7817-1 für die Struktur der Informationstiefe, ergänzend VDI/bS 2552 Blatt 11.7 Türplanung |

    Bei Frage 6 ist jede der beiden Angaben allein als richtig zu werten.

    **Teil b**

    - Frage 3: Teil 4 legt Kriterien fest, nach denen ein Informationscontainer vor dem Teilen oder Veröffentlichen geprüft wird.
    - Frage 4: Der Lageplan der Einbruchmeldeanlage ist eine schutzbedürftige Information, deren Umgang Teil 5 regelt.

    **Teil c**

    Stage 1. Das Büro arbeitet modellbasiert mit eigenen Standards, tauscht aber PDF-Pläne per E-Mail aus. Gemeinsame Datenumgebung, Status und Kollaboration fehlen, deshalb ist Stage 2 nicht erreicht. Stage 0 ist ebenfalls vertretbar, wenn begründet wird, dass der Austausch nur aus unstrukturierten 2D-Dateien besteht.

    **Teil d**

    Beispiel: „Das Informationsmanagement erfolgt nach DIN EN ISO 19650-2:2019-08 in Verbindung mit den Auftraggeber-Informationsanforderungen in Anlage 3.“

    **Bewertung**

    | Teil | Punkte | Kriterium |
    | --- | --- | --- |
    | a | 6 | Je richtige Zuordnung 1 Punkt |
    | b | 2 | Je Begründung 1 Punkt |
    | c | 2 | 1 Punkt Stadium, 1 Punkt Begründung |
    | d | 2 | 1 Punkt Teil, 1 Punkt Ausgabestand |
    | Summe | 12 | Bestanden ab 7 Punkten |

    Häufiger Fehler in Teil a: Studierende ordnen Frage 3 dem Teil 2 zu. Teil 2 nennt die Prüfung als Prozessschritt, die Prüfkriterien stehen in Teil 4.
