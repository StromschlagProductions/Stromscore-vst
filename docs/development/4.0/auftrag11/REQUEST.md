# STROMSCORE 4.0 – Auftrag 11
## Überarbeitung nach praktischer Anwenderabnahme

### 1. Ausgangslage

Der Windows-Testbuild mit den Aufträgen 01–10 wurde praktisch in Studio One getestet.

Die musikalischen Ergebnisse, der globale DICHTE-Regler und das grundlegende Custom-Konzept werden positiv beurteilt.

Konkreter Verbesserungsbedarf besteht bei der automatischen CC-Ausdrucksgestaltung und der Bedienung des Custom Builders.

Die ergänzende CC-Forschung wurde bereits abgeschlossen und lokal im Commit `5fbb591` gesichert.

Maßgebliche Forschungsgrundlagen:

- `docs/development/4.0/auftrag11/CC_EXPRESSION_RESEARCH.md`
- `docs/development/4.0/auftrag11/research/REFERENCE_CC_CURVES.pdf`
- Zugehörige Messdaten und Analysewerkzeuge.

Diese Forschung unmittelbar für die Implementierung nutzen. Keine erneute Durchführung der bereits abgeschlossenen Untersuchungen.

### 2. GUI-Fehler im MIDI/CC-Bereich beheben

Reproduzierbarer Anwenderbefund:

MIDI / CC → Ausgang: CC-Bereiche → Kanalauswahl.

Beim Anklicken des Dropdown-Pfeils schließt sich das gesamte CC-Bereichsfenster. Andere MIDI-Kanäle lassen sich dadurch nicht auswählen.

Die Ursache im Zusammenspiel zwischen ComboBox, PopupMenu und dem editorverwalteten CallOutBox-Fenster untersuchen und beheben.

Alle 16 Kanäle müssen zuverlässig auswählbar sein. Die jeweiligen CC-Bereiche müssen korrekt angezeigt, bearbeitet und gespeichert werden können.

Bestehende sichere Fensterlebensdauer und Ownership erhalten.

Den tatsächlichen Bedienablauf einschließlich Öffnen des Dropdown-Menüs prüfen, nicht lediglich programmatisch den Kanalwert ändern.

### 3. Automatische musikalische Ausdrucksgestaltung grundlegend verbessern

Die bisherige Umsetzung aus Auftrag 09 erzeugt im praktischen Einsatz deutlich zu geringe hörbare Ausdrucksbewegungen.

Anwenderbeispiel:

Fläche lang mit Orchesterstreichern, Dynamik- und Ausdrucksbereich jeweils 60–127.

Dynamik steht überwiegend um 97, Ausdruck bewegt sich nur geringfügig um etwa 87–89. Auch bei hoher dramaturgischer Intensität werden keine entsprechend ausgeprägten dynamischen Verläufe wahrgenommen.

Diese Werte sind Beobachtungen, keine Zielwerte für eine Optimierung.

Konkrete Codegrundlage:

- `Source/MusicalExpression.h`
- `ScoreEngine.h`, `dynamicsCc()`
- Vorhandene ExpressionGesture- und ExpressionChannel-Mechanismen.

Die derzeitigen normierten Zielwerte und geringen Bogenamplituden nutzen nach der Abbildung auf den eingestellten CC-Bereich nur einen kleinen Teil der musikalischen Ausdrucksmöglichkeiten.

Außerdem prüfen, ob musikalische Gesten ausreichend früh vorbereitet werden, wie sich überlappende Noten und gehaltene Akkorde auf die Gestenlänge auswirken und wie die Ausdrucksgestaltung vor tatsächlichen Notenenden erfolgt.

### 4. Musikalische Umsetzung auf Grundlage der abgeschlossenen Forschung

Die Ausdrucksautomatik soll das authentische manuelle Einspielen von Orchester-VSTi mit einem Dynamik-/Expression-Fader-Controller nachbilden.

Die bereits ausgewerteten professionellen MIDI-Aufführungsdaten als konkrete Grundlage für die mathematischen Modelle und musikalischen Entscheidungsregeln verwenden.

Insbesondere berücksichtigen:

- Gemessene Start-, Ziel- und Endwerte.
- Amplitude und Dauer dynamischer Bögen.
- Änderungsgeschwindigkeit der Controller.
- Unterschiedliche Grunddynamik ruhiger und kräftiger Passagen.
- Phrasierung vor, während und gegen Ende gehaltener Noten.
- Überlappende Legato-Noten.
- Unterschiedliche Funktionen und zeitliche Beziehungen von CC1 und CC11.
- Unterschiede zwischen gehaltenen Begleitstimmen, Bass und melodischen Vordergrundstimmen.

Grunddynamik, Phrasenentwicklung und Artikulationsverlauf getrennt behandeln.

Musikalisch bestimmte, weich interpolierte Stützpunkte verwenden.

Unterschiedliche musikalische Gesten ermöglichen:

- Crescendo.
- Diminuendo.
- Anschwellen und Ausklingen.
- Getragener, weitgehend stabiler Klang.
- Betonter Einsatz mit anschließender Entspannung.
- Mehrteilige Phrasenentwicklung.

Keine periodische Standardwelle für sämtliche Instrumente.

Die Auswahl und Ausgestaltung dieser Gesten soll sich aus der tatsächlichen Musik ergeben.

Erwartetes Verhalten:

- Neu einsetzende lange Klangflächen können hörbar und natürlich anschwellen.
- Gehaltene Töne und Akkorde besitzen musikalisch sinnvolle dynamische Entwicklung.
- Musikalische Gedanken können vor ihrem Ende behutsam zurückgenommen werden.
- Ruhige Passagen dürfen deutlich zurückhaltender sein als dramatische Passagen.
- Hohe musikalische Intensität darf entsprechend hohe Dynamikwerte erreichen.
- Melodien und Gegenstimmen erhalten eigene Ausdrucksbögen.
- Langbass und unabhängige Pedale bleiben stabiler.
- Kurze Artikulationen werden überwiegend durch Anschlagsdynamik gestaltet.
- Durchgebundene Töne und Legato-Verbindungen werden nicht bei jedem Akkord künstlich neu eingeblendet.

Keine identischen globalen Modulationskurven, kein künstliches Pumpen und keine periodischen Standardwellen über alle Instrumente.

Nicht einfach die bisherigen Bogenamplituden pauschal multiplizieren.

### 5. Individuelle CC-Wertebereiche sinnvoll nutzen

Die eingestellten Minimal- und Maximalwerte sollen einen musikalisch tatsächlich nutzbaren Arbeitsbereich darstellen.

Nicht jede Phrase muss beide Extremwerte erreichen.

Die Automatik darf jedoch nicht grundsätzlich nur in einem engen Teilbereich arbeiten, sodass ihre Wirkung praktisch kaum hörbar ist.

Ausgangswert, Zielwert, Verlauf und Rücknahme aus der musikalischen Situation ableiten.

Die dramaturgische Intensität darf deutlich erkennbaren Einfluss auf die grundlegende Klangenergie haben. Sie darf jedoch nicht als einzige gemeinsame Lautstärkekurve für alle Instrumente dienen.

DICHTE bleibt unabhängig.

Vorhandene frei zuweisbare Controller, Kanalbereiche und gemeinsame Kanalbehandlung erhalten.

Keine weiteren Einstellregler für die Ausdrucksautomatik einführen.

Bei Abschaltung weiterhin alle zuvor gesteuerten eigenen Controller einmalig auf 127 zurücksetzen. Danach keine weitere automatische CC-Ausgabe.

### 6. Musikalischer Nachweis

Anhand tatsächlicher MIDI-/CC-Verläufe nachvollziehbar darstellen, wie lange Streicherflächen, melodische Phrasen und andere Instrumentenrollen dynamisch gestaltet werden.

Insbesondere vollständige zeitliche Kurven untersuchen:

- Vor beziehungsweise beim Toneinsatz.
- Anschwellen.
- Entwicklung während der gehaltenen Note.
- Rücknahme.
- Übergang in die nächste musikalische Phrase.

Unterschiedliche ruhige und intensive Stimmungen berücksichtigen.

Die erzeugten Verläufe mit den bereits ausgewerteten professionellen Aufführungsdaten vergleichen.

Nicht lediglich minimale und maximale Controllerwerte oder die Anzahl gesendeter CC-Ereignisse als Qualitätsnachweis verwenden.

Keine künstliche Verpflichtung, in jeder Phrase den gesamten CC-Bereich abzufahren.

Tatsächlich gemessene Referenzdaten von eigenen musikalischen Modellannahmen unterscheiden.

Die tatsächlich hörbare Wirkung bleibt Gegenstand der praktischen Anwenderabnahme mit den verwendeten Orchesterbibliotheken.

### 7. Custom Builder – Positionssprünge beheben

Anwenderbefund:

Beim Ziehen und Platzieren eines gemerkten Stimmungspunktes springt dieser gelegentlich zurück oder an eine andere Position.

Konkreter Codeverdacht:

`CustomStyleEditor.h` aktualisiert die Ansicht per Timer mit 2 Hz. `refresh()` ersetzt `canvas.field` durch den gespeicherten Dokumentstand, auch während eines möglichen Drag-Vorgangs.

Diesen Zusammenhang gezielt überprüfen.

Anforderungen:

- Während des Ziehens bleibt die bearbeitete Position stabil.
- Der ausgewählte Punkt bleibt während des gesamten Drag-Vorgangs eindeutig zugeordnet.
- Keine Überschreibung der vorläufigen Position durch periodische Aktualisierungen.
- Beim Loslassen genau die tatsächlich gewählte Position übernehmen.
- Andere Punkte bleiben unverändert.
- Voronoi-Einflussbereiche werden weiterhin passend aktualisiert.
- Keine Veränderung der gespeicherten musikalischen Identität.

### 8. Custom Builder – Bedienungsverbesserungen

**ZURÜCK**

Den Button deutlich größer und besser erkennbar gestalten, bevorzugt oben rechts. Er muss sich klar von SPEICHERN und LADEN unterscheiden.

**Gemerkte Spielarten**

Das bisherige Dropdown durch eine ausreichend große, direkt sichtbare und scrollbare Liste ersetzen.

Möglichst fünf bis acht Einträge gleichzeitig sichtbar machen, abhängig vom tatsächlich verfügbaren Platz.

Neueste gemerkte Spielarten stehen oben.

Eine neu gemerkte Spielart soll leicht auffindbar sein.

Die Auswahl muss bei Aktualisierungen anhand stabiler Identität erhalten bleiben, nicht lediglich anhand eines möglicherweise inzwischen veränderten Listenindex.

HINZUFÜGEN und VERGESSEN eindeutig auf den ausgewählten Eintrag beziehen.

**Ausgewählter Punkt**

Vollständigen Namen und musikalische Herkunft ausreichend lesbar darstellen.

Lange Bezeichnungen dürfen nicht so abgeschnitten werden, dass der wesentliche Anfang oder die Identität nicht erkennbar ist.

Sinnvolle Nutzung des vorhandenen Platzes, gegebenenfalls mehrzeilige Darstellung oder Tooltip.

**Orientierung im XY-Feld**

Ein dezentes Fadenkreuz beziehungsweise Orientierungsraster entsprechend dem normalen STROMSCORE-Stimmungsfeld ergänzen.

Sowohl die Bearbeitungsansicht als auch die normale Custom-Spielansicht auf sinnvolle Orientierung prüfen.

Die farbigen Einflussbereiche und das quadratische Feld beibehalten.

Keine unnötige visuelle Überladung.

**Umlaute und deutsche Texte**

Alle Custom-Builder-Beschriftungen und Hilfetexte auf korrektes UTF-8 und deutsche Umlaute überprüfen.

Beispielsweise:

- ZURÜCK
- HINZUFÜGEN
- ZULETZT GEHÖRT
- AUSGEWÄHLTER PUNKT
- AUSWAHL MERKEN

Keine Ersatzschreibweisen mit UE, OE oder AE, sofern echte Umlaute gemeint sind.

Beide Themes und bestehende Skalierung berücksichtigen.

### 9. Unveränderte Funktionen

Der globale DICHTE-Regler wurde praktisch positiv beurteilt und soll in diesem Auftrag nicht musikalisch verändert werden.

Ebenso unverändert bleiben:

- Harmonik und stilistisches Vokabular.
- Automatische Materialentwicklung.
- ALTERNATIVE und ZURÜCK, soweit kein konkreter Fehler vorliegt.
- HARMONIE HALTEN.
- Musikalische Custom-Identitäten.
- Bestehendes Custom-Dateiformat.
- STROMSCHLAG-LIVE-Schnittstelle.
- Exakte Custom-Feldgeometrie für die Remote.

Keine Änderungen am Partnerrepository.

### 10. Entwicklungsrhythmus und Abschluss

Direkte Überarbeitung der genannten konkreten Anwenderbefunde unter Verwendung der bereits abgeschlossenen CC-Forschung.

Gezielte lokale Funktions-, GUI- und musikalische Regressionstests.

Insbesondere tatsächliche Bedienung der CC-Kanalauswahl und das Ziehen von Custom-Punkten über mehrere Timer-Aktualisierungen hinweg prüfen.

Keine allgemeinen Architekturuntersuchungen, keine erneute CC-Grundlagenforschung und keine vollständigen Linux-/Sanitizer-Zyklen.

Da sämtliche Änderungen unmittelbar praktisch beurteilt werden müssen, nach Abschluss einen gemeinsamen Windows-x64-VST3-Testbuild bereitstellen.

Forschung, Implementierung und Nachweise vollständig committen und zu GitHub pushen.

Downloadlink und kompakter deutschsprachiger Bericht.

Version weiterhin 4.0 DEV. Kein Release und kein Tag.

Keine zusätzlichen, nicht beauftragten Funktionen entwickeln.