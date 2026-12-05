# Transportdiagnose – Reproduktion

Produktquelle unverändert gegenüber DEV `89c3a07`. Diese Programme sind reine Offline-Beobachter und werden nicht in das Plugin eingebunden. Die CSV-Slots sind **nullbasiert**; der Bericht bezeichnet den ersten Slot als Slot 1. `wendung_tick`, `chord_start`, `chord_end` und `scene_tick` verwenden 960 PPQ; `ppq` zählt Viertelnoten. Die Prozessoranzeige veröffentlicht einen Katalogindex, der Enginebeobachter die stabile Wendungs-ID.

Die Untersuchung lief unter Linux mit `/usr/bin/c++`, bestehender Release-SharedCode-Bibliothek und JUCE. Sie emuliert die tatsächlich vom Prozessor gelesenen Hostfelder. Es ist kein nativer Studio-One-Test und kein neuer VST3-Build.

Vom Repository aus im hier verwendeten Workspace:

```bash
audit=/tmp/stromscore-transport-audit
mkdir -p "$audit"
cp docs/development/4.0/transport-audit/*.cpp "$audit/"
cp docs/development/4.0/transport-audit/build_processor.py "$audit/"
python3 Tests/ExecutionFixtures.py "$audit/headers"
for probe in probe future supplement detail; do
  c++ -std=c++17 -O2 -DNDEBUG -I"$audit/headers" "$audit/$probe.cpp" -o "$audit/$probe"
done
"$audit/probe" > "$audit/engine.csv"
"$audit/probe" > "$audit/engine-repeat.csv"
"$audit/future" > "$audit/future.csv"
"$audit/supplement" > "$audit/supplement.csv"
"$audit/detail" > "$audit/detail.csv" 2> "$audit/detail.stderr"
python3 "$audit/build_processor.py"
"$audit/processor" > "$audit/processor.csv" 2> "$audit/processor.stderr"
"$audit/processor" > "$audit/processor-repeat.csv" 2> "$audit/processor-repeat.stderr"
cmp "$audit/engine.csv" "$audit/engine-repeat.csv"
cmp "$audit/processor.csv" "$audit/processor-repeat.csv"
```

`build_processor.py` übernimmt die vorhandenen JUCE-Defines/Includes und den Linkaufruf aus `/workspace/work/stromscore-4-build/CMakeFiles/ProcessorTests.dir/`. Es kompiliert nur den Diagnose-Treiber und linkt die bestehende Bibliothek; es ersetzt keine Produktdatei. Bei einem anderen Workspace sind diese Pfade und der im Treiber angegebene Pfad zur vorhandenen `BEST_OF_TEST.stromscore-field` anzupassen. Die Bibliothek muss zum untersuchten Quellbaum gehören. Der tatsächliche lokale Bibliothekshash ist im Nachweis gespeichert.

Die Prozessor-Matrix verarbeitet 480 Samples pro Diagnoseblock. STOP/PLAY am gleichen Ort hält die Host-PPQ während des Stillstands fest. „stop2“ ist ein weiterer identischer Stillstandsblock, kein erfundener VST3-STOP-Tastenbefehl. Positionswechsel und `AudioProcessor::reset()` sind getrennte Fälle. Rohzeilen mit `before` enthalten die kumulierten Ereignisse des vorherigen Abschnitts; Hashwerte sind blockweise Ereignisfingerprints, keine MIDI-Dateien.

`motion-continuous` verwendet eine Generator-Kopie zur Beobachtung der ununterbrochenen musikalischen Fortsetzung. Deren physische Ansprüche sind absichtlich kopiert und bilden keinen neuen vollständigen MIDI-Bilanztest. Die vollständigen normalen Verläufe und die echte Prozessor-Matrix prüfen dagegen ihre eigene Note-on/off-Zuordnung und Notenfreigabe nach STOP.

Die Namen `alternative-applied` und `back-applied` bezeichnen lediglich den Messpunkt nach einer Anfrage. Tatsächlicher Status: 0 bereit, 1 Suche, 2 wartet, 3 übernommen, 4 keine geeignete Alternative, 5 Zurück nicht verfügbar, 6 abgebrochen, 7 gestoppt, 8 abgelaufen. Die Suche wird hier nicht so lange verlängert, bis eine gewünschte Erfolgsquote entsteht. Der Treiber wartet außerhalb des Audiocallbacks auf den Worker und beobachtet danach höchstens fünf Viertelnoten; deshalb ist Carpenter im konkreten Test noch im Status „wartet“.

`detail.cpp` enthält ausdrücklich **eine Diagnoseintervention an einer lokalen Generator-Kopie**: Nur `curNextType` wird auf seinen kalten Anfangswert gesetzt. Dadurch wird der Einfluss dieses alten Cachewerts isoliert. Das ist keine Produktkorrektur und keine Empfehlung, künftige Akkorde pauschal als Moll zu behandeln. Die korrekte Zielinformation muss bei einer später autorisierten Korrektur aus der tatsächlichen Harmonie kommen.
