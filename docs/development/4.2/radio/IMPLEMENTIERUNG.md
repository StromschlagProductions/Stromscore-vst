# RADIO – Implementierung und Prüfgrundlage

Arbeitsgrundlage: praktisch musikalisch und auf dem Laptop bestätigter 4.2-DEV-Stand 68df0d9. Die frühere Bassuntersuchung bleibt getrennt auf investigate/4.2-normal-midi-regression erhalten. RADIO korrigiert keine Oktaven, Bereiche, Kanäle oder Library-Einstellungen.

## Trennung von Instrument und Spieler

`RadioPerformance.h` enthält einen ausschließlich außerhalb des Audiothreads bedienten Performer mit eigenem Xorshift-Zufallsgenerator. Der vorhandene Prozessor-Timer bedient ihn höchstens 20-mal pro Sekunde, unabhängig vom Editor. Die einzige Audio-Ergänzung ist bei aktivem RADIO die atomare Fortschreibung verarbeiteter Viertelnoten aus Samples, Samplerate und aktuellem Hosttempo. Keine zusätzliche Audio-Planung, Katalogsuche, Dateioperation, Heap-Allokation oder blockierende Synchronisation.

Zielpunkte entstehen aus bestehenden Wendungsankern, bestehenden Morphing-Beziehungen einschließlich Zwischenpunkten, bei CUSTOM aus tatsächlich gespeicherten Feldpunkten und wenigen geometrischen Ergänzungspunkten. Die Ankerliste wird bei Start, Stil- oder CUSTOM-Revision erneuert, nicht pro Audioblock. Ziele werden nach Entfernung, Bewegungscharakter, Verweildauer, Rückkehralter und noch nicht beobachtetem Material gewichtet. Kein direkter Zugriff auf die musikalische Auswahlentscheidung.

Fünf Bewegungscharaktere: exaktes XY-Verweilen, nahe Erkundung, Verbindung, große Reise, Rückkehr. Geglättete gekrümmte Fahrten. Unabhängige langsame Z-Bögen mit eigenen Haltephasen, einschließlich längerer exakt ruhiger Abschnitte nach vorausgegangener UNRUHE. Grenzen gelten für die von RADIO bedienten Stellwerte; Start außerhalb der Grenzen führt sanft hinein. Das vorhandene Wechselraster und die musikalischen Übergangspfade entscheiden unverändert, wann die resultierende Absicht musikalisch ausgeführt wird.

Speichergrenzen: 12x25 Regionszellen mit Zeit und letztem Besuch, 12x2048 beobachtbare Materialplätze, 12 Stilzähler, 32 Rückkehrpositionen. Keine wachsende Historie und keine permanente Aufnahme. Zielanker sind ausdrücklich nicht mit tatsächlich beobachteten ausgeführten Wendungen gleichgesetzt. Die Ankerliste ist eine NRT-Kopie des endlichen vorhandenen Katalogs beziehungsweise CUSTOM-Feldes.

Rotation bevorzugt unbesuchte Stile, wartet mehrere Phrasen und bevorzugt den vorhandenen Phrasenbeginn. Alle elf integrierten Stile sind erreichbar, CUSTOM ist ausgeschlossen. Ohne Rotation bleibt der aktuelle Stil erhalten. Bei blockiertem Nachrichten-Thread wartet der Audiothread nicht; nach langer Unterbrechung wird keine unbeschränkte nachzuholende Suche durchgeführt.

## Übergabe und Zustand

Eigene Parameterpublikationen sind instanz- und threadbezogen gekennzeichnet. Externe XY-/Z-/Stilsteuerung beendet RADIO. Atomare kurzfristige Übergabewerte erhalten eine manuelle Eingabe auch dann, wenn sie während einer eigenen Parameterpublikation eintrifft. Die vorhandenen MIDI- und LIVE-Pfade bleiben maßgeblich; keine MIDI-Rückkopplung.

FAHRT-Konflikt wird beim RADIO-Start mit Bedienmeldung abgewiesen, ohne Fahrteinstellungen zu ändern. STOP pausiert die Reise, PLAY setzt sie fort. Seek und Loop verändern nicht deren intern aufgelaufene verarbeitete Zeit. Bei Take-Wiedergabe pausiert die Steuerung. Starten von RADIO während bereits aktiver Take-Wiedergabe wird abgewiesen. Die bestehende Take-/Host-Transportlogik bleibt unverändert.

Die fünf RADIO-Einstellungen werden als eigener nichtautomatisierter Projektzustand gespeichert; der Aktivzustand nicht. Kein neuer musikalischer DAW-Parameter. Geänderter RADIO-Dialog und REC-Farben/Bestätigung sind die einzigen zusätzlichen GUI-Funktionen. Beide Themes werden tatsächlich gerendert.

## Musikalischer Bestand

Direkter Quellvergleich gegen 68df0d9: Unter Source unterscheiden sich ausschließlich PluginEditor.cpp/.h, PluginProcessor.cpp/.h und die neue RadioPerformance.h. ScoreEngine.h, musikalische Daten, Kataloge, Auswahlgewichte, Motivplanung, Morphing, Instrumentenfähigkeiten und bestehende MIDI-Capture-Klassen bleiben unverändert. SHA256 ScoreEngine.h bei Referenz und RADIO: `2cffabf073c0e1902e8af187c40e84a90cce555d29c251b5e5c26eb2558ccc45`.

Der zusätzliche geordnete MIDI-/CC-Vergleich verwendet echte Prozessor-Ausgaben gegen 68df0d9, einschließlich ausgeschaltetem RADIO, Mitschnitt und Export. Die historischen Programmlabels „4.1“ im Vergleichsskript benennen den Baseline-Platz; der für diesen Lauf ausgecheckte Baseline-Code ist ausdrücklich 68df0d9.

## Lokale Prüfungen

Achtstündige beschleunigte Performerprüfung: alle fünf Bewegungscharaktere, lange exakte XY-Haltephasen, Grenzen, Erkundung und Rotation über alle elf integrierten Stile. Derselbe Test unter ASan/UBSan erfolgreich.

Echte Prozessorprüfung ohne Editor: keine C-/C++-Heap-Allokationen im geprüften Audiopfad, sofortige manuelle Übernahme, FAHRT-Konflikt, STOP/PLAY, Tempoänderung, Rücksprung, Projektzustand, CUSTOM-Feld, REC einschließlich bytegenauer Kopie der endgültigen Host-Ausgabe und pausierende Reise bei Take-Wiedergabe.

Drei beschleunigte 48-Minuten-Simulationen der tatsächlichen Prozessor-/Generatorausgabe bei 100 BPM, Seed 23, Standardgrenzen: X-MAS 47 ausgeführte Materialzustände/17439 Note-ons; Morricone 14/11904; Rotation 229 Stil-/Materialpaare über alle elf Stile/20188 Note-ons. Rohtraces separat erhalten. Die niedrige Offline-Samplerate dient ausschließlich der musikalischen Zeitabdeckung, nicht als Performancebeleg.

Zusätzliche aktive Callback-Messungen laufen bei echten 44,1/48 kHz und 64/128 Samples für alle elf Stile und CUSTOM. Die lokale Debug/O0-Messung dient nur als Diagnose, nicht als Release-Leistungsnachweis. Windows-Release-Messungen und der gepaarte Referenzvergleich werden getrennt ausgewiesen. Einsekündige Startfenster sind kein Nachweis seltener Langzeit-Schedulingprobleme.

Die headless Linux-GUI-Debugprüfung meldet vorhandene JUCE-Assertions beim String-/Komponenten-/Timer-Shutdown. Erfolgreich heißt hier: alle gezielten CHECKs bestehen und der Prozess endet mit 0; es wird kein assertionfreier Debug-GUI-Lauf behauptet. Die native REC-Sicherheitsabfrage wird zusätzlich im echten Windows-GUI-Prüfpfad getestet.

## Grenzen

RADIO kann die Erkundung gewichten, aber weder jedes Material garantieren noch individuelle Mutes, Grenzen, Wechselraster oder gespeicherte CUSTOM-Eigenschaften außer Kraft setzen. Die zusätzliche CUSTOM-UNRUHE hat weiterhin ihre bestehende relative 80–100 %-Darstellung; die maximale RADIO-Z-Vorgabe begrenzt den bedienten Zusatzstellwert, nicht den ursprünglichen Charakter gespeicherter Inhalte. Siehe BEDIENUNG.md.

Keine Audioaufnahme, kein zeitversetzter zweiter Generator, kein eigener Hosttransport, keine zusätzliche Latenz. Die akustische Studio-One-Abnahme bleibt Aufgabe des Anwenders. Offizielles 4.1, main, Homepage und Gesamtbundle bleiben unberührt.
