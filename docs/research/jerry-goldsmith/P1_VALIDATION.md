# Goldsmith P1 – Reproduzierbare Prüfungen

Die Probe benutzt denselben Kompositionskern. Zusätzliche Inspektion erfolgt nur in einer Offline-Kopie mit Testzugriff; Plugin und Audiothread enthalten diese Protokollierung nicht.

```bash
python scripts/build_goldsmith.py --check
python scripts/generate_harmony_catalog.py --check
python Tests/GoldsmithDataTests.py
python Tests/ReleaseTests.py
python Tests/ExecutionFixtures.py /tmp/goldsmith-fixture
c++ -std=c++17 -O2 -DSTROMSCORE_DIAGNOSTIC_EVENTS \
  -DDARK_SYNTH_DIAGNOSTICS -DGOLDSMITH_DIAGNOSTICS \
  -DLAYER_DIAGNOSTICS -DWILLIAMS_MOTIF_DIAGNOSTICS \
  -I/tmp/goldsmith-fixture -ISource tools/williams_probe.cpp \
  -o /tmp/goldsmith-probe
python scripts/audit_goldsmith.py /tmp/goldsmith-probe REFERENCE_PROBE
python scripts/compare_realtime_midi.py REFERENCE_PROBE /tmp/goldsmith-probe \
  docs/research/jerry-goldsmith/P1_EXISTING_PROFILE_REGRESSION.json e6e9ca3
```

`REFERENCE_PROBE` wird mit dem identischen Werkzeug gegen die unveränderten Header des Git-Referenzstands e6e9ca3 gebaut. Der Vergleich prüft die vollständige geordnete Ausgabe einschließlich CC, nicht nur Note-on-Zahlen. Der Produktionsatlas verwendet keine erzwungenen Katalogindizes.

Diagnosekürzel: `H` harmonische Auswahl; `J` beobachteter zugelassener Plan; `C` tatsächlich ausgegebener Note-on mit Quellenstempel; `M` nachgeprüfte melodische Plannoten. Ein bloß nichtleerer Motivspeicher (`P`) wird nicht als Quellennachweis gezählt. Eine mit `M` bestätigte Motivausführung wird nur ohne expliziteren `C`-Quellenstempel zugeordnet; dadurch entsteht keine doppelte Zuordnung desselben physischen Note-ons.

Gespeicherte Beobachtungszahlen sind Stichproben. Null belegte Einsätze beweisen nicht grundsätzlich fehlende Ausführbarkeit. Externe Instrumentenklänge und ihre tatsächlichen Patchfähigkeiten sind nicht Teil der MIDI-Messung.

## Lokales Ergebnis

- Gesamtsuite mit 72 Falltypen: 69 im ersten vollständigen Lauf bestanden. Drei überholte Fixture-Annahmen (Katalog-/Profilanzahl, Mindestzahl unterschiedlicher Tonklassen) wurden an die ausdrücklich erweiterten Daten angepasst; alle drei separat bestanden. Die bestehenden Mehrton-Prüfungen bleiben erhalten. Keine Runtime-Korrektur zur Erfüllung dieser Fixture-Annahmen.
- Neun unmittelbar betroffene Release-Prüfungen nach den ersten Sicherheits-/Pedalkorrekturen erneut bestanden.
- ASan/UBSan: 14/14 Prüfläufe bestanden, einschließlich neuer Akkorddaten, Sequencer, Layer, Zeitbasis und Goldsmith. Der abschließend korrigierte GS-Fähigkeitsvertrag wurde zusätzlich im aktualisierten Goldsmith-ASan/UBSan-Test mit tatsächlicher vollständiger Sechstonfigur geprüft und bestanden.
- 15/15 tatsächliche Prozessorprüfungen auf dem abschließenden Runtime-Stand bestanden. Goldsmith: 38 automatische 64-Takt-Fälle, echte Live-/SMF-Gleichheit einschließlich eingeschalteter CC-Ausgabe, eingeschränkte Register, zusätzliche Transport-/Profilwechsel, Mute/Solo, Drums und Zustandsspeicherung. C++-/C-Heap-Wächter ohne Befund in den geprüften Audiocallbacks.
- Erneut 939/939 vollständige geordnete MIDI-Vergleiche gegen e6e9ca3 bestanden; keine nicht auswählbaren Fälle übersprungen. Die GS-Vertragskorrektur betrifft ausschließlich den ausdrücklich vom Sequencerbetrieb ausgenommenen GS-Pfad; bisherige Profile behalten ihre bisherigen Verträge.
- Unabhängige Datenprüfung: drei Tests einschließlich aller sechs Archivprüfsummen, 285 IDs und sämtlicher 9.252 CSV-/Studien-MIDI-Noten. Paketprüfer: sieben Tests.
- Erweiterte Stich-Prozessormatrix bestanden: 192 statische Fälle mit allen aktuellen Profilen einschließlich Goldsmith und POP/ROCK, beiden Modi und zwölf Tonarten, zusätzlich Umschalten, Register, Transport und Live-/Exportvergleich.
- 16 zusammenhängende MIDI-Hördateien unabhängig geparst: 960 PPQ, 100 BPM, ausgeglichene Notenbilanz, exakte Goldsmith-CSV-Übereinstimmung und eingehaltene Generator-Polyphoniegrenzen. Noten- und Controllerzahlen pro Datei stehen in P1_MIDI_VALIDATION.json.

## Windows-Freigabegate

Der bestehende Entwicklungsworkflow baut Windows x64, führt die vollständige dort verfügbare Testsuite, Paketprüfer und pluginval Strictness 8 aus. Das DEV-Artefakt wird ausschließlich nach vollständigem Erfolg bereitgestellt; Logs und Commitzuordnung gehören zum Workflow-Lauf. Kein Tag, kein offizielles Release. Die Studio-One-Anwenderfälle aus e6e9ca3 bleiben unabhängig davon ungeklärt. Ein bestandener Validator ersetzt ihre spätere gezielte Untersuchung nicht.
