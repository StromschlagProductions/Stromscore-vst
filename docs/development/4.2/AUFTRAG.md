# STROMSCORE 4.2 DEV – MIDI Export & Performance Capture

## 1. Ausgangspunkt und verbindliche Zielsetzung

Ausgangspunkt ist die offiziell veröffentlichte STROMSCORE 4.1, Release-Commit `e7748438c`, einschließlich der zuletzt abgeschlossenen technischen Korrekturen und vollständigen Release-Abnahme.

Der Anwender ist mit der aktuellen musikalischen Qualität zufrieden.

Diese Entwicklungsphase dient ausschließlich der Verbesserung des MIDI-Exports und der Aufzeichnung tatsächlich gespielter Musik.

**Die musikalische Engine bleibt unverändert.**

Keine Änderungen an Spielarten, Harmonien, Motiven, rhythmischen Figuren, Musical Morphing, UNRUHE, Dichte, musikalischer Auswahlstrategie oder Transportsemantik.

Separaten Entwicklungsbranch für 4.2 anlegen. Die veröffentlichte 4.1 vollständig erhalten.

## 2. Bestehenden MIDI-Export erweitern

Die bisherige Beschränkung auf 8, 16 und 32 Takte aufheben.

- Freie Eingabe von 1 bis 4096 Takten.
- Bedienung analog zu den vorhandenen numerischen Taktfeldern.
- Eingestellten Wert mit dem Projekt speichern.
- Bestehenden Drag-and-drop-Export erhalten.
- Sämtliche internen 64-Takt-Beschränkungen entsprechend anpassen.
- Lange Exporte außerhalb des Audiothreads berechnen.
- Keine längere Blockierung der Bedienoberfläche.
- Bei langen Exporten nachvollziehbarer Fortschritt und Abbruchmöglichkeit.

Der generative MIDI-Export soll weiterhin eine neue musikalische Szene anhand der aktuellen Einstellungen erzeugen, allerdings über die vollständige gewünschte Dauer einschließlich autonomer musikalischer Entwicklungen und Variationen.

## 3. Bestehenden MIDI-Export fachlich überprüfen

Der Anwender hat festgestellt, dass exportierte Musik teilweise deutlich anders klingt als die tatsächlich gehörte Musik.

Insbesondere fehlen hörbare Bassstimmen beziehungsweise erscheinen exportierte Noten möglicherweise in einer unpassenden Oktavlage.

Prüfen, ob sämtliche instrumentenbezogenen Einstellungen vollständig und korrekt berücksichtigt werden:

- Oktavverschiebungen von −2 bis +2.
- Individuelle Tonumfangsbegrenzungen.
- MIDI-Kanalzuordnungen.
- Automatische und manuelle Spielweisen.
- Follow-Einstellungen.
- Mute und Solo.
- Velocity und CC-Dynamik.
- Feste beziehungsweise akkordbezogene Stich-Tonhöhen.
- Aktive Drums und Melodie.
- Dichte und harmonische Haltefunktionen.

Besonders Bass und Gegenstimme mit negativer Oktavverschiebung prüfen.

Laut bestehendem Quellcode wird die Oktavlage bereits über currentSettings an den Exportgenerator übergeben. Deshalb zunächst die tatsächlichen exportierten Noten untersuchen und nicht auf Verdacht eine zusätzliche Transposition einführen.

Keine doppelte Oktavverschiebung.

Die Vollständigkeit sämtlicher Ausgänge über die gesamte Exportdauer prüfen. Später einsetzende Instrumente dürfen nicht fehlen.

Musikalische Unterschiede zwischen einer neu generierten Szene und einem bereits gehörten Durchlauf sind von tatsächlichen Exportfehlern zu unterscheiden.

## 4. Neuer gezielt aktivierbarer MIDI-Mitschnitt

Eine neue Funktion zur exakten Aufzeichnung der tatsächlich gespielten MIDI-Ausgabe implementieren.

Ausdrücklich KEINE permanente Hintergrundaufnahme und KEIN rückwirkender Ringspeicher.

### Bedienung

- REC im Stillstand aktivieren: Aufnahme vorbereiten und beim nächsten PLAY automatisch beginnen.
- REC während laufender Wiedergabe aktivieren: Aufnahme unmittelbar beginnen.
- Erneuter Klick auf REC oder STOP in der DAW: Mitschnitt abschließen.
- Fertigen Mitschnitt direkt per Drag & Drop in die DAW ziehen.
- Tatsächliche Länge des Mitschnitts anzeigen.
- Vorhandenen Mitschnitt erhalten, bis eine neue Aufnahme erfolgreich begonnen wurde beziehungsweise ihn bewusst ersetzt.

Die Funktion muss sowohl längere musikalische Entwicklungen an einer festen XY-Position als auch aktiv gespielte XY-Bewegungen vollständig erfassen können.

Insbesondere sollen sämtliche aufeinanderfolgenden autonomen Wendungen, Figuren, Spielweisen und Variationen erhalten bleiben.

### Abgriff der MIDI-Daten

Die Aufzeichnung muss an der endgültigen musikalischen MIDI-Ausgabe ansetzen.

Aufzeichnen, nachdem sämtliche musikalischen und instrumentenbezogenen Berechnungen, Oktavverschiebungen, Tonumfangsanpassungen, Dynamik, Kanalzuordnungen, Ownership-Regeln und die Zusammenführung mit den Drums erfolgt sind.

Keine erneute musikalische Berechnung für den Mitschnitt.

Keine nachträgliche musikalische Interpretation oder Quantisierung.

Die aufgezeichneten MIDI-Ereignisse müssen den tatsächlich an den Host ausgegebenen musikalischen MIDI-Ereignissen entsprechen.

Interne Steuerungs- und LIVE-Rückmeldedaten von musikalischen MIDI-Daten unterscheiden.

### Vollständigkeit

Alle neun musikalischen Ausgänge sowie Drums berücksichtigen:

- Fläche lang
- Fläche kurz
- Bass lang
- Bass kurz
- Arp
- Tupfer
- Stich
- Gegenstimme
- Melodie
- Drums

Sämtliche während der Aufnahme verwendeten MIDI-Kanäle erfassen, auch wenn sie erst sehr spät erstmals aktiv werden.

Bei unterschiedlichen Kanalzuordnungen entstehen entsprechend getrennte MIDI-Spuren. Gemeinsame Kanäle bleiben gemäß bestehendem Exportkonzept zusammengeführt.

Pausen am Spuranfang und innerhalb des Mitschnitts vollständig erhalten.

Note-on, Note-off, Velocity, musikalisch relevante Controllerdaten, Zeitpositionen, Tempo und Taktart korrekt berücksichtigen.

Bei Aufnahmebeginn während laufender Musik bereits gehaltene Noten und relevante Controllerzustände in einer nachvollziehbaren Anfangsrekonstruktion berücksichtigen.

Bei Aufnahmeende sämtliche noch gehaltenen Noten innerhalb des Mitschnitts korrekt abschließen. Dabei die tatsächlich laufende musikalische Wiedergabe nicht unterbrechen.

Auch bei Positionssprüngen, Loopbetrieb und Tempowechseln einen zeitlich konsistenten Mitschnitt erzeugen. Keine stillschweigend beschädigten MIDI-Dateien.

## 5. Echtzeitsicherheit und Ressourcenverbrauch

Dieser Abschnitt hat aufgrund der bisherigen Erfahrungen mit Lastspitzen beim PLAY-Start besondere Priorität.

Bei deaktivierter Aufnahme:

- Keine MIDI-Aufzeichnung.
- Kein wachsender Aufnahmespeicher.
- Keine permanenten Kopiervorgänge.
- Keine zusätzliche musikalische Berechnung.
- Lediglich ein möglichst kostengünstiger Aktivitätscheck.

Bei aktivierter Aufnahme:

- Aufnahmespeicher außerhalb des Audiothreads vorbereiten und begrenzen.
- Keine Speicherallokationen im Audiothread.
- Keine blockierenden Locks.
- Keine Dateizugriffe im Audiothread.
- Keine MIDI-Dateierzeugung im Audiothread.
- Keine zusätzlichen umfangreichen Initialisierungen beim PLAY-Start.
- Keine stillschweigend verlorenen MIDI-Ereignisse.

Eine ausreichend große Aufnahmekapazität für längere Performances vorsehen. Speicherbedarf und maximale Kapazität dokumentieren.

Bei Erreichen der Kapazitätsgrenze Aufnahme kontrolliert abschließen und den Anwender informieren.

Messbaren zusätzlichen Aufwand bei deaktiviertem und aktiviertem Mitschnitt getrennt untersuchen, insbesondere den ersten PLAY-Block und die unmittelbar nachfolgenden Audioblöcke.

Keine Veränderungen der DAW-Puffereinstellungen und keine zusätzliche Wiedergabelatenz.

## 6. Wiedergabe des fertigen Mitschnitts

Eine Funktion zum Anhören des gespeicherten Mitschnitts vorsehen.

Dabei ausschließlich die aufgezeichneten MIDI-Daten wiedergeben, ohne erneute Generierung durch STROMSCORE.

Die Wiedergabe soll möglichst über die bereits angeschlossenen VST-Instrumente in Studio One erfolgen.

Die tatsächliche technische Machbarkeit bei stehendem DAW-Transport prüfen. STROMSCORE darf hierfür keinen eigenen VST-Host oder eine zusätzliche Audioengine erhalten.

Wiedergabe und reguläre Musikgenerierung dürfen nicht gleichzeitig konkurrierende Noten ausgeben.

Saubere Beendigung, korrekte Note-offs und kein unbeabsichtigtes Aufzeichnen der Mitschnitt-Wiedergabe.

Falls die Host-Wiedergabe bei stehendem Transport nicht zuverlässig unterstützt wird, diese Einschränkung transparent dokumentieren und keine scheinbar funktionierende Wiedergabefunktion vortäuschen.

Die bisherige interne Testklangfunktion VORHÖREN kann als untergeordnete Funktion im MIDI-/CC-Menü erhalten bleiben.

## 7. Verbindliches GUI-Konzept

Ausschließlich den bisherigen Bereich VORHÖREN / MIDI neu gestalten.

Die aktuelle Fläche befindet sich in den logischen Koordinaten x422 bis x574, y280, Höhe 26 Pixel.

Innerhalb dieses vorhandenen Bereichs drei kompakte Elemente unterbringen:

**MIDI | REC | ▶**

MIDI:
- Direkte Eingabe der Exporttaktzahl.
- Bestehender Drag-and-drop-Export.

REC:
- Aufnahmebereitschaft und laufende Aufnahme eindeutig unterscheiden.
- Aufnahmezustand durch roten Aufnahmepunkt beziehungsweise Stoppsymbol kenntlich machen.
- Nach Abschluss fertigen Mitschnitt mit tatsächlicher Länge anzeigen.
- Fertigen Mitschnitt per Drag & Drop exportieren.

▶:
- Fertigen Mitschnitt anhören beziehungsweise Wiedergabe beenden.
- Ohne vorhandenen Mitschnitt deaktiviert.

Keine Verkleinerung oder Verschiebung des XY-Feldes.

Keine Veränderung der übrigen GUI, insbesondere nicht SZENE/FAHRT, DRUMS, Instrumentenboxen, Überschriften oder Stilmenüs.

Lesbarkeit in beiden Themes und bei unterschiedlichen GUI-Skalierungen prüfen.

Hilfetexte und Tooltips entsprechend aktualisieren.

## 8. Technische und musikalische Abnahme

Die veröffentlichte 4.1 als unveränderliche Vergleichsreferenz verwenden.

Nachweisen:

- Identische musikalische Ausgabe bei deaktivierter Aufnahme.
- Identische musikalische Ausgabe bei aktivierter Aufnahme.
- Keine Beeinflussung von Harmonik, Stimmführung, Materialauswahl oder Musical Morphing.
- Exakte Übereinstimmung der aufgezeichneten Ereignisse mit der tatsächlichen MIDI-Ausgabe innerhalb der Aufnahmegrenzen.
- Korrekte Oktavlagen aller Instrumentenebenen.
- Vollständige Aufnahme wechselnder langer und kurzer Stimmen.
- Vollständige Aufnahme später einsetzender Rollen.
- Keine hängenden Noten.
- Korrektes Verhalten bei PLAY, STOP, erneutem PLAY und Aufnahmebeginn während der Wiedergabe.
- Korrekte generative Exporte mit kurzen und langen frei gewählten Taktzahlen.
- Korrekte Projektpersistenz.
- Keine relevante zusätzliche Echtzeitbelastung.

Besonderen musikalischen Testfall für Morricone vorsehen: eine feste XY-Position mit mehreren aufeinanderfolgenden autonomen Material- und Spielweisenwechseln über einen längeren Zeitraum vollständig aufnehmen.

Den bestehenden vollständigen Testbestand erhalten und die neuen Funktionen durch gezielte Regressionstests ergänzen.

Bereits vorhandene Prüfwerkzeuge und Referenzdaten wiederverwenden. Keine unnötigen Wiederholungen identischer Untersuchungen und keine erneute allgemeine musikalische Grundlagenanalyse.

Keine historischen Tests deaktivieren oder veraltete Erwartungen ungeprüft übernehmen.

## 9. Auslieferung

Die Erweiterung vollständig implementieren, prüfen und als Windows-x64-VST3-Paket STROMSCORE 4.2 DEV auf GitHub bereitstellen.

Einen direkten dauerhaften Downloadlink liefern.

Kein offizielles Release.
Keine Änderungen an main oder der veröffentlichten 4.1.
Keine Homepage-Änderung.
Keine Aufnahme ins Gesamtbundle.
Keine weiteren musikalischen Erweiterungen.

Keine Zwischenabnahmen für einzelne technische Teilschritte verlangen.

Ziel ist ein vollständig bedienbarer DEV-Build zur praktischen Erprobung in Studio One.

**Leitgedanke: Die Musik bleibt exakt dieselbe. Wir verbessern ausschließlich die Möglichkeit, sie vollständig und zuverlässig festzuhalten.**
