# M5-Nachweise reproduzieren

Musikalisch abgenommene Ausgangsbasis: **03d62ff**. Isolierte Trägerübergabe: **ee86283**. Endgültiger M5-Produktquellstand: **c716dd9**. Kandidat178c784 wird wegen der später nachgewiesenen elf Null-Längen-LB-Anschläge nicht ausgeliefert; WITHDRAWN_178c784.json hält diesen Befund trotz technisch grünem Zwischenlauf fest.

Alle Vergleiche verwenden denselben aktuellen Eingabetreiber `Tests/MusicalMorphProbe.cpp` mit den jeweiligen eingefrorenen Source-Bäumen. Kein Zwangskatalogindex, keine manuell injizierten musikalischen Noten. Gleicher Compiler/Optimierungsgrad für alle drei Generatoren; Diagnosemetadaten nur im neuen Probeprogramm, ohne Änderung der MIDI-Ereignisse. Standard-Python, keine zusätzliche MIDI-Bibliothek.

Beispiel für einen bestehenden Linux-CMake-Entwicklungsbuild; lokale Pfade dürfen angepasst werden:

```bash
mkdir -p /tmp/m5-repro-m4 /tmp/m5-repro-carrier /tmp/m5-repro-final
git archive 03d62ff Source | tar -x -C /tmp/m5-repro-m4
git archive ee86283 Source | tar -x -C /tmp/m5-repro-carrier
git archive c716dd9 Source | tar -x -C /tmp/m5-repro-final
g++ -std=c++17 -O1 -I/tmp/m5-repro-m4/Source -ITests Tests/MusicalMorphProbe.cpp -o /tmp/m5-repro-old
g++ -std=c++17 -O1 -I/tmp/m5-repro-carrier/Source -ITests Tests/MusicalMorphProbe.cpp -o /tmp/m5-repro-carrier-bin
g++ -std=c++17 -O1 -DSTROMSCORE_DIAGNOSTIC_EVENTS -I/tmp/m5-repro-final/Source -ITests Tests/MusicalMorphProbe.cpp -o /tmp/m5-repro-new
cmake --build build --target MusicalMorphM5Tests
python3 docs/development/4.0/morph-m5/analyze.py /tmp/m5-repro-old /tmp/m5-repro-carrier-bin /tmp/m5-repro-new build/MusicalMorphM5Tests
```

Das Analyseprogramm überschreibt reproduzierbare Dateien unter `results/`:156 exakte alte Referenzströme,93 neue Feldfahrten mit zeitgleichen unbewegten Kontrollen, tatsächliche Quellen an physischen Note-ons, acht dichte Z-unabhängige Geometriekarten und30 SMF960-Hördateien mit Ereignis-Readback und physischen Notenbilanzen. Es fordert tatsächliche Goldsmith-KF/KB-Quellen bei Z0 und verbietet Null-Längen-LB-Anschläge in den93 neuen Szenarien. ZIP-Zeitstempel können bei Wiederholung abweichen; die musikalischen Ereignisse und MIDI-Provenienz sind die Vergleichsbasis.

Zusätzliche vollständige Quellen-/Ursprungs-/Periodenspuren liefert `MusicalMorphM5Tests dump PREFIX`; die31 Wege folgen den Anwendungen30–60 (nullbasiert). `map PROFIL` liefert101×101 Punkte je Z0/50/100. `MusicalMorphM5Tests 6` prüft die sechs Goldsmith-Wege vollständig, `MusicalMorphM5Tests warm` den nachgewiesenen Rücksprung vor einen später eingeführten Figurenursprung. Ohne Argument prüft das Programm alle fünf M5-Profile.

Der tatsächliche Plugin-/Dateiexporttest ist `ProcessorTests --morph-m5` beziehungsweise CTest `ProcessorMusicalMorphM5`:60 APVTS-Fälle mit CC, Swing, Vordergrund, zwölf Transpositionen über die Fälle, eingeschränkten Registern und Bass−2 Oktaven. Audioallokationen, Note-Ownership, Stop und tatsächliche Datei-/Live-Ereignisse werden geprüft. Die lokale Quell-/Prüfzuordnung steht in `local/SOURCE.json`; Windows-Belege werden unter `windows/` archiviert.

Die Zahlen sind technische Nachweise, keine musikalische Qualitätsbewertung. [Höranleitung](HOERANLEITUNG.txt), [konkrete MIDI-Beispiele und Grenzen](results/EXAMPLES.md), [Hauptbericht](../MUSICAL_MORPHING_M5.md).
