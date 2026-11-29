# STROMSCORE 3.0 – Fortsetzung und dauerhafte Prüfhistorie

## Gesicherte Ausgangspunkte

- Musikalische Anwenderreferenz: `5ed30a1`; ursprüngliche Dokumentation `ce7ffeb`.
- Vollständiger geretteter Zwischenstand: `rescue/stromscore-3.0-20261129`, `ee9e09a` (bleibt unverändert).
- Parallel vorbereiteter Produktionsstand: `main` / `d593546`; Windows-Codeprüfung `24a9eb4`.
- Version bleibt 3.0, keine musikalischen Erweiterungen. Die fertiggestellten Screenshots und Release-/Installationsunterlagen werden erhalten.

## Bereits gültige Ergebnisse und ihr Geltungsbereich

Windows-Lauf 46289802989: 68/68 Tests, pluginval Strictness 8 und Paketprüfung bestanden. Linux-Lauf 46289802983: regulärer Prozessor-/Engine-Job mit 88/88 Tests erfolgreich. Der getrennte instrumentierte Engine-Job hatte 61/72 Tests bestanden und wurde im Test 62 durch das 60-Minuten-Joblimit beendet, ohne bis dahin einen Testfehler zu melden. Damit existiert noch keine vollständige ASan-Freigabe aus diesem Lauf.

Die zwei nachgewiesenen Rescue-Produktkorrekturen (zusätzliche MIDI-Notenbesitzer und Editor-/Callout-Lebensdauer) waren in diesem parallelen Release-Code nicht enthalten und werden gezielt übernommen. Deshalb sind die bisherigen Windows-Ergebnisse eine gültige Vorprüfung, aber keine abschließende Prüfung dieser zusätzlichen Korrekturen.

Unverändert wiederverwendbar bleiben die vollständigen 1.831 Generator-Ereignisvergleiche und 240 Prozessor-Ereignisstrom-Prüfsummenvergleiche gegen 5ed30a1, 72 reguläre lokale Kerntests, 19 lokale ASan/UBSan-Kernprüfungen und der vorhandene ThreadSanitizer-Belastungsnachweis. Musikalische Engine-/Katalogquellen bleiben unverändert. Host-/GUI-Anzeigenamen aus der Release-Vorbereitung werden beibehalten; ID `komponist` bleibt unverändert.

## Abgeschlossene Untersuchung des offenen lokalen Profilwechseltests

Der frühere ASan-Lauf scheiterte ausschließlich an `completed==8` nach rund 66,5 s, ohne Speicher-/UBSan-Meldung. Der vorhandene Test beendet seine Message-Loop nach pauschal 60 s Gesamtzeit. Mit demselben instrumentierten Binärprogramm, denselben acht Szenarien und allen 56 GUI-Zuständen besteht er isoliert in **23,916 s**. Beleg: `validation/PROFILE_SWITCH_ISOLATED.txt`.

Der Wächter berücksichtigt jetzt den tatsächlichen Fortschritt der bereits vorhandenen 56 Prüfstufen und meldet nach zwei Minuten ohne Stufenfortschritt einen Fehler. Die fachlichen Assertions, alle acht Szenarien und sämtliche MIDI-/GUI-Prüfungen bleiben erhalten. Zusätzlich gilt das äußere CTest-Zeitlimit. Dies ist eine Korrektur der Prüfhilfe, keine musikalische oder Laufzeitänderung.

## CI-Abschluss ohne ausgelassene Prüfungen

Der vollständige instrumentierte Engine-Build erfolgt einmal. Vier disjunkte CTest-Shards teilen sämtliche mindestens 72 Tests im Rundlauf auf; Inventar und genaue Zuordnung werden maschinenlesbar geprüft und gesichert. Es werden keine Tests entfernt. Jeder Test verwendet weiterhin ASan und UBSan. Reguläre und instrumentierte tatsächliche Prozessorprüfungen laufen zusätzlich und enthalten sowohl die 64 Produktionsmatrixfälle aus der Release-Vorbereitung als auch alle sechs Rescue-Prüfgruppen. GUI-Sanitizer prüfen Speicherzugriffe und UB, jedoch keine Leak-Freiheit externer Font-/Display-Caches; Engine-Shards behalten Leak-Erkennung aktiv.

## Noch abzuschließen

- Isolierte Performance-Matrix aller sieben Stile und POP/ROCK mit 44,1/48 kHz, fünf Puffergrößen, Kontext-/Transportwechseln, Drums/CC, Mehrinstanzen und GUI; Spitzen nachmessen, keine musikalische Optimierung erzwingen.
- Finale Windows- und aufgeteilte Linux-/Sanitizer-Gates auf dem konsolidierten Quellstand.
- Konkretes heruntergeladenes 3.0-Windows-ZIP mit Commit-/Versions-/Architektur-/Plugin-Identität, CRC, SHA-256 und Prüfprotokollen kontrollieren.
- Abschließende deutsche Berichte und geprüfte Produktionsversion bereitstellen; keine weitere kreative Entwicklung.

## Abgleich der Bedienhinweise

`ScoreEngine.h` verwendet `popMelodicRoles`, `popLeadWindow`, `leadHook` und den gemeinsamen Motivpfad auch für die optionale Hauptmelodie in POP/ROCK. README, Stil-Tooltip und die betreffenden Hilfetexte beschreiben deshalb beide Betriebsarten. Die veraltete Reduktion von Herrmann auf Harmoniegewichte, feste Neutral-Katalogzahlen im Stil-Tooltip und pauschale Aussagen zu immer spielendem Bass/Fläche wurden aus diesen Bedienhinweisen entfernt. Kein musikalischer Algorithmus wurde dafür geändert.

## Erster isolierter Performance-Durchlauf dauerhaft gesichert

664 vollständige Prozessorläufe (712 Einzelinstanz-Datensätze einschließlich Vierinstanzfällen) sind im ersten Durchgang abgeschlossen; eine zweite Wiederholung in umgekehrter Reihenfolge läuft. Es liefen keine lokalen Compiler, Sanitizer oder Regressionstests parallel. Die gesonderte Messhülle über 100.000 Wiederholungen hat 0,185 µs CPU-Median und einen einzelnen CPU-Maximalwert von 589,680 µs. Daraus wird keine universelle Obergrenze abgeleitet.

Messprogramm: vorhandener O3-/Release-/LTO-Prozessorprobe des geretteten und bereits validierten Runtime-Codes. Die konsolidierte Produktfassung unterscheidet sich danach ausschließlich in nichtmusikalischen Anzeige-/Hilfetexten; musikalische Quellen, `processBlock` und sämtliche Audiopfad-Verbraucher sind unverändert. Allokationswächter gehören zu den separaten funktionalen Prozessorprüfungen, nicht zur Taktmessung. Der Probe ergänzt sieben Profilidentitäten, 44,1/48 kHz, fünf Blockgrößen, CC/Drums, Mehrinstanzen, Transport und tatsächlichen GUI-Betrieb. Keine neuen Performance-Optimierungen wurden ohne Nachweis erzwungen.

## Vollständige isolierte Messung und Artefaktprüfung abgeschlossen

1.328 Läufe / 1.424 Instanzdatensätze, zwei Wiederholungen, danach 15 unverfälschte und 15 getrennt instrumentierte Nachläufe sind abgeschlossen. Alle Nachlauf-MIDI-Prüfsummen sind identisch. Die seltenen ursprünglichen 70-ms-CPU-Spitzen konnten in den 15 unverfälschten Nachläufen nicht wiederholt werden; ihre Ursache bleibt ohne belastbare Funktionszuordnung offen. Keine spekulative Runtime-Optimierung und keine musikalische Vereinfachung. Details und Pufferempfehlung: PERFORMANCE.md.

Windows-Lauf 46296888577 auf `a854833` ist vollständig erfolgreich: 74/74 Tests, pluginval Strictness 8, Paketprüfung. Das heruntergeladene 3.0-AMD64-ZIP wurde mit CRC/Pfaden, SHA-256, nativer PE-Architektur, Modulversion und unveränderten VST3-Klassen-IDs gegen 5ed30a1 geprüft. SHA-256: `a5e14d96d95784cd328b5d483843c1fc613cdd92106f2e804d5499fcc236c64f`. Reguläre und instrumentierte Linux-Prozessorläufe bestehen jeweils 22/22 Prüfungen einschließlich der beiden Rescue-Korrekturen und der 64 Produktionsmatrixfälle.

Die JUnit-Datei wird von CTest relativ zu `--test-dir build` angelegt. Die Workflow-Sammlung wurde auf `build/*-results.xml` berichtigt. Der bereits abgeschlossene Lauf enthält trotzdem die vollständigen LastTest.log-Protokolle; deren 22 eindeutige Test-Erfolge sind geprüft. Diese reine Berichtigung der Belegsammlung ändert weder eine ausgeführte Prüfung noch den geprüften Produktcode.

## Noch gesperrte Freigabe: zwei historische Vergleichsfälle

Der erste vollständige aufgeteilte Sanitizer-Lauf erreicht alle 72 Engine-Tests: 70 bestanden, zwei MIDI-Vergleichsassertions fehlgeschlagen. `ChordDispositionComparison`: Kontrollausgabe `2009-auto`, 90 BPM. `HarmonyDataRegression`: SCORE-Index 47, Neutral, kontinuierlicher Transport. Keine ASan-/UBSan-Speicherfehlermeldung in diesen Belegen. Reguläre und instrumentierte tatsächliche Prozessorprüfungen sind vollständig grün. Die beiden bisher hinter dem alten Joblimit liegenden Vergleiche werden jetzt gezielt isoliert; kein Test wird übersprungen und keine musikalische Abweichung ungeprüft akzeptiert. Die Veröffentlichung bleibt gesperrt. Rohbeleg: `validation/CORE_CI_COMPARISON_FAILURES.txt`.

Die erste isolierte Nachstellung des SCORE-Index-47-Falls mit GCC 14 / O1 / ASan ist gegenüber der historischen O2-Referenz bytegleich. Der Fehler ist damit lokal noch nicht reproduziert. Die gezielte CI-Diagnose verwendet deshalb exakt die archivierten fehlgeschlagenen archivierten CI-Binärdateien und kontrollierte O1/O2-/Sanitizer-Referenzbuilds für nur diese zwei Eingaben. Der Diagnosemodus ist ausdrücklich keine Release-Abnahme und endet absichtlich nicht erfolgreich; die vollständige Freigabesperre bleibt bestehen.

## Gezielte Compilerkontrollen für den Dispositionsvergleich

Die Diagnose auf dem CI-Runner (GCC 15.2.0, GLIBC 2.43) reproduziert die zwei fehlenden Stich-Ereignisse bei `2009-auto`, 90 BPM. Historische und aktuelle O1-Ausgaben sind untereinander identisch; historische und aktuelle O2-Ausgaben sind ebenfalls untereinander identisch. Das Verhalten tritt auch ohne Sanitizer auf. Damit ist es kein neuer Dispositions- oder ASan-Speicherfehler, sondern ein bislang unfairer historischer Vergleich zwischen verschiedenen Optimierungsstufen. Es wird noch kein Produktalgorithmus geändert.

Der vermeintlich gleiche HarmonyDataRegression-Fall mit Durchgänge AUS ist in allen sechs Varianten identisch. Die ursprüngliche Vergleichsschleife prüft jedoch zusätzlich Durchgänge EIN, ohne dieses Flag in der Fehlermeldung auszugeben. Diese zweite Eingabe wird deshalb mit denselben archivierten Binärdateien separat nachgestellt. Diagnosebeleg: `validation/HISTORICAL_COMPARISON_DIAGNOSIS.json`.

## Historische Vergleiche: Ursache bestätigt und vollständiger Nachlauf

Auch der Durchgangston-Fall ist bei identischer Optimierung bytegleich: historische und aktuelle O1-Ausgabe stimmen ebenso überein wie historische und aktuelle O2-Ausgabe. ASan/UBSan verändert diese Zuordnung nicht. Beide Fehler entstehen durch den unfairen O2/O1-Vergleich mit GCC 15.2. Die aktuelle Plugin-Ausgabe wird nicht geändert. Nur die zwei historischen Prüfprogramme erhalten explizit O2 passend zu ihren bereits O2-kompilierten Referenzen; Sanitizer bleiben aktiv, sämtliche MIDI-Assertions und Testfälle bleiben erhalten. Der vollständige Nachlauf beider Vergleiche verwendet den archivierten Build, während die übrigen 70 bestandenen Kernprüfungen und die Prozessor-/Windows-Nachweise für unveränderte Produktquellen weiter gelten. Noch keine Produktionsfreigabe vor erfolgreichem Nachlauf.

## Abschließender Nachlauf bestanden

Lauf 46300999613 erfolgreich. Originalartefakt 15327270452 heruntergeladen, XML und vollständige JSON-Ergebnisse geprüft und dauerhaft gespeichert. ChordDispositionComparison: 243 vollständige 128-Takt-A/B-Kontexte, Blockvergleiche und zwölf Transpositionen. HarmonyDataRegression: 1.008/1.008 bytegleich, 2.016 zusätzliche Blockvergleiche. Tatsächliche Compile-Kommandos belegen finales O2 und aktive ASan/UBSan-Flags. Beide neuen Testnamen ersetzen exakt die zwei ursprünglichen Fehlschläge; zusammen mit den 70 unveränderten Erfolgen sind alle 72 Kernprüfungen bestanden. Windows 74/74, Prozessor Release 22/22 und ASan/UBSan 22/22 sowie pluginval 8 bleiben gültig, da Source/data/tools/Tests seit a854833 unverändert sind. QUALIFICATION.json führt die Belege zusammen. Keine neue Runtime-Korrektur nach den zwei geretteten Produktfehlern notwendig. Technischer Abschluss mit dokumentierten Host-/Performance-Grenzen; keine offizielle Veröffentlichung und kein Tag.

## Veröffentlichung nach ausdrücklicher Freigabe

Version 3.0 über main/fd8df90 veröffentlicht. Windows-Release-Workflow 46304668774 und Linux-Nachlauf 46304665552 erfolgreich. Tag `v3.0` zeigt auf fd8df90, /releases/latest auf v3.0. Öffentlichen Download selbst bezogen; Paket und veröffentlichte SHA-Datei stimmen mit den GitHub-Asset-Digests überein. Öffentliches ZIP: `2e40b308f19fabc18cf05fe935aa88bcc88b47b9ba430ac310074b87295fb368`. Homepage-Repository hat vor/nach Veröffentlichung denselben HEAD; bestehende Ausschlüsse für Bundle und automatische Kacheln geprüft. Keine Runtime-Änderungen. Aktuelle Belege unter PUBLICATION.json und validation/RELEASE_*.

Der lokale CLI-Upload der ergänzten Berichte wurde am Upload-Host mit HTTP 401 abgewiesen, während API- und Git-Zugriff funktionieren. Das Plugin-ZIP und seine SHA-Datei blieben unverändert. Die Berichtswiederherstellung erfolgt mit dem regulären GITHUB_TOKEN eines gezielten Actions-Jobs, ohne neuen Build. Vor dem Upload werden unveränderter Produktquellbaum, veröffentlichter Tag und Asset-Prüfsumme verifiziert.
