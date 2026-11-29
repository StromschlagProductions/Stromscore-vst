# Drum Sequencer V1

Musikalische Referenz: `79149df`, Entwicklungsbranch `develop/composition-core-prototype`. Eigenständiges optionales MIDI-Modul, keine Klangerzeugung und keine neue Kompositionsstrategie. Die praktische Hörabnahme erfolgt in Studio One durch den Anwender.

## Anwenderabnahme

V1 (`f57c62a`) wurde am 29. November 2026 vom Anwender in Studio One musikalisch und funktional positiv abgenommen, einschließlich externer Instrumentierung und Zusammenspiel mit Dark Synth. Die anschließenden globalen Abhörfunktionen sind in `DRUM_MONITORING_V1.md` dokumentiert.

## Bedienung

**DRUM SEQ** links neben MIDI / CC wechselt ausschließlich die Ansicht. Der komplette bisherige Bedienbereich bleibt unverändert erhalten; der Editor nutzt denselben Platz und dieselbe Skalierung. `EDIT` im Titelknopf kennzeichnet die geöffnete Ansicht. Orange bedeutet unabhängig davon: Drum-Ausgabe eingeschaltet. Im Editor wird die Ausgabe mit **DRUMS EIN/AUS** aktiviert. Werkseinstellung: AUS, leer, Kanal 10.

Zwölf Spuren besitzen Namen, feste MIDI-Notennummer samt Studio-One-Notenname (MIDI 60 = C3), Velocity, Mute und ein Step-Raster. Linksklick schaltet Aus/Normal; Rechtsklick schaltet Akzent/Normal. Ein Akzent erhöht die Spur-Velocity um 20, höchstens auf 127. Alternativ Pfeiltasten und Leertaste, Shift+Leertaste für Akzent. `M` schaltet die Spur stumm, `X` löscht deren Steps. CLEAR löscht alle Spuren. Löschen und das Ersetzen belegter Patterns verlangen eine Bestätigung innerhalb des Editors, ohne zusätzliches Fenster.

16 Steps umfassen vier Viertel, 32 Steps acht Viertel. Der Längenwechsel löscht nichts: Steps 17–32 bleiben bei 16 Steps gespeichert. Die fünf Basispatterns sind editierbare Ausgangspunkte. Laden ersetzt nur die Steps, einschließlich der zweiten Hälfte; Kanal, Länge, Zuordnungen, Namen, Velocity und Mutes bleiben erhalten. Beide Patternhälften der Ausgangspatterns sind ausdrücklich mit Daten belegt. Es gibt keine eigene Pattern-Dateiverwaltung.

Die Standardnoten sind GM-orientiert: Kick 36, Snare 38, Closed Hi-Hat 42, Open Hi-Hat 46, Clap 39, Low/Mid/High Tom 45/47/50, Rimshot 37, Cowbell 56, Crash 49, Ride 51. Das ist keine verbindliche LinnDrum-Belegung.

## Daten und Echtzeitpfad

- `DrumSequencer.h`: zwölf kompakte Spuren, zwei Bits je Step, begrenzte Notenansprüche und Transportausführung auf der gemeinsamen 64-Bit-Zeitbasis. Ein Step = 240 Ticks, Gate = 120 Ticks bei 960 PPQ. Keine Verbindung zu XYZ, Profil, Harmonik, Variation, Abwechslung, Swing, Szenenaufbau oder Fahrt.
- `DrumState.h`: vollständiges Dokument für GUI/Projektzustand; ein begrenzter atomarer Snapshot für Audio. Der Audiothread wartet nie auf den Schreiber und wiederholt keinen Snapshot in einer Schleife. Bei gleichzeitigem Schreiben verwendet er bis zur nächsten erfolgreichen Übernahme seinen letzten vollständigen Stand. Namen und Strings gehören nicht zum Audio-Snapshot.
- `DrumMidiMerge.h`: getrennte Notenbesitzbereiche für bisherige MIDI-Ausgabe und Drums. Duplicate Drum-Adressen werden bereits im Sequencer zusammengeführt. Prozessor und SMF-Export verwenden dieselbe Drum-Ausführung und denselben MIDI-Zusammenführungspfad.
- `MidiEvents.h`: unveränderte vorhandene Transport-/Ereignistypen, aus ScoreEngine herausgelöst. Die musikalischen Erzeuger wurden nicht verändert.
- `DrumEditor.*`: tatsächlicher Plugin-Editor, beide vorhandenen Looks, keine zweite Fensterinstanz. GUI-Änderungen melden nicht-parametrische Zustandsänderungen an den Host. Die existierende Plugin-Zustandsspeicherung enthält Aktivierung, Kanal, Länge, Namen, Noten, Velocity, Mutes und sämtliche 32 Steps inklusive Akzenten.

Bei deaktiviertem Modul entfallen Pattern-Ausführung und MIDI-Zusammenführung vollständig; nur die Änderungsrevision des atomaren Snapshots wird geprüft. Laufzeitdaten und MIDI-Arbeitsbuffer werden vorab angelegt. Keine Dateioperationen, Heap-Allokationen oder blockierenden Sperren im zusätzlichen Audio-Pfad. Der Schreiber-Mutex gehört ausschließlich zu GUI und Zustandsspeicherung außerhalb der Audioverarbeitung.

## Zeit und Notenbesitz

Das Pattern ist an die absolute Host-PPQ-Position gebunden. Ein Start mitten im Pattern spielt keine vergangenen Schläge nach; der nächste programmierte Step erklingt auf seinem regulären Rasterpunkt. Seek und Loop beenden alte Ansprüche und starten in der neuen Phase. Tempoänderungen ändern die Ausführungsprojektion, nicht die Tick-Positionen. Ein stabiler Host-/Sample-Anker vermeidet blockabhängige Rundung exakter halber Samples. Andere Host-Taktarten verändern die Patternlänge nicht. Es gibt weder Swing noch Humanize; das bestehende musikalische Swing-Verhalten bleibt erhalten.

Bei gleichem Sample bleibt die bisherige Reihenfolge musikalischer Ereignisse erhalten, anschließend werden Drum-Ereignisse verarbeitet. Innerhalb des Drum-Pfads kommen fällige Note-offs vor Note-ons. Mehrere Drum-Spuren mit gleicher Kanal-/Notenadresse erzeugen einen gemeinsamen physischen Anschlag mit der höchsten angeforderten Velocity und einer gemeinsamen sicheren Freigabe. Beim Zusammentreffen mit einer Musiknote erfolgt ein definierter Neuanschlag; die Freigabe eines Besitzers beendet nicht vorzeitig den Anspruch des anderen. MIDI kann zwei voneinander unabhängige Stimmen gleicher Kanal-/Notenadresse nicht getrennt adressieren. Für klanglich unabhängige Instrumente deshalb unterschiedliche Kanäle verwenden; bei geteiltem Musik-/Drum-Kanal zeigt der Editor einen Routing-Hinweis. Kanäle werden niemals automatisch umgestellt.

Mute, Kanal-/Notenwechsel, Abschalten, Projektladen, Stop, Seek und Bypass geben bestehende Drum-Ansprüche frei. Änderungen des Step-Musters löschen keine gespeicherten Zuordnungen. Die kurzen bereits begonnenen Noten enden regulär; Mute/Abschalten/Routingwechsel beendet sie unmittelbar im nächsten verarbeiteten Block. Wie bei jedem MIDI-Plugin setzt eine Freigabe einen weiteren Host-Verarbeitungsaufruf voraus.

Der bestehende CC1/CC11-Verteiler erhält kein zusätzliches Drum-Ziel. Wird bewusst derselbe Kanal wie eine Musikrolle gewählt, empfängt das externe Instrument selbstverständlich auch deren kanalweite Controller. Für unabhängige Drums Kanal 10 oder einen anderen ausschließlich dafür verwendeten Kanal wählen. Der interne Vorhörklang erzeugt keine Drum-Sounds; Drums laufen nur mit dem Host-Transport.

## Prüfung

Die zugehörigen ausführbaren Prüfungen sind `Drums`, `ProcessorDrums` und `ProcessorDrumGui`. Sie ergänzen die vollständigen vorhandenen Regressionstests. Der GUI-Test bedient den echten Editor während paralleler Audioverarbeitung und kann Screenshots der beiden Looks und der Skalierungen 50/100/150/300 Prozent erzeugen. Die Prozessorprüfungen prüfen insbesondere gemeinsame Kanalbelegung, Projektzustand, unabhängige Instanzen und vollständigen SMF-/Live-Vergleich einschließlich der Musikrollen. Die Audioaufrufe werden auf C-/C++-Heap-Allokationen überwacht.

### Lokale Ergebnisse (29. November 2026)

- 70/70 Gesamttests bestanden (einschließlich historischer Ausführungs-, Harmonie-, Rhythmus-, Motiv-, Bass- und Profilregressionen); 14/14 tatsächliche Prozessorprüfungen bestanden.
- 14/14 ASan/UBSan-Prüfungen und 7/7 Paketprüftests bestanden. Linux-VST3 erfolgreich gebaut.
- 939 vollständige MIDI-Ereignisvergleiche gegen `79149df` bytegleich, einschließlich Controllerdaten und Reihenfolge. Alle sieben Profil-/Genre-Kontexte berücksichtigt. Details: `drum-sequencer/MIDI_REGRESSION.json`.
- Aktive Drums auf getrenntem Kanal verändern die erzeugten Musikereignisse nicht. Tatsächlicher Live-/SMF-Vergleich aller sieben Kontexte sowie 3/8, 5/8 und 7/8 bei 73/173 BPM; 64/1024 Samples identisch. Gemeinsame Kanal-/Notenbelegung, laufende Umschaltungen, Mute, Stop, Seek, Loop, Bypass und Projektladen mit vollständiger Notenbilanz geprüft. Der Vergleich verwendet denselben Samplebereich wie der bestehende Export (aufgerundete endliche Sampleanzahl); ein zuvor um einen Sample kürzer gewähltes Live-Testende wurde berichtigt, ohne den Exportvertrag zu verändern.
- Direkte Samplevergleiche bei 44,1/48 kHz, 40/73/100/120/173/240 BPM, 16/32 Steps und 64/127/128/256/512/1024 Samples bestanden. Eine Stunde simulierte Wiedergabe bei 73 BPM ohne Drift. Tempoänderung bei laufender Note hält die richtige Tick-Phase und das richtige Notenende.
- Nativer GUI-/Audio-Test bestanden; nach Absicherung der Test-Klickfolge gegen langsame Screenshot-Erstellung drei zusätzliche Wiederholungen erfolgreich. Beide Looks, 50/100/150/300 Prozent, Ansicht/Aktivierung getrennt, Akzente, versteckte Steps, Löschbestätigung, Projektwiederherstellung und orange Anzeige geprüft. Echte Windows-GUI-Screenshots liegen nach erfolgreichem Workflow im Build-Paket unter `drum-gui-Windows/`.

### Zusätzlicher Sequencer-Mikrobenchmark

`tools/drum_probe.cpp` misst ausschließlich den neuen Sequencer, nicht das ganze Plugin oder externe Instrumente. Drei Linux-Durchläufe bei 48 kHz, 100 BPM, jeweils 100.000 Blöcke für 64/128/256/512/1024 Samples, leeres bzw. dichtes Zwölfspurpattern. CPU-Mittelwerte 0,246–0,386 µs je Aufruf; höchstes CPU-p99,9 9,226 µs; höchstes einzelnes CPU-Messfenster 2,174 ms. Keine CPU-Blockbudgetüberschreitung in diesen drei Millionen Aufrufen. Uhrabfragen und einzelne Systemspitzen sind enthalten; daraus folgt keine Garantie für das Gesamtbudget des Plugins. Rohdaten mit Wall-/CPU-Perzentilen und Maxima stehen in `drum-sequencer/*microbenchmark*.jsonl`. Der Vergleich unter anfänglich gleichzeitig laufenden Builds wurde nicht als ruhige Referenz verwendet.

Der Windows-Workflow führt die vollständige Windows-Regression, Paketprüfung und pluginval Strictness 8 aus. Maßgeblicher Abschlussnachweis ist der erfolgreiche Actions-Lauf des ausgelieferten Commitstands; kein Release und kein Tag.

## Bewusste Grenzen

Ein gemeinsamer Drum-Kanal, keine Auto-Fills, kein Arranger, keine Pattern-Dateiverwaltung, kein individuelles Step-Microtiming, keine unterschiedlichen Zykluslängen je Spur. Basis-Velocity 1–127; stumme Steps werden im Raster ausgeschaltet. Kurze MIDI-Gates: Instrumente mit langem Release/One-shot spielen klanglich entsprechend ihrem eigenen Patch weiter. Keine Audioausgabe oder Patch-Erkennung. Die neun musikalischen Rollen bleiben erhalten; Drums sind ein zusätzlicher MIDI-Ereignisstrom auf dem gewählten Kanal.
