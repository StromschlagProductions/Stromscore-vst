# Performance und musikalische Neutralität – Cinematic Americana P1

Tatsächlicher Plugin-Prozessor ohne Synthese,64Samples,44,1/48kHz,100BPM,D,CC und Motivrollen aktiv. Prozess-CPU und Wall-Zeit separat; sämtliche Mittel/Median/p95/p99/p99.9/Maxima/Budgetüberschreitungen und stärksten128 Blöcke stehen unverändert in den JSON-Rohdaten. Keine Compiler-/Sanitizer-/GUI-Testläufe parallel zu diesen Messungen. Linux Cloud ist keine Studio-One-Audioabnahme.

40 vollständige gepaarte64-Takt-Läufe: alle zehn bisherigen Profile liefern exakt dieselben samplebezogenen MIDI-/CC-Digests wie der gesicherte X-MAS-Referenzprozessor. Vier weitere CUSTOM-Kontrollen vergleichen die vollständigen tatsächlichen Ereignisdateien bytegleich, einschließlich vorbereiteter M6.2-Felder (Auswahlindex10 unverändert). Sechs doppelte128-Takt-Americana-Szenarien sind exakt deterministisch. Keine neue globale oder abfrageübergreifende musikalische Ergebniszwischenspeicherung.

| Bisheriges Profil | CPU-Mittel vorher/nachher µs | Max vorher/nachher µs |
|---|---:|---:|
| Neutral | 10.38 / 9.66 | 4614 / 3155 |
| John Barry | 10.35 / 10.44 | 2349 / 2765 |
| Bernard Herrmann | 19.74 / 20.62 | 3576 / 3957 |
| John Williams | 9.80 / 9.90 | 2903 / 9480 |
| Ennio Morricone | 9.69 / 9.59 | 44794 / 2590 |
| Dark Synth / Carpenter | 9.39 / 9.52 | 1358 / 2442 |
| Jerry Goldsmith | 22.57 / 22.72 | 43014 / 86489 |
| 80s Pop/Rock | 7.17 / 7.14 | 3484 / 3802 |
| Howard Shore | 16.77 / 16.51 | 2600 / 3190 |
| X-MAS | 21.23 / 21.46 | 2790 / 5885 |

Die Werte sind Messungen, keine garantierten Laufzeitobergrenzen. Unterschiede kleiner Mittelwerte und einzelne Maxima werden nicht als bewiesene Beschleunigung oder vollständige Beseitigung der bekannten Linux-Ausreißer ausgegeben. Kontrollwiederholungen in wechselnder Vorher-/Nachher-Reihenfolge stehen in EXTRA_CONTROLS und gegebenenfalls PEAK_CONTROLS.

| Americana-Weg | Hz | CPU-Mittel µs (1/2) | p99.9 µs (1/2) | Maximum µs (1/2) | CPU-Budgetüberschreitungen (1/2) |
|---|---:|---:|---:|---:|---:|
| 0 | 44100 | 5.50 / 5.47 | 78.4 / 77.2 | 1741 / 1712 | 1 / 1 |
| 0 | 48000 | 5.48 / 5.43 | 75.7 / 75.4 | 1926 / 1745 | 4 / 1 |
| 2 | 44100 | 26.00 / 25.57 | 271.9 / 241.6 | 8948 / 2334 | 29 / 5 |
| 2 | 48000 | 25.02 / 25.89 | 206.0 / 271.1 | 5257 / 13335 | 2 / 28 |
| 5 | 44100 | 42.37 / 42.77 | 378.5 / 349.1 | 27471 / 77236 | 21 / 14 |
| 5 | 48000 | 41.41 / 41.86 | 273.6 / 306.6 | 10342 / 5529 | 28 / 22 |

Weg0 statisch;2 schnelle untere Feldfahrt;5 schnelle Fahrt über das gesamte Feld. Die gestressten Wege automatisieren XYZ in JEDEM64-Sample-Block; normale Mausbewegung aktualisiert wesentlich seltener. Budget1451,25µs bei44,1kHz beziehungsweise1333,33µs bei48kHz. Es bleiben einzelne Überschreitungen, insbesondere Start-/Planungslasten und seltene Spitzen. CPU-Zeit oberhalb des Budgets ist tatsächliche gemessene Verarbeitung und wird nicht pauschal als Scheduling abgetan; deutlich größere Wall-Zeit bei kleiner CPU-Zeit weist dagegen auf externe Unterbrechungen hin. Einzelne Spitzen erfordern weiterhin einen Praxistest. Kein Versprechen aussetzerfreier Wiedergabe auf jedem Laptop.

Alle71 Harmoniemodelle und vollständige Figuren bleiben erhalten. Gemeinsame Bindungsindizes, abfragegebundene Memoisierung und die bestehende960-PPQ-Ausführung werden wiederverwendet. Aufwendige Quelldaten-/Frame-/Beziehungsprüfung erfolgt offline. Audiothread: keine neuen Dateien, Validierungsdurchläufe, Heap-Allokationen oder blockierenden Synchronisationen; zusätzliche Drumdaten werden nur beim bestehenden bounded-Snapshotwechsel gelesen. Die Kern- und tatsächlichen Prozessortests prüfen C++-/C-Heap beziehungsweise physischen Notenbesitz.

Reproduktion: scripts/americana/measure.py, controls.py. PROVENANCE.json nennt Referenz, Source/Data-Trees und die tatsächlichen Probe-Hashes. Keine Aussage über die Rechenlast eines externen Orchester-VSTi.
