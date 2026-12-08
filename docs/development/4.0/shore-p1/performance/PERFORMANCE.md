# Performance und musikalische Neutralität

Runtime-Quelle: `1a5a358`, gemeinsame Referenz f8bb321/558b142 vor Shore. Tatsächlicher Plugin-Prozessor ohne Synthese, 64 Samples bei 44,1/48 kHz, Tempo 100, D, CC und beide Motivrollen aktiv. Prozess-CPU-Zeit und Wall-Zeit werden getrennt gespeichert. Alle Rohdaten einschließlich Median/p95/p99/p99.9, Maxima, Budgetüberschreitungen und der jeweils 128 stärksten Blöcke stehen in `RESULTS.json`/`EXTRA_CONTROLS.json`. Linux, nicht die Studio-One-Audioumgebung.

32 gepaarte 64-Takt-Läufe über alle bisherigen acht Profile: identische samplebezogene MIDI-/CC-Digests. Vier weitere CUSTOM-Paare: vollständige Ereignisdateien direkt bytegleich verglichen (alter Auswahlindex 8, neuer Index 9). Sechs wiederholte 128-Takt-Shore-Fälle ebenfalls deterministisch. Keine neue globale oder abfrageübergreifende Ergebniszwischenspeicherung.

| Bisheriges Profil | CPU-Mittel vorher/nachher µs | Max vorher/nachher µs |
|---|---:|---:|
| Neutral | 9.16 / 9.09 | 2067 / 1592 |
| John Barry | 10.16 / 9.96 | 4791 / 2895 |
| Bernard Herrmann | 18.25 / 18.64 | 2223 / 92927 |
| John Williams | 9.86 / 9.69 | 6763 / 3067 |
| Ennio Morricone | 9.67 / 9.56 | 934 / 1216 |
| Dark Synth / Carpenter | 9.16 / 9.19 | 3854 / 3198 |
| Jerry Goldsmith | 20.57 / 22.95 | 4066 / 22191 |
| Pop/Rock | 7.11 / 7.45 | 2181 / 19296 |

Maxima sind einzelne beobachtete Blöcke, keine stabilen Laufzeitgarantien. Die auffälligen Fälle Herrmann statisch sowie Goldsmith/Pop schnell wurden in wechselnder Vorher-/Nachher-Reihenfolge je zweimal zusätzlich geprüft. Die 92,9-ms-Herrmann-Spitze trat dabei nicht erneut auf; die Wiederholungsmaxima lagen vorher bei 1,21/4,08 ms, nachher bei 1,31/2,08 ms. Die Goldsmith-Wiederholungen lagen vorher bei 2,94/7,28 ms, nachher bei 3,70/3,51 ms. Bei Pop blieb ein weiterer einzelner 10,3-ms-Ausreißer im neuen Lauf sichtbar. Damit ist eine vollständige Beseitigung seltener Linux-Ausreißer ausdrücklich nicht belegt. Aus den Kontrollpaaren ergibt sich kein konsistenter neuer teurer musikalischer Ausführungspfad; Unterschiede der Verteilungen und die bekannten Startspitzen bleiben ein offener Performance-Prüfpunkt.

| Shore-Weg | Hz | CPU-Mittel µs (Lauf 1/2) | p99.9 µs | Maximum µs | CPU-Blöcke über Budget |
|---|---:|---:|---:|---:|---:|
| 0 | 44100 | 5.53 / 5.40 | 108.1 / 106.5 | 3500 / 2400 | 16 / 1 |
| 0 | 48000 | 5.25 / 5.33 | 98.9 / 102.1 | 1969 / 1879 | 2 / 4 |
| 2 | 44100 | 20.59 / 21.21 | 235.4 / 303.6 | 3783 / 3498 | 11 / 12 |
| 2 | 48000 | 20.52 / 20.63 | 239.9 / 224.7 | 3906 / 4210 | 11 / 25 |
| 5 | 44100 | 25.79 / 25.86 | 334.3 / 287.2 | 9883 / 3357 | 21 / 7 |
| 5 | 48000 | 24.94 / 25.40 | 253.0 / 276.6 | 5207 / 25445 | 13 / 21 |

Budget: 1451,25 µs bei 44,1 kHz; 1333,33 µs bei 48 kHz. Weg 0 statisch, 2 schnelle Bewegung im unteren Feld, 5 schnelle Fahrt durch das gesamte Feld. Die Grenzwertüberschreitungen werden nicht aus den Rohdaten entfernt. Kein Versprechen aussetzerfreier Wiedergabe auf jedem Rechner; Laptop-/Studio-One-Praxistest bleibt erforderlich. Die bisherige Performance-Architektur, unveränderliche Binding-Indizes und abfragegebundene Memoisierung bleiben erhalten.

Reproduktion: `scripts/shore/measure.py --before <f8-Probe> --after <Shore-Probe> --out <Ordner>` und `scripts/shore/controls.py --before ... --after ... --out ... --field <M62-vorbereitet.stromscore-field>`. Probe-Binärhashes und Source-Trees sind in `PROVENANCE.json` gesichert.
