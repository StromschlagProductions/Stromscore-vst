# Performance und musikalische Neutralität – X-MAS P1

Tatsächlicher Plugin-Prozessor ohne Synthese,64Samples,44,1/48kHz,100BPM,D,CC und Motivrollen aktiv. Prozess-CPU und Wall-Zeit separat; sämtliche Mittel/Median/p95/p99/p99.9/Maxima/Budgetüberschreitungen und stärksten128 Blöcke stehen unverändert in den JSON-Rohdaten. Keine Compiler-/Sanitizer-/GUI-Testläufe parallel zu diesen Messungen. Linux Cloud ist keine Studio-One-Audioabnahme.

36 vollständige gepaarte64-Takt-Läufe: alle neun bisherigen Profile liefern exakt dieselben samplebezogenen MIDI-/CC-Digests wie der gesicherte Shore-Referenzprozessor. Vier weitere CUSTOM-Kontrollen vergleichen die vollständigen tatsächlichen Ereignisdateien bytegleich, einschließlich vorbereiteter M6.2-Felder (alter Auswahlindex9, neu10). Sechs doppelte128-Takt-X-MAS-Szenarien sind exakt deterministisch. Keine neue globale oder abfrageübergreifende musikalische Ergebniszwischenspeicherung.

| Bisheriges Profil | CPU-Mittel vorher/nachher µs | Max vorher/nachher µs |
|---|---:|---:|
| Neutral | 9.67 / 10.00 | 3903 / 4698 |
| John Barry | 10.29 / 10.58 | 2276 / 7283 |
| Bernard Herrmann | 18.76 / 20.07 | 11147 / 2304 |
| John Williams | 9.75 / 10.04 | 2331 / 2072 |
| Ennio Morricone | 9.61 / 10.01 | 3373 / 1625 |
| Dark Synth / Carpenter | 9.08 / 9.77 | 3531 / 4057 |
| Jerry Goldsmith | 20.58 / 23.20 | 6567 / 134777 |
| 80s Pop/Rock | 7.31 / 7.30 | 17441 / 2252 |
| Howard Shore | 16.22 / 16.94 | 4101 / 4289 |

Die Werte sind Messungen, keine garantierten Laufzeitobergrenzen. Unterschiede kleiner Mittelwerte und einzelne Maxima werden nicht als bewiesene Beschleunigung oder vollständige Beseitigung der bekannten Linux-Ausreißer ausgegeben. Kontrollwiederholungen in wechselnder Vorher-/Nachher-Reihenfolge stehen in EXTRA_CONTROLS/PEAK_CONTROLS.

| X-MAS-Weg | Hz | CPU-Mittel µs (1/2) | p99.9 µs (1/2) | Maximum µs (1/2) | CPU-Budgetüberschreitungen (1/2) |
|---|---:|---:|---:|---:|---:|
| 0 | 44100 | 7.00 / 7.38 | 116.8 / 165.6 | 2462 / 4043 | 3 / 6 |
| 0 | 48000 | 7.03 / 7.00 | 123.0 / 124.0 | 3256 / 2091 | 6 / 5 |
| 2 | 44100 | 26.01 / 25.53 | 358.9 / 245.7 | 10489 / 7008 | 29 / 9 |
| 2 | 48000 | 25.38 / 24.99 | 254.2 / 223.9 | 4260 / 2908 | 7 / 5 |
| 5 | 44100 | 36.67 / 36.74 | 279.4 / 257.1 | 11578 / 2521 | 11 / 5 |
| 5 | 48000 | 36.76 / 36.13 | 288.5 / 247.3 | 3727 / 2443 | 5 / 9 |

Weg0 statisch;2 schnelle untere Feldfahrt;5 schnelle Fahrt über das gesamte Feld. Die gestressten Wege automatisieren XYZ in JEDEM64-Sample-Block; normale Mausbewegung aktualisiert wesentlich seltener. Budget1451,25µs bei44,1kHz beziehungsweise1333,33µs bei48kHz. Es bleiben einzelne Überschreitungen, insbesondere Start-/Planungslasten und seltene Spitzen. CPU-Zeit oberhalb des Budgets ist tatsächliche gemessene Verarbeitung und wird nicht pauschal als Scheduling abgetan; deutlich größere Wall-Zeit bei kleiner CPU-Zeit weist dagegen auf externe Unterbrechungen hin. Einzelne Spitzen erfordern weiterhin einen Praxistest. Kein Versprechen aussetzerfreier Wiedergabe auf jedem Laptop.

Shore-Wiederholung: Max vorher/nachher 63802/2801µs; exaktes MIDI/CC.

Shore-Wiederholung: Max vorher/nachher 3337/2996µs; exaktes MIDI/CC.

Zusätzliche X-MAS-Extremfahrt: Max 5963µs bei Viertelposition 261.720.

Zusätzliche X-MAS-Extremfahrt: Max 5171µs bei Viertelposition 7.042.

Alle50 Harmoniemodelle und vollständige Figuren bleiben erhalten. Gemeinsame Bindungsindizes, abfragegebundene Memoisierung und die bestehende960-PPQ-Ausführung werden wiederverwendet. Aufwendige Quelldaten-/Frame-/Beziehungsprüfung erfolgt offline. Audiothread: keine neuen Dateien, Validierungsdurchläufe, Heap-Allokationen oder blockierenden Synchronisationen; zusätzliche Drumdaten werden nur beim bestehenden bounded-Snapshotwechsel gelesen. Die Kern- und tatsächlichen Prozessortests prüfen C++-/C-Heap beziehungsweise physischen Notenbesitz.

Reproduktion: scripts/xmas/measure.py, controls.py und peak_controls.py. PROVENANCE.json nennt Referenz, Source/Data-Trees und die tatsächlichen Probe-Hashes. Keine Aussage über die Rechenlast eines externen Orchester-VSTi.

In dieser finalen Stichprobe trat ein einzelner Goldsmith-Kontrollblock von134,8ms Prozess-CPU bei Viertel33,998 auf (44,1kHz, schnelle volle Automation). CPU und Wall-Zeit waren nahezu gleich; eine bloße externe Scheduling-Pause ist damit nicht belegt. Zwei unmittelbar folgende Wiederholungen derselben Parameter lieferten nachher Maxima2,72/1,44ms, vorher1,00/2,53ms. Der134,8-ms-Block war nicht reproduzierbar; Ursache bleibt offen. Auch die Referenz zeigte seltene große Ausreißer (zusätzliche Shore-Kontrolle63,8ms). Diese Werte bleiben vollständig in den Rohdaten. Kein vollständiger Beweis harter Echtzeitgrenzen, kein Weglassen ungünstiger Ergebnisse.
