# STROMSCORE 4.1 – Startperformance

Ausgangsbuild: `11425be`. Direkte historische Vergleichsbasis: `600748d`, danach `a2358685` vor A2 und der aktuelle Prozessor. Endgültige Runtime: **`a331219d`**, S1+S2+S3. Das offizielle Release 4.0, die Goldreferenz und die pausierte 5.0-Entwicklung bleiben unverändert.

## Ergebnis

Nachgewiesene unnötige Arbeit beim Start wird entfernt, ohne musikalische Entscheidungen, MIDI-/CC-Ereignisse oder Notenzeitpunkte zu ändern. Besonders Williams und Herrmann profitieren; bei Shore hängt der Gewinn deutlich vom musikalischen Kontext ab. Es gibt **keine Garantie knackserfreien 64-Sample-Betriebs in sämtlichen Situationen**. Die erstmalig nötige Planung und nicht eindeutig geklärte seltene Linux-Spitzen bleiben reale Grenzen.

## Regression gegenüber 600748d

Die Stände wurden tatsächlich aus ihren Git-Quellen mit denselben Releaseoptionen in denselben realen Plugin-Prozessorrunner übersetzt und direkt gemessen. Keine Gegenüberstellung nur älterer Durchschnittsberichte. Die alten Windows-DLLs wurden dabei nicht unter Linux ausgeführt.

`PluginProcessor.cpp` ist zwischen `600748d` und `11425be` bytegleich. Die vollständige Source-Differenz liegt in `evidence/HISTORY_SOURCE_DIFF.patch`, die Commitfolge in `evidence/HISTORY_LOG.txt`. Änderungen danach: gültige lange Träger und eigenständiges RISS-Ownership (`92c75d9b`, `c0487113`); lokale ursprüngliche Gate-/Wiedereinstiegskorrekturen (`1d73f5bd`); A2 im eng begrenzten bestehenden Passing-Scratch; GUI und LIVE-Versionstext. Katalogdaten sind unverändert.

`1d73f5bd` ergänzt eine notwendige Schichtrekonstruktion bei bekannter Schichtharmonie. Dies kann Arbeit beim Wiedereinstieg hinzufügen, erklärt aber keinen kalten Erststart ohne bekannte Schichtharmonie. Diese Fehlerkorrektur wird nicht zurückgenommen. Die unnötigen Chase-Prognosen existieren bereits seit `bd119bc6`, also vor der Goldreferenz.

Die folgende historische Tabelle zeigt den Median des ersten PLAY-Callbacks in CPU-µs, 64 Samples/48 kHz, XYZ 17/33,5/50 %, Seed 23, nach tatsächlicher State-Roundtrip-Ladung. Historische Stände drei, aktuelle/Kandidaten fünf Wiederholungen; exakt gepaarte Unterschiede stehen zusätzlich in `measurements/PAIRED_COMPARISONS.json`.

| Stil | 600748d | vor A2 | 11425be | Motiv-Kürzung | beide Kürzungen |
|---|---:|---:|---:|---:|---:|
| Neutral | 186.7 | 213.5 | 184.9 | 186.3 | 189.0 |
| Barry | 615.3 | 612.3 | 596.6 | 597.9 | 583.3 |
| Herrmann | 980.4 | 1037.1 | 992.4 | 827.0 | 778.4 |
| Williams | 1107.9 | 1167.1 | 1106.1 | 470.7 | 415.6 |
| Morricone | 208.3 | 159.6 | 147.3 | 151.9 | 145.6 |
| DarkSynth | 297.7 | 300.2 | 311.2 | 374.6 | 312.6 |
| Goldsmith | 344.6 | 276.2 | 271.5 | 270.4 | 280.6 |
| PopRock | 139.8 | 140.2 | 136.8 | 138.2 | 137.8 |
| Shore | 1818.3 | 1891.5 | 1861.9 | 1882.9 | 1698.0 |
| XMAS | 1395.3 | 1393.4 | 1461.7 | 1470.7 | 1412.5 |
| CUSTOM | 197.6 | 185.8 | 186.6 | 207.8 | 178.5 |
| Americana | 1700.9 | 1696.5 | 1784.6 | 1720.7 | 1666.3 |

Damit ist **kein großer allgemeiner kalter Startkostensprung nach 600748d nachgewiesen**. Bereits die Referenz überschreitet in einzelnen Profilen das 64-Sample-Budget. Auch in den identisch wiederholten STOP/PLAY-, Home-, XYZ-, Stil- und Seek-Szenarien lässt sich aus dieser Reihe kein eindeutiger späterer Commit als Ursache der gemeldeten starken Studio-One-Verschlechterung festlegen. Beispielsweise Shore-Resume: 472 → 459 → 451 µs (600748d / vor A2 / 11425be); Williams-Home: 991 → 923 → 919 µs. Kleine Mehr-/Minderkosten und einzelne Ausreißer sind vollständig erhalten. Historische musikalische Unterschiede durch die genannten bereits abgenommenen Fehlerkorrekturen werden nicht auf 600748d zurückgesetzt; der strenge musikalische Bestandsschutz gilt zur aktuellen Referenz 11425be. Die Anwenderbeobachtung wird dadurch nicht widerlegt; ihr genauer Studio-One-Auslöser bleibt unbestimmt.

## Übernommene Kürzungen

- **S1, bde48053:** Ein schon endgültig verworfener Motivkandidat wird nicht weiter über restliche Noten und Auflösungen geprüft. Jeder noch zulässige Kandidat durchläuft alle bisherigen Prüfungen.
- **S2, dc1f8894:** Keine Chase-Prognose, wenn selbst der früheste rekonstruierbare Einsatz nicht vor PLAY liegt; keine Folgeprognose jenseits des begrenzten Lookbacks. Subtick-Positionen und Swing werden anhand ihrer tatsächlichen Aufführungszeit berücksichtigt. Der normale Dispatcher bearbeitet den Einstieg unverändert.
- **S3, a331219d:** Die vorhandene Rangformel wird unverändert wiederverwendet. Da Registerkosten nichtnegativ sind, kann die kostenfreie Platzierung als Ranguntergrenze dienen. Nur wenn schon diese strikt schlechter ist als der vorhandene Sieger, entfallen unentscheidende teure Prüfungen. Reihenfolge, Gleichstände, Gewichte, IDs und deterministische Ziehungen bleiben erhalten.

Die Gültigkeit einschließlich Scratch-/Cachewirkungen ist separat in [VALIDITY.md](VALIDITY.md) begründet. Keine neue musikalische Auswahllogik und kein persistenter Cache; keine neuen Allokationen, Locks, Dateioperationen, Threads oder Startverzögerungen im Audiopfad. Die vorherigen RISS-, Transport-, Ownership- und Wiedereinstiegskorrekturen bleiben erhalten. N01/N02 und Goldsmith U01 werden nicht bearbeitet.

## Messverfahren

Identisch eingefrorene Produkt-TUs, identischer JUCE-/Compiler-/Link-Aufbau; Link-Maps und Buildbefehle liegen in `evidence/`. Bei der aktuellen Referenz werden nachweislich unveränderte Produktobjekte wiederverwendet; der Editor stammt aus 11425be. Der diagnostische Freundzugriff ändert kein Layout und wird ausschließlich nach dem Callback benutzt. In den Zeitmessungen sind Snapshot-Abfragen, Ereignisdateiausgabe und Funktionszähler ausgeschaltet.

Gemessen wird der tatsächliche `processBlock()` mit Thread-CPU- und monotoner Wandzeit. MIDI-/CC-Hashes und Dateiausgabe erfolgen außerhalb des gemessenen Callbacks. Neue Prozessorinstanz je Lauf, gespeicherter Projektzustand über `getStateInformation` / `setStateInformation`, identische Parameter und Hostpositionen. Kein vorgeschalteter stummer Audioblock vor dem ersten PLAY. Keine parallel laufenden lokalen Builds oder Regressionstests während der Messungen; Inventare und CPU-Umgebung sind gesichert. Eine verfügbare CPU wird für alle Varianten gleich gebunden. Dies ist eine begrenzte virtuelle Linux-Umgebung, kein Echtzeit-DAW-/Laptop-Nachweis.

Alle elf Profile inklusive POP/ROCK sowie CUSTOM, 64/128 Samples und 44,1/48 kHz. Sieben PLAY-Situationen: erster Start nach Laden, STOP/PLAY an derselben Position, Home, XYZ/UNRUHE unmittelbar vorher geändert, Stilwechsel im Stillstand, Stil-/Positionswechsel, Rücksprung an andere bekannte Position. Der jeweilige Zielstil steht in der gespeicherten Abschnittskonfiguration; Fallnamen bezeichnen den Ausgangsstil.

1008 getrennte historische/S1/S2-Matrixläufe, 640 erste Bestätigungsläufe, 324 S3-Pilotläufe, 720 endgültige Matrixläufe, 640 endgültige Bestätigungsläufe, 432 zusätzliche Kontrollläufe und 20 Peak-Replays. Die Serien bleiben getrennt. Es werden keine musikalischen Ergebnisse auf Aktivitätsquoten optimiert.

Der vorhandene Runner richtet zusätzliche kurze Blöcke an Viertelgrenzen aus; das angegebene Budget ist das nominelle Pufferbudget. Das Startfenster umfasst die ersten 32 nominellen Pufferlängen, gegebenenfalls 33 tatsächliche Callbacks. Die exakten ersten und nachfolgenden Blöcke stehen in jedem `startup.csv`. Ganze Laufstatistiken schließen die Transportabschnitte ein. Mittel/Median/p95/p99/p99,9/max sind je Lauf erhalten; fünf bzw. zwanzig Einzelstarts erlauben keine belastbare seltene p99,9-Startgarantie.

## Endgültige direkte Messreihe

Erster Callback, CPU-µs, Median fünf Wiederholungen, 64 Samples/48 kHz, derselbe mittlere XYZ-Punkt. Die Zwischenfassung S1+S2 bleibt sichtbar.

| Stil | 11425be | S1+S2 | S1+S2+S3 | Änderung zu 11425be |
|---|---:|---:|---:|---:|
| Neutral | 185.2 | 189.7 | 243.5 | +31.5 % |
| Barry | 667.1 | 596.1 | 530.0 | -20.6 % |
| Herrmann | 994.8 | 871.6 | 544.7 | -45.2 % |
| Williams | 1077.1 | 424.8 | 424.0 | -60.6 % |
| Morricone | 148.4 | 157.5 | 149.3 | +0.7 % |
| DarkSynth | 288.3 | 324.4 | 299.5 | +3.9 % |
| Goldsmith | 278.0 | 292.0 | 299.1 | +7.6 % |
| PopRock | 136.7 | 145.6 | 143.0 | +4.6 % |
| Shore | 1939.6 | 1719.4 | 1133.4 | -41.6 % |
| XMAS | 1397.7 | 1334.9 | 1424.1 | +1.9 % |
| CUSTOM | 181.9 | 189.7 | 201.9 | +11.0 % |
| Americana | 1768.2 | 1665.1 | 1683.3 | -4.8 % |

Die kurze Reihe enthält auch ungünstige Kontrollwerte; sie werden nicht verschwiegen. Bei Neutral wurde der anfängliche Anstieg in einer zusätzlichen alternierenden Reihe mit jeweils 24 neuen Starts pro Punkt nicht in dieser Größe bestätigt:

| Kontrollpunkt | 11425be | endgültig |
|---|---:|---:|
| Neutral 0/0/0 | 146.5 | 146.7 |
| Neutral 17/33,5/50 | 184.2 | 193.3 |
| Neutral 80/90/100 | 223.2 | 207.7 |
| Dark Synth 17/33,5/50 | 301.6 | 309.8 |
| Goldsmith 17/33,5/50 | 273.0 | 271.9 |
| CUSTOM 17/33,5/50 | 221.2 | 223.8 |

Kleine Mehrkosten einzelner Kontrollen und Streuungen bleiben sichtbar. Kein allgemeiner Beschleunigungsanspruch für jeden Stil, Punkt oder Callback. Die laufende Last außerhalb der erfassten Startfenster bleibt niedrig; alle einzelnen Laufstatistiken stehen in den Daten.

### UNRUHE 0 – zwanzig unabhängige Starts

XY 17/33,5 %, Seed 23, 64 Samples/48 kHz. Empirische Einzelstartwerte in µs.

| Stil | Median vorher → nachher | Maximum vorher → nachher | über 1333 µs vorher → nachher |
|---|---:|---:|---:|
| Herrmann | 1118.2 → 416.7 | 3085.0 → 964.1 | 1 → 0 |
| Williams | 1030.7 → 389.9 | 1345.8 → 1483.4 | 2 → 1 |
| Shore | 1900.5 → 1768.0 | 2134.6 → 3812.8 | 20 → 20 |

Shore profitiert hier nur wenig im Median; alle 20 Starts bleiben budgetkritisch und einzelne Spitzen sind höher. Die klare Verbesserung bei UNRUHE 50 % darf nicht als vollständige Lösung des Shore-Starts bei UNRUHE 0 dargestellt werden. Williams hat trotz des deutlich kleineren Medians einen höheren einzelnen Maximalwert.

### Keine Verlagerung auf Folgeblöcke

Mittlerer Punkt, 64/48 kHz; Median der fünf Läufe, CPU-µs.

| Stil | Summe Startfenster vorher → nachher | höchster Folgecallback im Fenster vorher → nachher |
|---|---:|---:|
| Herrmann | 1131.3 → 684.2 | 9.6 → 9.1 |
| Williams | 1230.9 → 575.7 | 9.7 → 9.3 |
| Shore | 2199.3 → 1432.4 | 13.8 → 20.0 |

Die eingesparte Startarbeit taucht nicht als gleich große nachgelagerte Planungswelle auf. Anfangsnoten behalten ihre bisherigen Samplepositionen; weder eine neue Latenz noch stumme Vorbereitungsblöcke werden eingeführt.

## Budgets und seltene Spitzen

Endgültige Matrix, je 120 Läufe pro Variante und Blockgröße, beide Sample-Raten zusammen. Nominalbudget: 64 Samples = 1333,3/1451,2 µs (48/44,1 kHz), 128 Samples = 2666,7/2902,5 µs.

| Messung | 11425be | endgültig |
|---|---:|---:|
| erster PLAY-Callback über Budget, 64 | 28 | 21 |
| PLAY-Startfenster-Callbacks über Budget, 64 | 146 | 68 |
| alle Callbacks über CPU-Budget, 64 | 159 | 99 |
| alle Callbacks über Wandzeitbudget, 64 | 166 | 102 |
| erster PLAY-Callback über Budget, 128 | 0 | 0 |
| alle Callbacks über CPU-Budget, 128 | 6 | 4 |

Spitzen außerhalb der Startfenster sind dadurch nicht pauschal beseitigt: in dieser Matrix 13 → 31 CPU-Überschreitungen außerhalb der PLAY-Startfenster. Das größte gemessene CPU-Einzelereignis der endgültigen 64er-Reihe beträgt 11,089 ms, gegenüber 5,269 ms vorher. Es liegt außerhalb des Startfensters im Fall mit Ausgangsstil Neutral, im späteren Abschnitt mit angefordertem Barry-Profil. Der entsprechende Callback bei sample 344064/q 5,746667 wurde zehnmal je Variante mit exakt denselben Eingaben erneut gespielt: dort nur 17–30 µs (Referenz) bzw. 16–32,5 µs (endgültig) oder entsprechende obere Grenzen unterhalb der 64 größten Peaks. Die 11-ms-Spitze ist an dieser Stelle nicht reproduzierbar. Andere Replay-Blöcke erreichten dennoch bis 6,248 ms in der neuen Variante.

Große reine Wandzeitabstände zeigen Verdrängung, erklären aber keine ebenfalls hohen Thread-CPU-Werte. Die aufgezeichneten Kontextwechsel, User-/Systemzeit und Seitenfehler erlauben keine belastbare pauschale Zuordnung sämtlicher CPU-Ausreißer zu externem Scheduling. Diese seltenen Linux-Spitzen bleiben **ungeklärt**, nicht wegdefiniert oder als sicher behoben gemeldet. Auch der schwächere Laptop und der konkrete Studio-One-Start benötigen praktische Nachprüfung.

## Musikalischer Bestand und technische Abnahme

S1, S1+S2 und S1+S2+S3 wurden jeweils separat gegen die gültigen 1649 Originalreferenzen und 220 Auditverläufe geprüft: **je 1869/1869 geordnete Ereignisvergleiche und musikalische Zustandsvergleiche exakt, alle 36 tatsächlich vorhandenen SMF-Dateien bytegleich**. Die restlichen Fälle besitzen keinen eigenen SMF-Vergleich; ein N/A-Flag darf nicht als 1869 Exportdateien ausgelegt werden.

Die Referenzgültigkeit für 11425be folgt aus der vorigen exakten A2-Abnahme und dem danach reinen GUI-Diff; die vorliegenden Prüfungen verwenden diesen bestehenden Bestand unverändert. Zusätzlich direkt zwischen aus 11425be gebautem Prozessor und Endfassung: **144/144 vollständige Ereignis- und Zustandsspuren** nach Projektladung, mit Swing 0/50/100 %, exakten und Subtick-Einstiegen, STOP/PLAY, Sprüngen und Loops. First-Note-on bleibt identisch. Alle 480 Hashpaare der endgültigen Matrix, 320 der endgültigen Bestätigung, 144 Dreiergruppen der Kontrollreihe sowie 10 Peak-Replaypaare sind unverändert. Die Hashkontrollen ergänzen die vollständigen CSV-/SMF-Nachweise und ersetzen sie nicht.

Die vollständigen Prüfprogramme lesen nach dem Callback zusätzliche Zustände; diese Läufe sind ausdrücklich keine Performance-Messung. Im Produkt keine Änderung an GUI, Parametern, gespeicherten Bereichen, Stilmaterial, Motiven, Musical Morphing, UNRUHE, Transportsemantik, Notenlängen, Velocity oder CC-Modell.

### Windows

[Windowslauf 48641734493](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48641734493) auf **a331219d**: vollständig erfolgreich. **86/86** gezielte Tests, keine übersprungenen Tests; **9/9** echte LIVE-Gruppen mit zwei Instanzen; **pluginval Strictness 8: SUCCESS**; Versions-, x64- und Installations-ZIP-Prüfung bestanden. Native Source-/Data-Bäume stimmen exakt mit dem eingefrorenen Git-Stand überein.

Paket: [Stromscore-v4.1-DEV-a331219-Windows-VST3.zip](windows/Stromscore-v4.1-DEV-a331219-Windows-VST3.zip), SHA-256 `9ace9dad64a2b02314498c2f8619941838a88a3d8321121deaf94a2b37f9028c`. Das Paket enthält den installierbaren VST3-Bundle; unverändert aus dem erfolgreich geprüften CI-Artefakt übernommen. Geprüfte Protokolle und Metadaten liegen neben dem Paket sowie in `WINDOWS_RESULT.json`.

Kein offizielles Release und kein Tag. Der vorläufige Windowslauf für S1/S2 wurde zugunsten der endgültigen Fassung beendet und nicht als bestandene Schlussprüfung gezählt. Quantitative Vorher-/Nachher-Zeiten oben stammen aus dem kontrollierten Linux-Prozessorlabor, nicht aus einer bereits erfolgten Studio-One-Hörabnahme.

## Reproduktion und Ablage

- `VALIDITY.md`: semantischer Nachweis und Grenzen der drei Kürzungen.
- `evidence/`: eingefrorene Compile-/Linkbefehle, Source-Hashes, Link-Maps, historische Source-Differenz und Prozessinventare.
- `validation/*/RESULTS.json` und `SUMMARY.json`: vollständige Einzelvergleiche je Kandidat.
- `focused/`, `focused-rank/`: direkte vollständige Wiederanlaufvergleiche; aussagekräftige komplette CSV-/Zustandsspuren komprimiert.
- `measurements/`, `confirmation/`, `rank-pilot/`, `measurements-final/`, `confirmation-final/`, `control-confirmation/`, `peak-replay/`: getrennte Serien, Eingaben, CPU-/Wandzeit, Startfenster, Peaks und Hashes.
- `tools/`: reale Prozessorprogramme, eingefrorene Buildwerkzeuge, Vergleich und Auswertung. Pfade dokumentieren die benutzten separaten Worktrees und können für einen neuen Laborpfad angepasst werden.

Pro-Lauf-Rohdateien werden nach Abschluss verlustfrei in `RAW_RUNS.tar.gz` gesichert. `RAW_MANIFEST.json` enthält SHA-256 jedes ursprünglichen Inhalts; das Archiv wurde vor Entfernen der losen Laborkopien vollständig dagegen geprüft. Zum Fortsetzen einer Serie zunächst im betreffenden Verzeichnis entpacken; zusammengefasste JSON-Daten und Tabellen bleiben direkt lesbar. Keine Messung wurde nachträglich gefiltert, bereinigt oder als Ausreißer gelöscht.

## Praktischer Test

DAW schließen, bisherigen DEV-VST3-Bundle mit dem neuen Paket ersetzen und Studio One neu starten. Dieselben Puffer-, Dropout- und musikalischen Einstellungen verwenden. Je Profil: Projekt laden → PLAY; STOP/PLAY unverändert; Projektanfang; andere Position; Stil sowie XY/UNRUHE im Stillstand ändern → PLAY. Besonders Williams/Herrmann und Shore bei UNRUHE 0 und 50 % vergleichen. Musikalisch muss dieselbe Idee mit denselben Einsätzen erhalten bleiben.

Der Build ist eine messbar schnellere, musikalisch unveränderte Entwicklungsfassung, keine Zusicherung sämtlicher Echtzeitgrenzen. Weitere Runtime-Optimierungen werden in diesem Paket nicht ergänzt.
