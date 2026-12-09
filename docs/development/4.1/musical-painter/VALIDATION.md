# Technische Abnahme – The Musical Painter 4.1 DEV

Laufzeitbasis: a2358685 / unveränderte Runtime aus 1d73f5bd. Die nachfolgenden Dokumentationscommits ändern den geprüften Produktcode nicht. Gegenreferenz: 600748dc9e5523583a2e1b0a39c8902a7665eb14. Eine technische DEV-Abnahme ist keine musikalische Anwenderfreigabe.

## Musikalische Vergleichsprüfung

Die vollständigen Ergebnisse und jeder einzelne geänderte Prozessorfall stehen in [IMPLEMENTATION.md](IMPLEMENTATION.md), [SUMMARY.json](SUMMARY.json) und [CLASSIFICATION.json](CLASSIFICATION.json). Alle 1.649 Harmonieverläufe und 84.150 dichten Auswahlpunkte sind identisch. Außerhalb der erklärten A01/A02/A03-Folgen bleiben vollständige MIDI-/CC-Ströme identisch. Null-Gates 3.515 → 271; kein neu eingeführtes Null-Gate, keine Notenbilanzverletzung. 271 alte Vordergrundfälle bleiben bewusst zurückgestellt. U01 ist vollständig bytegleich, nicht nur harmonisch ähnlich.

## Lokale tatsächliche Produktprüfungen

30 ausgewählte Prozessor-Testgruppen: Im ersten Lauf 29 bestanden; die native `ProcessorRevision11Gui`-Pointersequenz scheiterte unter parallel laufenden lokalen Rechenarbeiten auf dem nackten Linux-Xvfb. Anschließend wurde derselbe unveränderte Test sowohl gegen die tatsächlichen 600748d-Produktobjekte als auch gegen 4.1 **ohne parallele Rechenjobs vollständig bestanden**: alle 16 Kanalbereiche, Projektzustand, beide Themes/Skalen, echte verschachtelte Menüs und CUSTOM-Ziehen über mehrere Timerzyklen. Damit sind alle 30 ausgewählten Gruppen einschließlich des gezielten Wiederholungslaufs bestanden. Die ersten Fehlläufe werden nicht als bestandene Läufe umetikettiert. [4.1-Einzellauf](validation/revision11-final-uncontended.log), [600748d-Einzellauf](validation/revision11-600748d-uncontended.log). Der spezielle neue `ProcessorMusicalPainterGui`-Test bestand und lieferte die tatsächlichen 15 GUI-Screenshots. Bestehende Drums-GUI, Tooltips, Transport, Zustand, Notenbesitz, Bass-/Rollenübergaben, Harmoniereaktion, CUSTOM, Morphing, CC und LIVE bestanden. Die Rohresultate werden nicht bereinigt: [linux-processor.xml](validation/linux-processor.xml), [Protokoll](validation/linux-processor.log).

22 zusätzlich ausgewählte Kern-Testgruppen: 21 bestanden; der vollständige alte `Execution`-Test erwartet bei einem kalten Start auf q16,5 noch 36.000 Samples Wartezeit. Die positiv abgenommene 600748d-Engine liefert bereits 0 Samples. Derselbe **unveränderte** Test wurde separat gegen die vollständigen unveränderten 600748d-Header gebaut und scheitert an exakt derselben Prüfung. Keine Produktänderung und keine nachträgliche Umschreibung des erwarteten Ergebnisses. Ein privater, nicht übernommener Diagnoseversuch zeigt weitere veraltete Annahmen zum absoluten Achtel-Takt-Phraseneinstieg und zur kalten Pop-Chase-Rekonstruktion. [Original-Referenzfehler](validation/execution-original-600748d.log), [Diagnose](validation/execution-private-600748d-further-oracles.log), [unveränderte ursprüngliche Testresultate](validation/linux-core.xml).

`ExecutionReleaseBoundary` ist separat bestanden. Die gezielten Tests für Transportsemantik/Wiederanlauf, Rollenwiedereinstieg, Materialübergabe, Bass, CUSTOM-Harmonik und M5/M6, ursprüngliche Harmonie-/Schichtfähigkeiten sowie die neuen natürlichen A01/A02/A03-Verläufe sind bestanden. Die Änderungen werden nicht mit einer pauschalen Behauptung „alle historischen Tests bestanden“ freigegeben.

`MusicalPainterCorrections` prüft die natürlichen Fehlerfälle bei 64/128/256 Samples, gemeinsame physische Note mit unabhängigen logischen Ansprüchen, exakte RISS-Töne/Velocities und Gates, Barry-Pedal/Puls, Neutral-Atempause, Herrmann-Seek und Goldsmith-LF-Goldenstrom. Callback-Allokationswächter und Notenbilanz sind eingeschlossen.

## Sanitizer und Echtzeitsicherheit

Die neuen natürlichen Korrekturtests wurden zusätzlich mit AddressSanitizer und UndefinedBehaviorSanitizer einschließlich Leak-Erkennung (`halt_on_error`) ausgeführt: bestanden, keine Meldung. [Protokoll](validation/sanitizer.log). Dies ist ein gezielter Lauf, keine erneute vollständige historische Sanitizer-Abnahme aller Komponenten.

Kein neues Runtime-Datei-I/O, keine dynamische Katalogprüfung, keine blockierende Synchronisation und kein neuer Heap-Cache. RISS erweitert den vorhandenen festen Active-Anspruch um eine Kennzeichnung. Alle zusätzlichen Durchläufe bleiben durch bestehende feste Kapazitäten begrenzt. Die persönliche Faltansicht wird ausschließlich im GUI-Pfad gespeichert.

Die [Quellprüfung](validation/SOURCE_AUDIT.json) belegt die exakt sechs geänderten bestehenden Source-Dateien, unveränderten Prozessor-/Parameterkern, unverändertes Datenverzeichnis und unveränderte generierte musikalische Header. Es wurden keine OC-spezifischen Zustände übernommen.

## Direkte Performance-Regression

102 musikalische Kontexte, jeweils zweimal und in alternierender Reihenfolge gegen beide tatsächlichen Produktimplementierungen: **408 Acht-Takt-Renderings**. Alle elf Stile plus CUSTOM, statisches und schnelles XY, 64/128 Samples, 44,1/48 kHz, zusätzliche UNRUHE1-Kontrollen. Messung ohne gleichzeitig laufende lokale Builds oder andere Renderjobs. Separate Thread-CPU- und Wanduhrzeit pro Audioblock, keine reine Durchschnitts-CPU-Anzeige.

Die unveränderte Messanwendung ist dieselbe bestehende `ProcessorProbe.cpp`. Der Referenzprozess verwendet die bereits verifizierten vollständigen 600748d-Produktobjekte; nur JUCE/Assets stammen aus der gemeinsamen Bibliothek. Die Link-Map zeigt keine übernommene neuere PluginProcessor-/Editor-/LiveBridge-/DrumEditor-Implementierung. Eingaben, Befehle, Binärprüfsummen, vollständige Spitzen und Verteilungen stehen in [performance](validation/performance).

| Statistik (Median über die 204 einzelnen Kontext-/Wiederholungsstatistiken) | 600748d µs | 4.1 µs |
|---|---:|---:|
| Blockmittel | 7,84 | 7,59 |
| Blockmedian | 4,20 | 4,18 |
| p95 | 9,94 | 9,22 |
| p99 | 42,79 | 40,99 |
| p99,9 | 152,93 | 148,43 |
| jeweiliges Maximum | 1.568,82 | 1.403,56 |

Diese Werte sind **keine gepoolten Perzentile**. Insgesamt gab es 264/220 Thread-CPU-Budgetüberschreitungen und 279/228 Wanduhrüberschreitungen (Referenz/4.1). Das größte einzelne gemessene Thread-CPU-Maximum beträgt 11,13/16,41 ms; solche Ausreißer werden nicht ausgeblendet. Startlasten und vereinzelte hohe Linux-Spitzen bleiben eine Grenze des gemeinsamen virtuellen Testhosts. Aus niedrigeren typischen Werten und Überschreitungszahlen wird keine garantierte Spitzenfreiheit oder neue Performanceoptimierung abgeleitet. Die vier nachgewiesenen Spitzen-/Startkontexte wurden jeweils viermal pro Version erneut ausgeführt (weitere32 Renderings, alternierende Reihenfolge). Die 16,41-ms-Pop-Spitze wiederholte sich nicht: Endstand-Maxima 0,924/1,179/0,327/0,379ms; Referenz0,490/1,574/1,511/0,762ms bei wechselnden musikalischen Positionen. Morricone zeigte ebenfalls wechselnde Einzelspitzen, darunter einmal5,99ms im Endstand. Herrmann blieb in diesen Wiederholungen bei0,98–2,09ms bzw.1,23–1,66ms in der Referenz; Shore-Start bei1,85–2,21ms bzw.1,86–2,26ms. Das belegt keine reproduzierbare neue16-ms-Verarbeitungsstelle, klärt aber auch nicht sämtliche Linux-Ausreißer. Es wird **keine ausschließlich externe Scheduling-Ursache behauptet**, denn auch Thread-CPU-Spitzen sind enthalten. Vollständige unveränderte Werte: [OUTLIER_REPEATS.json](validation/performance/OUTLIER_REPEATS.json). Keine weitere Optimierung oder Änderung musikalischer Entscheidungen wurde daraus abgeleitet. Auch die vollständigen MIDI-/CC-Digests dieser102 Performance-Kontexte wurden zwischen den Wiederholungen geprüft: jede Version ist deterministisch;99/102 Kontexte sind zwischen600748d und4.1 identisch. Die drei Unterschiede liegen ausschließlich in den UNRUHE1-RISS-Stressläufen von Neutral, Barry und Williams; sämtliche normalen statischen/schnellen Performance-Pfade bleiben musikalisch identisch. [Digestnachweis](validation/performance/DETERMINISM.json).

## Windows-Abschlussnachweis

[Windows-Lauf 48408179830](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48408179830) ist vollständig erfolgreich. Ausgecheckter Buildcommit **a2358685bc99749b87483fcc618a48ef18720bfb**, Runtime unverändert seit 1d73f5bd.

- **86/86** gezielte Windows-Funktions-/Regressionstests, 0 Fehler, 0 ausgelassen. Darunter neue natürliche Korrekturtests, tatsächliche kompakte GUI, native alte Menü-/CUSTOM-Prüfung, Transport/Seek/Loop, Ownership, Profile, Mute/Solo, Zustand, CC, Morphing und Export-bezogene Prüfungen. [JUnit](windows/results.xml), [genaues Inventar](windows/tests.json).
- **9/9** echte bidirektionale LIVE-Prüfgruppen mit zwei separaten Plugininstanzen. [Ergebnis](windows/live-results.json).
- **pluginval Strictness 8: SUCCESS**, ohne nicht gemeldete Hintergrundfehler. [Vollständiges Protokoll](windows/pluginval-stdout.txt), [archivierte Originaldateien](windows/pluginval-artifact.zip).
- Vorhandene sieben Paketprüfer-Tests bestanden; tatsächliches ZIP anschließend unter Windows und nach Download nochmals lokal geprüft: Bundle-Struktur, CRC, Windows-x64-PE-Identität und Version4.1 korrekt. Die tatsächlichen VST3-Klassen-IDs im alten 600748d-Windows-Paket und im neuen Paket sind identisch. [Paketprüfung](windows/LOCAL_PACKAGE_CHECK.log), [Identität](windows/IDENTITY.json).

Das vollständige installierbare VST3-Bundle bleibt **byteidentisch zum erfolgreichen CI-Paket** dauerhaft im Repository; es wurde nicht neu gepackt. [Stromscore-v4.1-DEV-a235868-Windows-VST3.zip](windows/Stromscore-v4.1-DEV-a235868-Windows-VST3.zip), 3.617.218 Bytes. SHA256: `880dc22a992bceef50f1105f70e377b36f8e82aa6b1a8059a184423a78e2d59a`.

[RUN.json](windows/RUN.json), [Workflow-Protokoll](windows/workflow.log.gz), [ursprüngliches DEV-Prüfartefakt](windows/dev-validation-artifact.zip) und [PACKAGE.json](windows/PACKAGE.json) sichern den vollständigen Zusammenhang. Ein ablaufender Actions-Link ist nicht die einzige Sicherung. Kein offizielles Release, kein Tag, keine Homepage-Änderung und kein Installations-/Feature-Zwischenbuild.

## Dauerhafter Download nach dem Push verifiziert

Das Paket, der MIDI-A/B-ZIP sowie Entwicklungsbericht, Prüfbericht und Anleitung wurden über unveränderliche öffentliche GitHub-Raw-URLs des Archivcommits c31f4ba45e70a338eca9b778338890471860b85d erneut heruntergeladen. Alle Antworten HTTP200 und vollständig byteidentisch zu den geprüften lokalen Dateien. [Download-Prüfprotokoll](validation/GITHUB_DOWNLOAD_VERIFIED.json). Die nachfolgende Sicherung ergänzt ausschließlich diesen Nachweis und Dokumentation; Source/Data/Version bleiben exakt dem erfolgreichen Windows-Build entsprechend.
