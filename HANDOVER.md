# STROMSCORE – gesicherter Arbeitsstand

Sicherung: 2026-11-29T19:21:03+01:00 (Europe/Berlin).
Repository: /workspace/work/stromscore
Branch: `develop/composition-core-prototype`
HEAD: `ce7ffebf1c4271671d13c6f97c0542880deab5f9` (`ce7ffeb`, Dokumentation).
Letzte musikalisch abgenommene Runtime: **5ed30a1**.

## Verbindlicher aktueller Auftrag

Nach Unterbrechung zunächst nur Bestand prüfen und sichern. Keine weitere Implementierung, kein Commit, kein Push, kein Build oder Release ohne erneuten Auftrag. Der bisherige kreative Stand bleibt eingefroren. Diese Sicherung verändert keine Quelldatei im Repository.

## Vorbereitete, noch uncommittete 3.0-Arbeiten

- Sichtbare Selektorüberschrift KOMPONIST → STIL; interne Parameter-/Profilidentitäten und Reihenfolge bleiben unverändert.
- Versionsdatei auf 3.0 und Windows-Workflow auf RC1-Kennzeichnung vorbereitet; kein offizielles Release oder Tag.
- Gezielte Prozessor-Korrektur für gemeinsame Musik-/Keyboard-Durchleitungs-/Einzelton-Vorhör-Notenadressen mittels vorhandener Anspruchsverwaltung.
- Einstellungsfenster gehören ausdrücklich dem Editor: nachgewiesener Use-after-free des weiterlaufenden RangePanel-Timers nach Prozessorzerstörung wird verhindert. Der alte Fehler ist nativ und mit ASan reproduziert. Kein Nachweis, dass er die früheren Studio-One-Meldungen verursachte.
- Neue Produktionsprüfungen für alle MIDI-Kanäle, Notenbesitz, State, Callout-Lebensdauer und parallele GUI-/Audio-/Mehrinstanzaktivität.
- Test-Allocator um nothrow-new/delete ergänzt, um seine ASan-Mismatch-Falschmeldung zu beseitigen und die Allokationsüberwachung zu vervollständigen. Keine Produktänderung durch diese Prüfhilfe.
- Mess-/Vergleichswerkzeuge erweitert, insbesondere sieben Stile, 44,1/48 kHz und Kontextdaten für CPU-Spitzen.
- README und deutschsprachige RC-Bedienung, Abnahme, technische Fallübersicht, Supportdiagnose und zurückgestellte Ideen unter `docs/production/3.0/` vorbereitet. Alte README separat erhalten, Forschungsoriginale unverändert.
- Kein musikalischer Generator, Katalog, Profilgewicht oder musikalischer Planer verändert. Produktcodeänderungen befinden sich ausschließlich in PluginProcessor und PluginEditor.

## Nachweislich vorhandene Prüfergebnisse

- 72/72 reguläre Kerntests bestanden (`rc3-core-tests.log`).
- 21/21 Release-Prozessorprüfungen bestanden, auch nach Test-Allocator-Korrektur (`rc3-processor-final-tests.log`).
- 19/19 Kernprüfungen unter ASan/UBSan bestanden (`rc3-core-asan.log`).
- **20/21 instrumentierte Prozessorprüfungen bestanden; ein offener Fehler:** `ProcessorProfileSwitch`, `Tests/ProfileSwitchProcessorTests.h:72`, Bedingung `completed==8`. Keine abgeschlossene Ursachenklärung! Nicht als vollständiger Sanitizer-Erfolg ausgeben.
- ThreadSanitizer-Belastungslauf beendet mit drei bestandenen Zyklen und ausgeglichener Notenbilanz; im vorhandenen Log keine ThreadSanitizer-Warnung. Dieser endliche Test ist keine universelle Race-Freiheitsgarantie.
- 1.831/1.831 vollständige geordnete Generator-MIDI-Ereignisvergleiche gegen 5ed30a1 identisch; Rohdaten im Repository unter `docs/production/3.0/MIDI_REGRESSION.json`.
- 240/240 vollständige Prozessor-Ereignisstrom-Prüfsummenvergleiche gegen 5ed30a1 identisch (`PROCESSOR_REGRESSION.json`). Das sind Prüfsummenvergleiche, keine gespeicherten vollständigen Roh-MIDI-Dateien.
- Originaler Release-GUI-/Audio-/State-Stress: 9 Prozessorlebensdauern, 1.460.082.048 beschleunigte Samples, 296.306 physische Note-ons, ausgeglichene Bilanz. Beschleunigte Samples entsprechen nicht derselben real verstrichenen DAW-Zeit.
- Linux-VST3-Build und sieben Paketprüfer-Tests waren erfolgreich. Noch kein neuer geprüfter Windows-RC bereitgestellt.

## Noch offen vor einem 3.0-RC

1. Offenen instrumentierten Profilwechseltest untersuchen. Nicht allein aus dem Assertion-Fehler eine Produktursache ableiten; zuerst Testablauf/Timing/Instrumentierung isolieren.
2. Abschließenden Prüfnachweis konsolidieren. TECHNICAL_REVIEW.md ist ausdrücklich eine unvollständige Arbeitsfassung; aktuelle vollständige Logs dieser Sicherung berücksichtigen.
3. Isolierte Performance-Matrix ohne parallele Builds/Tests durchführen, Spitzen nachmessen und auswerten. Werkzeuge sind vorbereitet; die neue vollständige Matrix wurde noch nicht durchgeführt und keine zusätzliche Runtime-Performance-Optimierung abschließend nachgewiesen.
4. Historische Studio-One-Absturzursache und unerwartet deaktivierte Range-Schalter sind ohne Original-Hostdaten nicht abschließend zugeordnet. Kanalprüfungen fanden keine Kanal-3/4-Sonderregression. Die mögliche Oktavverwechslung bleibt eine plausible Anwendererklärung, kein nachgewiesener Codefehler.
5. Technischen Abschlussbericht, Performance-Grenzen und RC-Testanleitung finalisieren.
6. Erst nach erneuter Freigabe zum Fortsetzen: lokale Änderungen committen, Entwicklungsbranch pushen; Windows-x64, Regressionen, Paketprüfung und pluginval Strictness 8 ausführen; heruntergeladenes RC-Artefakt auf Commit, Version, Integrität, Binär-/Plugin-Identität und Prüfprotokolle kontrollieren.
7. Kein offizielles Release und kein Tag; anschließend praktische Anwenderabnahme.

## Wiederherstellung aus dem ZIP

Das ZIP enthält `GIT_HISTORY.bundle`, `UNCOMMITTED.patch`, Git-Status, diese Notiz und unter `repository/` sämtliche von Git erfassten sowie nicht ignorierten neuen Dateien des aktuellen Arbeitsverzeichnisses. Zusätzlich sind vorhandene wesentliche Prüflogs gesichert. Große lokale Buildverzeichnisse, Compiler, Binärdateien und ignorierte Caches sind nicht Bestandteil der Quellstandsicherung.

1. ZIP in einen leeren Ordner entpacken.
2. `git clone -b develop/composition-core-prototype GIT_HISTORY.bundle stromscore`
3. Den gesamten Inhalt von `repository/` über das geklonte `stromscore/` kopieren. Dadurch werden auch die bislang ungetrackten neuen Tests, Skripte und Dokumente wiederhergestellt.
4. `git -C stromscore status --short --branch` mit `GIT_STATUS.txt` vergleichen.

Alternativ genügt das vorhandene lokale Repository: Arbeitsverzeichnis ist weiterhin vollständig erhalten. Die Sicherung ist eine zusätzliche unabhängige Kopie. Sie ist keine Windows-Plugin-Installationsdatei.
