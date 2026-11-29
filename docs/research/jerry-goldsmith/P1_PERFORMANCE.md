# Goldsmith P1 – Echtzeitbeobachtung

Die Messung verwendet den vorhandenen Engine- und echten JUCE-Prozessor-Probe bei 48 kHz, 100 BPM, unbegrenztem Betrieb, D und aktivierten melodischen Rollen. Blockgrößen 64/128/256/512/1024; Ruhe, hohe statische Aktivität, schnelle XYZ-Fahrt, Transport-/Seek-Wechsel sowie CC-Bewegung. Zwei Wiederholungen und zusätzliche Läufe mit vier Instanzen. Reproduktion: `scripts/measure_goldsmith.py ENGINE_PROBE PROCESSOR_PROBE`; Rohdaten in `P1_PERFORMANCE.jsonl`.

CPU-Zeit des ausführenden Threads und verstrichene Wandzeit werden getrennt erfasst. Die lokale Umgebung ist eine gemeinsam genutzte Linux-VM; parallele Builds und Tests können die Wandzeit stark verlängern. Die Messwerte sind keine Garantie für Windows/Studio-One-Latenzen. Kleine Blockbudgets werden nicht allein anhand des Mittels bewertet: p95/p99/p99.9, Maximum und Budgetüberschreitungen bleiben in den Rohdaten sichtbar.

Unveränderliche Quellendaten und Kontextrechte werden offline erzeugt. Die Laufzeit führt weder JSON-Parsing noch Datenimport aus. Neue Kontextrechte werden binär in sortierten statischen Tabellen gesucht. Ganze Figuren werden mit bestehenden Fähigkeitsprüfungen zugelassen. Kein neuer Cache mit unbeschränktem Wachstum und keine blockierende Synchronisation.

Die Prozessorprüfungen überwachen C++- und C-Heap-Allokationen in `processBlock()`; die Core-Prüfung kontrolliert zusätzliche C++-Allokationen. Bestehende seltene Verarbeitungsspitzen werden nicht durch musikalische Vereinfachung kaschiert. Dieses Paket enthält keine neue allgemeine Performance-Refaktorierung.

## Messwerte des P1-Prüflaufs

GCC 14; Engine-Probe `-O2`, echter Prozessor CMake Release mit bestehendem LTO. Lokale Parallelbelastung durch Builds/Prüfungen; kein isolierter Vorher/Nachher-Geschwindigkeitsnachweis. 120 Datensätze: 54 Engine-Läufe und 66 Prozessor-/Instanzdatensätze. Die Tabelle zeigt den jeweils schlechtesten Wert aus zehn Einzelinstanzversuchen (fünf Kontexte, zwei Wiederholungen), keine zusammengefassten Blockquantile. Zeiten in µs; Budgetüberschreitungen über diese zehn Versuche summiert.

| Probe | Samples | Mittel | Median | p95 | p99 | p99.9 | CPU-Maximum | CPU über Budget | Wandzeit-Maximum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| engine | 64 | 44.74 | 42.60 | 83.29 | 110.15 | 335.17 | 4477.12 | 17 | 4478.12 |
| engine | 128 | 49.14 | 43.66 | 99.93 | 158.56 | 416.97 | 2695.88 | 1 | 4102.85 |
| engine | 256 | 46.39 | 43.26 | 87.25 | 140.88 | 273.78 | 2622.48 | 0 | 2625.90 |
| engine | 512 | 47.30 | 43.75 | 95.26 | 136.03 | 216.85 | 2764.77 | 0 | 2765.41 |
| engine | 1024 | 52.17 | 46.98 | 109.06 | 164.54 | 338.17 | 2891.64 | 0 | 2892.43 |
| processor | 64 | 35.63 | 33.08 | 72.42 | 116.06 | 319.79 | 21314.70 | 64 | 21315.00 |
| processor | 128 | 38.31 | 33.44 | 79.64 | 128.50 | 761.54 | 7221.69 | 6 | 14430.20 |
| processor | 256 | 37.17 | 33.51 | 86.24 | 137.55 | 311.24 | 2614.90 | 0 | 2615.21 |
| processor | 512 | 38.11 | 33.75 | 90.50 | 128.74 | 397.75 | 5126.59 | 0 | 5127.77 |
| processor | 1024 | 49.90 | 41.18 | 109.17 | 188.90 | 437.42 | 2948.36 | 0 | 2948.96 |

Blockbudgets: 1.333/2.667/5.333/10.667/21.333 µs. Echte Thread-CPU-Spitzen überschreiten bei kleinen Puffern weiterhin das Budget. Sie werden nicht pauschal zu Betriebssystempausen erklärt. Die höheren Wandzeitspitzen zeigen zusätzlich Unterbrechungen unter lokaler Parallelbelastung. Die bisherige Untersuchung `docs/development/REALTIME_PERFORMANCE.md` dokumentiert bereits vorher seltene, noch nicht abschließend kausal zugeordnete CPU-Ausreißer. P1 beseitigt diese bekannte Grenze nicht.

### Vier Instanzen

Serielle Ausführung auf demselben Thread; beim Prozessor wird die Gesamt-Batchzeit verwendet. Kein Nachweis der DAW-eigenen parallelen Threadplanung.

| Probe | Kontext | Wiederholung | CPU-Maximum Gesamtbatch µs | Batch über Budget |
|---|---:|---:|---:|---:|
| engine | 2 | 0 | 6130.41 | 2 |
| engine | 3 | 0 | 3544.91 | 1 |
| engine | 2 | 1 | 1593.80 | 0 |
| engine | 3 | 1 | 30385.30 | 147 |
| processor | 2 | 0 | 3300.31 | 2 |
| processor | 3 | 0 | 55809.10 | 20 |
| processor | 2 | 1 | 3005.48 | 2 |
| processor | 3 | 1 | 2279.38 | 0 |
