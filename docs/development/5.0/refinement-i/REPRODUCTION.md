# Reproduktion und Nachweisgrenzen

## Bezug und Dateien

Baseline 97f5f0f, abgeschlossener Audit 525a8d2, endgültige Runtime 58791c6. `INTEGRITY_FINAL.json` enthält Source-/Datenbäume und Prüfsummen. Der Datenbaum ist identisch. `production-final` enthält den Endstand; `production` und `INTEGRITY.json` sind bewusst erhaltene Zwischenmessungen von 28e31e3.

Der Baselinebestand unter `docs/research/orchestral-intelligence/measurements` wurde nicht verändert. `cases.json` benennt alle 393 Eingaben, die jeweiligen `meta.json` speichern öffentliche Parameter/Argumente. Die drei CUSTOM-Dateien liegen unter `docs/research/orchestral-intelligence/inputs`. Keine erzwungenen Katalogindizes in der Prozessoraufnahme.

## Prozessorprobe bauen und rendern

`tools/ProductionProbe.cpp` wird mit den **zum selben Source-Stand passenden** Processor/JUCE-Headern und der zugehörigen `Stromscore_SharedCode`-Bibliothek gelinkt. `validation/PRODUCTION_BUILD_FINAL.json` speichert die tatsächlich benutzten vollständigen Compiler-/Linkerbefehle einschließlich Systembibliotheken. Pfade sind die konkrete Cloud-Umgebung; auf einer anderen Maschine die eigenen CMake-/JUCE-Pfade verwenden. Keine Baseline-Bibliothek mit aktuellen Layout-Headern mischen.

Unter Linux brauchen die tatsächlichen GUI-fähigen Prozessoren ein Display beziehungsweise Xvfb und die passenden JUCE-Systembibliotheken. Die dokumentierte Umgebung verwendet `DISPLAY=:99`, `XDG_CONFIG_HOME=/workspace/work/config`, `XDG_CACHE_HOME=/workspace/work/cache`, den JUCE-/Sysroot-Bestand unter `/workspace/work/` und den vorhandenen Wrapper `scripts/headless_realtime.py`.

```bash
python3 docs/development/5.0/refinement-i/tools/compare_matrix.py /pfad/zur/passenden/ProductionProbe
```

Das Werkzeug überspringt vorhandene Ergebnisverzeichnisse: Für eine **neue** Runtime einen getrennten Ausgabeort einstellen oder die bisherigen Ergebnisse vorher außerhalb des Repositorys sichern. Nicht die bestehenden Ordner stillschweigend mit einer anderen Runtime vermischen. Die gemessenen Ereignisse stehen als `events.csv.gz`, öffentliche Zustandsbilder als `states.jsonl.gz`, Vergleich als `differences.json.gz` und Gesamtbefund als `RESULTS.json` bereit.

## Aus vorhandenen Daten auswerten

```bash
python3 docs/development/5.0/refinement-i/tools/package_evidence.py
python3 docs/development/5.0/refinement-i/tools/cc_report.py
```

Zusatzpakete: `mido` für die unabhängige SMF-Leseprüfung, `matplotlib` für Diagramme. Die Skripte vergleichen zusätzlich jede physische Taste und unterscheiden gleichzeitige Reihenfolgeänderungen von geänderten Noten/Gates. MIDI bleibt Typ 0 mit ursprünglicher kanalübergreifender Reihenfolge. Die 960-PPQ-Umrechnung ist im Manifest ausgewiesen. ZIP-CRC und sämtliche geordneten SMF-Ereignisse werden geprüft.

## A03-Quellverfolgung

`TraceProbe.cpp` ist eine reine Offline-Kernreproduktion. Die Protokolle unter `validation/a03` enthalten Callstacks, alle 44 Fehlerereignisse, 34 native Fixture-Kontrollen und die Zuordnung in `CLASSIFICATION.json`. Eine private Kopie von `ScoreEngine.h` erhielt in `removeActive` ausschließlich eine durch `traceNow(currentPerformanceQuarter)` begrenzte Stackausgabe; die Produktquelle wurde dafür nicht instrumentiert. Die nativen Fixture-Noten, Zeiten und Velocities wurden gegen die Prozessoraufnahme kontrolliert; technische Keyswitch-/Generator-Reihenfolge ist dabei separat zu betrachten.

Zusätzlich sind die tatsächlich ausgeführten privaten Piano-Diagnoseskripte unter `tools/source-experiments/` gesichert. Sie zeigen die zwei kausalen Americana-Folgewirkungen und die drei Ablationen. Ausschließlich in temporären Headerkopien arbeiten. Diese absichtlich fehlerhaften Ablationen sind keine Produktvarianten und kein Build zur Hörabnahme.

## Technische Tests

`MusicalRefinementTests.cpp` prüft A01, getrennte RISS-Ansprüche derselben Taste, A02 mit konkreten Pitches/Velocities/Gates, fünf natürliche A03-Fehlerverläufe, reine Handumverteilung einschließlich gehaltener Tasten und unveränderter Quell-Bassaufgabe sowie lange Horn-CC-Gestaltung. `SANITIZER_FINAL.log` betrifft diesen finalen Kernlauf mit ASan/UBSan und Leak-Prüfung.

`local-final.xml` benennt genau die zwölf bestandenen Endstand-Testgruppen. `local-targeted.xml` benennt einen früheren Zwischenstand; nicht addieren und als 28 aktuelle Tests ausgeben. Die abschließende Windows-Abnahme ist separat durch Source-Bäume, 92 CTests, neun LIVE-Gruppen, pluginval-8-Protokoll und vollständigen Workflow belegt. Der alte Artefaktname `Stromscore-4.0-DEV-Targeted-Checks` ist eine historische Workflowbezeichnung; Inhalt und geprüfte Produktversion sind 5.0 DEV.

## Performance

```bash
python3 docs/development/5.0/refinement-i/tools/performance.py /pfad/zur/RealtimeRegressionProbe /pfad/zur/BaselineProbe
```

Ergebnisse ebenfalls nicht zwischen Runtimes wiederverwenden. Vorhandene Dateien sind eine unveränderliche Aufnahme der beiden geprüften Executables. Der vollständige 408-Lauf-Vergleich wurde ohne gleichzeitige lokale Builds/Renderjobs durchgeführt. `RESULTS.json` enthält Mittelwert, Median, p95/p99/p99,9, Maximum, Überschreitungen und Spitzenkontext jedes Laufs; `SUMMARY.json` verwendet den Median dieser Laufstatistiken, keine gepoolten Perzentile. Performancevergleiche sind keine Garantie einer maximalen Hostlatenz und keine akustische Abnahme.
