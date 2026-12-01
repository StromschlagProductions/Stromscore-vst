# Zusätzlicher Callback-Aufwand von Auftrag 05

Reproduktion: `c++ -std=c++17 -O2 -pthread -ISource tools/alternative_performance.cpp -o /tmp/alternative_performance`, dann `/tmp/alternative_performance`. Acht Stile × fünf Blockgrößen, 48 kHz, je 16 Takte, D/100 BPM/4/4/XYZ 0,45/0,75/0,65. Zwei ALT und eine Rückkehr. Thread-CPU-Zeit der eigentlichen Verarbeitung, keine Host-Wartezeit. Offline wartet der Testhost nach einer Anforderung außerhalb des gemessenen Audiocallbacks auf den Hilfsthread.

Der Audiopfad enthält keine Probe-Renderings. Ein ursprünglicher synchroner Suchversuch wurde wegen beobachteter hoher Verarbeitungsspitzen verworfen. Die verbleibende Übergabe kopiert einen begrenzten Enginezustand und verwaltet feste Mailbox-/Verlaufsdaten. Der Hilfsthread hält private Engine-Kopien; nach Abschluss schläft er 20 ms zwischen Abfragen. Kein Busy-Wait im Audiothread.

| Samples | Budget µs | Höchstes Gesamt-p99,9 µs | Höchstes Gesamtmaximum µs | Überschreitungen (alle Stile) | Höchstes Übergabe-p99,9 µs | Höchstes Übergabemaximum µs |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 1333.3 | 348.0 | 6987.4 | 14 | 30.4 | 1100.5 |
| 128 | 2666.7 | 303.2 | 3642.2 | 3 | 34.7 | 851.7 |
| 256 | 5333.3 | 288.6 | 3192.9 | 0 | 22.5 | 1558.8 |
| 512 | 10666.7 | 434.1 | 3869.6 | 0 | 58.6 | 377.6 |
| 1024 | 21333.3 | 1819.7 | 3322.6 | 0 | 75.9 | 538.5 |

Die Rohdaten enthalten je Kombination auch Mittelwert, Median, p95 und p99. Übergabe = `AlternativeSession::before` + `after`, einschließlich Annahme-/Katalogprüfung und Snapshot bei Anforderung; Gesamt = Übergabe + bestehender Generator. Diese einmalige lokale Intrinsic-Messung trennt die neue Übergabe vom Generator, ist aber **kein kausaler Vorher/Nachher-Nachweis aller Maxima und keine Zusicherung störungsfreien DAW-Betriebs bei 64/128 Samples oder mehreren Instanzen**. Insbesondere bestehen noch kleine-Puffer-Budgetüberschreitungen. Die bereits dokumentierten übrigen Engine-Spitzen werden in diesem Auftrag nicht spekulativ umgebaut.

Die Sucharbeit ist endlich: höchstens acht Kandidaten, zwei Takte musikalischer Nachweis pro Kandidat plus fester Vorlauf, zusätzlich höchstens 2048 Arbeitseinheiten je Anfrage. Abbruch wird zwischen Einheiten geprüft. Je Instanz gibt es einen eigenen Hilfsthread und vor dem Audiobetrieb allokierten Speicher. Bei echter Rechnerüberlastung oder zu spätem Ergebnis wird eine Anfrage ausdrücklich als verspätet verworfen. Das verhindert einen vom Betriebssystemzeitplan abhängigen späten musikalischen Wechsel; es garantiert nicht unter jeder Last eine erfolgreiche Alternative.

Der Determinismusnachweis liefert dem Offlinehost die fertige Antwort vor Weiterlaufen als definierten vollständigen Eingang. Bei gleichen Eingaben einschließlich diesem Kontrollverlauf bleiben Entscheidung, Übernahmezeit und MIDI identisch über unterschiedliche Audioblockgrößen. Eine Aussage zeitplanunabhängiger erfolgreicher Bedienung wäre weitergehend und wird nicht getroffen.

Keine Audio-Thread-Heapallokationen/C-Heapallokationen oder wartenden Sperren durch die neue Sitzung in den gezielten Kern- und tatsächlichen Prozessortests. Kein Zugriff des GUI-Threads auf `Generator::musicalState()` oder andere Engine-Thread-APIs; GUI/State lesen kohärente Wertkopien.
