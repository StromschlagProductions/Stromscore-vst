# STROMSCORE 4.2 DEV – Implementierung und Nachweise

## Bestandsschutz

Referenz: offizielles v4.1, e7748438c. Ausschließlich develop/stromscore-4.2. Keine Änderungen an main, offiziellem Release, Homepage oder Gesamtbundle. ScoreEngine.h und sämtliche musikalischen Materialdaten sind direkt gegenüber e7748438c unverändert. Keine zusätzliche Transposition, Auswahlregel oder Änderung der musikalischen Transportsemantik.

## Technische Umsetzung

Der generative Export erhält einen unveränderlichen Einstellungs-, CUSTOM-, Interpretations- und Drum-Snapshot. Die vorhandene Renderlogik läuft in einem niedrig priorisierten Hintergrundthread. Der GUI-Thread zeigt Fortschritt und verarbeitet Abbruch. Ein Generationstoken verhindert, dass ein überholter Auftrag einen neueren Take/Export überschreibt. Ausstehende Arbeiten werden beim Schließen des Editors kooperativ beendet; kein Worker dereferenziert den Prozessor. Die Exportgrenzen sind an Eingabe, Projektwiederherstellung und Renderdauer einheitlich 1–4096 Takte. Tatsächlich belegte Kanäle werden auch ohne anfängliche Rollenbezeichnung geschrieben. Eine Endmarkierung bewahrt die angeforderte Dateilänge samt abschließender Stille.

Der Mitschnitt greift nach Slice-Zusammenführung, zusätzlicher Keyboard-/Anhörverwaltung und Drum-Ownership auf das finale MIDI zu. Kanalereignisse werden unverändert mit Sampleoffset, verstrichenen Sekunden und musikalischer Position gespeichert. SysEx-/Systemdaten und die separate LIVE-Kommunikation sind keine musikalische Aufnahme. Es gibt keine erneute Generierung oder musikalische Interpretation des Takes.

Speicher wird beim ausdrücklichen Scharfstellen außerhalb des Audiothreads angelegt. Der Audiothread schreibt ausschließlich in vorallokierte Arrays, beendet den Take und veröffentlicht einen Rohzeiger per Release/Acquire. Gemeinsame Eigentümer werden ausschließlich außerhalb des Audiothreads verändert. Keine Audio-Dateizugriffe, Locks oder Speichervergrößerungen für die Aufzeichnung. Ohne REC gibt es keine Ereigniskopie und keine Historie. Zur späteren Anfangsrekonstruktion werden in bereits vorhandenen Ausgabewegen lediglich letzte Velocities/Controllerwerte als feste Metadaten aktualisiert; keine zusätzliche MIDI-Durchlaufkopie im ausgeschalteten Zustand.

Ein Take benötigt etwa 49,55 MiB; bei gleichzeitig erhaltenem altem Take, neuer Aufnahme, Writer und Wiedergabe können maximal vier unterschiedliche Takebuffer erhalten bleiben (etwa 198,2 MiB). MIDI-Sequenzen und Datei-Zwischenpuffer des Hintergrundexports kommen zeitweise hinzu. Bei voller Ereignis- oder Kontextkapazität endet der Take mit reservierten Note-offs/Haltepedal-Enden (CC64/66/69) und ausdrücklicher Warnung. Keine stillschweigend beschädigte oder unbegrenzt wachsende Aufnahme.

Die Aufnahmetimeline integriert tatsächlich verarbeitete Samples und jeweiliges Tempo, statt absolute Host-PPQ-Sprünge zu übernehmen. Mitschnittdateien verwenden 30.720 PPQ. Ein eigener kleiner SMF-Trackwriter verwendet 64-Bit-Absolutzeit und gültige vier Byte lange Delta-Zeiten: Der vorhandene JUCE-Schreiber arbeitet intern mit vorzeichenbehafteten 32-Bit-Absolutticks und ist für sehr lange, ereignisarme Takes nicht ausreichend. Neutrale Text-Metaereignisse überbrücken sehr lange Pausen. Kanalbytes und Reihenfolge bleiben erhalten; keine nachträgliche Notenpaar-Reparatur.

Die Takewiedergabe liest ausschließlich gespeicherte Ereignisse mit ihren Sekundenzeiten. Generator und internes Vorhören konkurrieren dabei nicht. Abbruch schließt Noten; Host-PLAY beendet die Takewiedergabe vor dem regulären Generator. Geänderte Controller werden am Wiedergabeende auf bekannte vorherige Ausgangszustände zurückgesetzt. Es gibt keine eigene Audioengine; ausbleibende Hostcallbacks werden nicht durch Hintergrundgenerierung ersetzt.

## GUI

Nur die vorhandene Export-/Vorhörfläche x422–574, y280, Höhe26 wurde neu aufgeteilt. MIDI: x422/Breite66, REC: x490/Breite56, Wiedergabe: x548/Breite26. Kein XY-, Szenen-, Drum- oder Instrumentenlayout verändert. Dreieck/Quadrat sind Vektorzeichnungen, damit fehlende Schriftglyphen keinen leeren Button verursachen. Numerische Eingabe, Fortschrittsfenster und Warnungen erscheinen vorübergehend. Vorhören ist im MIDI-/CC-Menü erhalten.

## Prüfungen

Die neuen Regressionen ergänzen den bestehenden Testbestand; keine historischen Erwartungen, Toleranzen oder Referenzen wurden verändert. Die Windows-DEV-Prüfauswahl umfasst 92 Tests einschließlich der neuen Export-, Buffer-, Session-, tatsächlichen Host-, Datei-/Wiedergabe- und GUI-Prüfungen.

- Buffer: Null-Allokationsprüfung, Ereignis-/Kontextgrenzen, Endreserve, Sustain/Sostenuto/Hold2, wiederholtes Finish, ungültige Zeiteingaben, Reset; zusätzlich lokal ASan/UBSan.
- Session/Host: alle elf Stile und CUSTOM, 44,1/48 kHz, 64/128 Samples, CC, negative Bass-/Gegenstimmenoktaven und begrenzte Register, Drums auf Kanal16 mit spätem Wechsel zu15; geordnete tatsächliche Ausgangsbytes aus/REC und Take-Inhalt verglichen. C- und C++-Heap-Guards im Audioaufruf.
- Beginn während PLAY, private Anfangsrekonstruktion, manuelles Aufnahmeende ohne Eingriff in die Musik, Seek/Loop-artiger PPQ-Rücksprung, Tempo-/Taktwechsel, STOP und Suspend.
- Dateischreiben/-lesen mit später hinzukommendem Kanal16, Tempo/Takt und langen Pausen jenseits der 32-Bit-Absoluttickgrenze. Samplegenaue Wiedergabe des internen Takes, vorzeitiger Abbruch und Wiederanlauf. Takeabschluss und vorzeitiger Wiedergabestopp lösen ausschließlich zuvor aufgezeichnete/gespielte aktive MIDI-Haltepedale CC64, CC66 und CC69. Ein Note-off allein kann bei Sostenuto/Hold2 keine sichere klingende Beendigung garantieren; dafür besteht ein eigener Regressionstest. Die Live-Controller werden dadurch nicht zurückgesetzt. Ein in der Entwicklung gefundener Ein-Sample-Fehler an Wiedergabeblockgrenzen wurde innerhalb der neuen Funktion korrigiert.
- Generativer Export: 1/65/4096 Takte, Abbruch, Enddauer und Projektpersistenz. Direkte alte/neue Exportvergleiche mit negativen Oktaven, Instrumentenbereichen, geänderten Kanalzuordnungen, Auto/manuellen Mustern, Follow sowie Mute/Solo. Keine zusätzliche Bassoktave eingeführt.
- Direkter, eingefrorener tatsächlicher 4.1-Prozessor gegen 4.2 aus und REC, alle Stile/CUSTOM, statische und bewegte Eingaben, beide Sample-Raten und Blockgrößen. Vergleich vollständiger geordneter MIDI-/CC-Zeilen, ohne Filter, Sortierung oder musikalische Toleranz. Wiederholte uninstrumentierte Release-Messungen vergleichen Anfangsblock, erste16 Blöcke, Mittelwert, Median, p95/p99/p99,9, Maximum und Budgetüberschreitungen; Prozess-/Thread-CPU und Wallclock getrennt.
- Morricone: tatsächlicher dreiminütiger Mitschnitt bei fester XY-Position, unbegrenzter Szene und autonomer Entwicklung; MIDI und Vergleichs-CSV werden gesichert.
- Tatsächlich gerenderte Oberfläche: dunkel/hell, 600/960/1200 Pixel, Aufnahmebereitschaft, Aufnahme und fertiger Take. Lokale Debug-GUI-Werkzeuge melden zusätzlich vorhandene JUCE-String-/Shutdown-Assertions; diese werden nicht als musikalische Runtimefehler oder als fehlgeschlagene bestandene Tests umgedeutet.

Die abschließenden Resultate, Messwerte, Windows-/pluginval-Protokolle und Downloadprüfung werden in ABSCHLUSS.md festgehalten. Ein angekündigter oder laufender Build ist noch keine geprüfte Auslieferung.
