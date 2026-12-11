# Veröffentlichung 4.1 blockiert

Geprüfter Release-Kandidat auf main: **55d70172b863e215db9964ba5f5f5c0aab53a4fb**. Produktcode, data, VERSION und Produkt-CMake sind bytegleich zu a331219d. Kein Release v4.1 veröffentlicht; keine Prüfungen übergangen.

## Abgeschlossene Vorbereitung

Release-Dokumentation und README aktualisiert. Sieben reguläre Windows-Screenshots mit Versionsanzeige 4.1 erzeugt; helle und dunkle Hauptansicht visuell geprüft. Vorgeprüfte Execution-Testkorrekturen übernommen. Ergänzende, lokal nachgewiesene Pedal-Fixture-/Linux-Desktop-Testpflege dokumentiert; keine Produktänderungen.

## Reguläre Schlussabnahme

- Windows: [48729480541](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48729480541) fehlgeschlagen: **137/149 bestanden**, zwölf Fehler. Betroffen: WilliamsMotifs, ChordDefinitions, HarmonyImport, HarmonyCatalog, HarmonyDataValidation, ChordDisposition, RhythmPlan, Barry, HarmonicProfiles, Engine, VoiceLeading, WendungTransitions.
- Linux: [48729480510](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48729480510). Beide vollständigen Prozessorläufe Release und ASan/UBSan erfolgreich; der instrumentierte Kern erfolgreich gebaut. Sanitizer-Shards 2 und 3 sind fehlgeschlagen; weitere Shards waren beim gesicherten Status noch aktiv. Daher ist die Gesamt-Abnahme nicht erfolgreich.
- Shard 2 meldet unter anderem ChordDefinitionRegression, HarmonyCatalog, PopMemoryRegression, RhythmComparison, TransitionComparison, PhraseComparison und StyleArchitectureRegression. Verbatim-Ausgaben liegen daneben.

## Fachliche Einordnung noch offen

Ein Teil der Fehler weist auf veraltete Bestandsannahmen hin (beispielsweise Katalogumfang 602 gegenüber erwartet 575). Andere Fehler betreffen historische musikalische Vergleichsspuren: entfallene Anschläge, abweichende Auswahl, MIDI- oder Koordinationsunterschiede. Diese sind **noch nicht** als veraltete Tests oder tatsächliche Programmfehler klassifiziert. Sie dürfen nicht pauschal durch neue Erwartungen, größere Toleranzen oder Testausschlüsse beseitigt werden.

Die gezielte DEV-Abnahme (86 Windows-Tests plus vorhandene musikalische Referenzvergleiche) war erfolgreich, ist aber keine vollständige reguläre Release-Abnahme. Die hier neu sichtbar gewordenen Fehler gehören nicht zu den zuvor fünf geprüften Execution-Testerwartungen.

Eine zusätzliche fachliche Testbestandsprüfung ist vor Veröffentlichung erforderlich. Keine weiteren Produktänderungen oder ungeprüften Testkorrekturen vorgenommen. Homepage und Gesamtbundle wurden nicht bearbeitet. Der Release-Workflow hat die Veröffentlichung wegen der fehlgeschlagenen Prüfungen blockiert.
