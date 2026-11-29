# STROMSCORE 3.0 – abschließende Echtzeit-Untersuchung

## Ergebnis und Aussagegrenze

Die vorhandenen Optimierungen bleiben erhalten. Eine zusätzliche musikalisch neutrale Runtime-Optimierung wurde in diesem Abschluss **nicht erzwungen**: Es gibt weiterhin einzelne deutliche CPU-Budgetüberschreitungen, aber keinen belastbar isolierten neuen algorithmischen Fehler, dessen gezielte Korrektur ohne musikalische Änderung nachgewiesen wäre. Die funktionalen Fehlerkorrekturen betreffen Notenbesitz und Fensterlebensdauer, nicht vereinfachte Komposition.

Empfehlung für den persönlichen Produktionsbetrieb: zunächst **1024 Samples**, anschließend gegebenenfalls 512 Samples am tatsächlichen Studio-One-Projekt mit den externen Instrumenten erproben. 64/128 Samples werden nicht pauschal als aussetzerfrei freigegeben. Auch 1024 Samples sind keine universelle Deadline-Garantie; die Aussage gilt zunächst für die gemessenen Kontexte.

## Aufbau und wiederverwendete Runtime

1.328 reguläre Prozessorläufe liefern 1.424 Instanzdatensätze: sieben feste SCORE-Stile und Neutral POP/ROCK; 44,1/48 kHz; 64/128/256/512/1024 Samples; ruhige und intensive statische Einstellungen, schnelle XYZ-Fahrten, Stop/Seek/Loop, Profilwechselketten, CC, zwölf aktive Drumspuren, serielle/parallele Vierinstanzfälle und tatsächlicher GUI-/Message-Loop-Betrieb. Zwei Wiederholungen in umgekehrter Reihenfolge. Einzelfälle umfassen 32 Takte, Mehrinstanzfälle 128 Takte, zeitlich getaktete GUI-Fälle acht Takte. 4/4, D, 100 BPM, melodische Rollen zur Belastungsprüfung aktiviert. Die addierte simulierte Instanzspielzeit beträgt 38,31 Stunden; das sind **keine 38 Stunden realer DAW-Betrieb**.

Gemessen wird das tatsächliche `processBlock`, Thread-CPU separat von monotoner Wandzeit, mit bestehenden Release-/O3-/LTO-Einstellungen. Keine lokalen Compiler, Sanitizer oder Regressionstests liefen parallel. Die Umgebung besitzt eine cgroup-Quote von zwei CPU-Kernen, ohne Echtzeitpriorität. Externe unkontrollierte Systemlast kann dennoch verbleiben. Vier parallele Worker bilden nicht die konkrete Studio-One-Threadplanung nach.

Verwendet wurde der bereits gebaute und funktional validierte Rescue-Prozessorprobe. Der Audiopfad ist gegenüber der konsolidierten Fassung identisch; lediglich Parameter-Anzeigename und nichtmusikalische GUI-/Hilfetexte wurden anschließend geändert. Der vollständige Processor-C++-Vergleich nach Normalisierung dieses Anzeigenamens ist dokumentiert. Musikalische Quellen und Katalogdaten sind gegenüber 5ed30a1 unverändert. Provenienz und Binärhash: `performance/PROVENANCE.json`.

Konstruktor, `prepareToPlay`, externe Parameter-Setter, Prüfsummenbildung und Berichtsausgabe gehören nicht zur gemessenen einzelnen Callback-Zeit. Die erste musikalische Planung in `processBlock` ist enthalten. Die separaten funktionalen Tests prüfen Allokationen; Zeitmessung und Heap-Wächter werden nicht vermischt. Die leere Messhülle benötigt im Median 0,185 µs CPU und 0,402 µs Wandzeit, mit einem einzelnen CPU-Ausreißer von 589,680 µs. Messaufrufe werden nicht künstlich abgezogen.

## Vollständige Messwerte

[RESULTS.md](performance/RESULTS.md) enthält Mittelwert, Median, p95, p99, p99.9, Maximum und Budgetüberschreitungen für sämtliche Raten/Puffergrößen sowie profilfixierte 128-Sample-Kontexte und die einzelnen Mehrinstanz-/GUI-Fälle. Pro Zusammenfassung wird der schlechteste Einzelversuch gezeigt; Quantile verschiedener Versuche werden nicht als vermeintlich gepooltes Quantil gemittelt. Rohdaten: `performance/REALTIME_RAW.jsonl`.

Über 27.409.024 gemessene Einzelinstanzblöcke ohne GUI ergeben sich 3.136 CPU- und 3.327 Wandzeitüberschreitungen. Das größte Einzelprozessor-CPU-Maximum beträgt **74,477 ms**; die zugehörige Wandzeit liegt ebenfalls bei etwa 74,570 ms. Solche Ereignisse dürfen nicht als bloße Wandzeitunterbrechung abgetan werden.

Bei 128 Samples werden über alle zugehörigen Szenarien und beide Raten 372 CPU-Überschreitungen beobachtet. Bei 1024 Samples tritt in dieser Einzelinstanzmatrix bei beiden Raten keine Budgetüberschreitung auf; das größte CPU-Maximum beträgt dort 10,613 ms. Bei 512 Samples bleiben einzelne Überschreitungen, darunter ein Maximum von etwa 51,044 ms. Damit gibt es keine pauschale Freigabe kleiner Puffer allein aufgrund niedriger Mittelwerte.

Die Vierinstanz-Rohdaten unterscheiden serielle Batch-CPU von einzelnen parallelen Thread-CPU-Zeiten. Gleichzeitig anfallende Planungsgrenzen können sich auf demselben Hostthread addieren. Die GUI-Fälle enthalten tatsächliche Zeichnung und Message-Loop-Aktivität, sind aber kein vollständiger Windows-/Studio-One-/Library-Benchmark.

## Nachmessung der auffälligsten Kontexte

Die drei größten unterschiedlichen Einzelinstanzkontexte wurden je fünfmal ohne Instrumentierung wiederholt:

| Kontext | ursprüngliches CPU-Maximum | fünf Wiederholungen: min / Median / max |
|---|---:|---:|
| Williams, schnelle XYZ-Fahrt, Drums/CC, 44,1 kHz, 256 Samples | 74,477 ms | 2,962 / 3,092 / 3,872 ms |
| Neutral SCORE, schnelle XYZ-Fahrt, 44,1 kHz, 64 Samples | 72,679 ms | 1,314 / 2,450 / 3,382 ms |
| Neutral POP/ROCK, statischer intensiver Kontext, 48 kHz, 128 Samples | 71,789 ms | 0,457 / 0,910 / 3,137 ms |

Die drei großen ursprünglichen Maxima traten in diesen 15 Nachläufen nicht erneut auf. Das widerlegt ihre Existenz nicht und beweist keine Betriebssystemursache. Auch die gewöhnlicheren Maxima können kleine Pufferbudgets überschreiten. Alle musikalischen Ereignisstrom-Prüfsummen blieben identisch.

## Zusätzliche Funktionslokalisierung

Weitere 15 diagnostische Wiederholungen zeichneten ausschließlich im eigenen Offline-Prozessorprobe Stack-Stichproben auf. Die nominale 1-ms-CPU-Abtastung erreicht hier tatsächlich meist etwa **4 ms** Abstand. Vier CPU-Uhr-Aufrufe pro Block wurden vollständig kontrolliert; dadurch lassen sich vorhandene Stichproben dem gemessenen Callback zuordnen. Die Instrumentierung und ihre Zeitwerte werden ausdrücklich nicht mit den unverfälschten Deadline-Messungen vermischt. Sie wird nicht in das Plugin eingebaut oder verteilt.

An einzelnen auffälligen Callbacks zeigen die Stichproben vorhandene Arbeitsanteile in `Generator::nextOnset`, `motifOccurrence` / `performanceMaterial`, `popLeadWindow` / `melodicRoleWindow` sowie `playableMelodyHandoff` / `motifHarmonyAt`. Diese Vorprüfungen dienen musikalischer Rollen- und Harmoniekonsistenz. Bei nur null oder einer Stichprobe in vielen kurzen Maximalblöcken ist daraus kein konkreter überflüssiger Rechenpfad und erst recht keine Ursache der nicht erneut aufgetretenen 70-ms-Spitzen bewiesen.

Deshalb werden weder musikalische Prüfungen entfernt noch spekulative Plan-Caches, vereinfachte Motive, geringere Rollenaktivität oder zusätzliche Latenz eingeführt. Die seltenen großen CPU-Spitzen bleiben kausal nicht abschließend zugeordnet. Rohstacks, aufgelöste Symbole, unverfälschte Nachläufe und getrennte instrumentierte Daten sind im Verzeichnis `performance/` erhalten. Auch die 15 instrumentierten Läufe liefern unveränderte MIDI-Prüfsummen.

## Technische und musikalische Neutralität

Keine Harmonieauswahl, Profilgewichtung, Notenlänge, Velocity, CC-Kurve, Motivplanung, Bassfigur, Sequenz, Tupferfigur oder Langzeitentwicklung wurde zur Verbesserung eines Benchmarks geändert. Die bisherigen 1.831 vollständigen Generator-Ereignisvergleiche und 240 Prozessor-Ereignisstrom-Prüfsummenvergleiche bleiben gültig. Die zusätzlichen technischen Note-on/off-Abweichungen bei gemeinsam verwendeten Musik-/Keyboard-/Einzeltonadressen sind gesondert als notwendige Fehlerkorrektur dokumentiert.
