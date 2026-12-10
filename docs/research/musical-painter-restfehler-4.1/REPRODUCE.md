# Nachvollziehbarkeit und Grenzen der Diagnose

Alle neuen Dateien liegen ausschließlich unter `docs/research/musical-painter-restfehler-4.1/`. Produktcode, vorhandene Tests und Builddateien wurden nicht geändert. Die folgenden Compileraufrufe bauen eigenständige Konsolenproben aus privaten Headerkopien, **kein Plugin**.

## Vorhandene Ausgangsdaten

- [271 verbleibende Gate-Vorkommen](../../development/4.1/musical-painter/REMAINING_NULL_GATES.json).
- [1.649 ursprüngliche Eingaben](../../development/4.1/musical-painter/CASES.json) und [tatsächliche finale Prozessoraufnahmen](../../development/4.1/musical-painter/validation/final/recordings).
- Frühere [U01-/A03-Ursachenversuche](../../development/4.1/musical-painter/validation/a03-experiment/RESULTS.json).
- Ursprüngliche [ExecutionTests](../../../Tests/ExecutionTests.cpp), unverändert.

## Gate-Ursachen

1. `python3 docs/research/musical-painter-restfehler-4.1/tools/trace_cases.py`
2. `python3 docs/research/musical-painter-restfehler-4.1/tools/trace_host_rates.py`
3. `python3 docs/research/musical-painter-restfehler-4.1/tools/classify.py`

Schritt1 verwendet die vorhandene feste48-kHz-CoreTrace-Struktur als erweiterte Basis. Sie bildet200 der202 Fälle korrekt ab. Schritt2 vervollständigt ausdrücklich die zwei44,1-kHz-Fälle und prüft dann sämtliche202 geordneten Notenströme. Erst dieses vollständige Ergebnis wird als Paritätsnachweis verwendet. Die beiden eigenständigen Proben und ihre Binärprüfsummen sind separat dokumentiert; die Stackauflösung verwendet für jeden Fall genau die passende Binärdatei.

`TraceProbe.cpp` und `HostRateProbe.cpp` übernehmen die realen Zeit-/Positionsverläufe, Parameter und Stop-/Seek-Abschnitte der betroffenen vorhandenen Aufnahmen. Nicht unterstützte individuelle Parameter werden nicht stillschweigend ignoriert, sondern lösen einen Diagnosefehler aus. Drums gehören nicht zum untersuchten `Generator` und werden bei der tatsächlichen Notenparität ausdrücklich über ihren vorhandenen Kanal10 ausgeschlossen. Die beiden betroffenen Drum-Kontrollfälle besitzen ansonsten identische geordnete musikalische Notenströme. 5.0-spezifisches `extraNoise` ist in der ursprünglichen4.x-Runtime ohne Wirkung.

Die Header werden mit `git show a235868:Source/...` unverändert in `/workspace/work/null-gates-diagnostics/Source` materialisiert. [DIAGNOSTIC_ONLY.patch](tools/DIAGNOSTIC_ONLY.patch) fügt ausschließlich lesende Protokollierung hinzu. Keine musikalischen Auswahl-, Zeit-, Zulassungs- oder Freigabebedingungen werden verändert. Es werden nur die bereits bekannten Ziel-Samples geloggt. Die Diagnose muss nicht echtzeitfähig sein; ihre CPU-Zeiten werden nicht als Plugin-Performance ausgegeben.

[BUILD.json](evidence/BUILD.json) und [HOST_BUILD.json](evidence/HOST_BUILD.json) enthalten Compilerbefehle und Binär-/Headerprüfsummen. [REPRODUCTION.json](evidence/REPRODUCTION.json) benennt alle ursprünglichen Eingaben und prüft zuerst Multimenge, danach vollständige Reihenfolge der Noten. Controller-Parität wird damit nicht neu behauptet; hierfür bleiben die bereits vorhandenen vollständigen Prozessor-MIDI-/CC-Aufnahmen maßgeblich. Jeder Trace-CSV enthält zusätzlich die tatsächliche logische Ausgangskennung. [SYMBOLS.json](evidence/SYMBOLS.json) löst die durch `backtrace` ermittelten Stellen mit `addr2line` gegen die richtige Probe auf.

Die drei Text-/Stackinstrumentierungen verschieben einige private Headerzeilennummern um wenige Zeilen. Die vollständigen Funktionsnamen, die private Instrumentierungsdiff und die eingefrorenen Originalquellen erlauben die eindeutige Rückführung. Eine Zeilennummer im privaten Trace ist nicht ungeprüft dieselbe Zeilennummer im Original.

## Testerwartungen

4. `python3 docs/research/musical-painter-restfehler-4.1/tools/test_oracles.py`
5. `python3 docs/research/musical-painter-restfehler-4.1/tools/warm_contexts.py`
6. `python3 docs/research/musical-painter-restfehler-4.1/tools/summarize.py`

Die ursprünglichen betreffenden Testabschnitte werden als `OracleProbe.cpp` kopiert; nur ihre fraglichen Vergleichsstellen liefern Beobachtungen statt sofort abzubrechen. Ein privater Test-Friend liest den tatsächlichen Zeitursprung. `ContextProbe.cpp` ergänzt Kontrollen mit zuvor initialisiertem Ursprung. Die eigentlichen Laufzeitanweisungen bleiben unverändert. Es werden dieselben ursprünglichen synthetischen Test-Settings verwendet, keine neuen öffentlichen Parameter oder Produktregeln.

Die Proben laufen jeweils getrennt gegen600748d und a235868. [ORACLE_BUILD.json](evidence/ORACLE_BUILD.json) und [CONTEXT_BUILD.json](evidence/CONTEXT_BUILD.json) sichern die Befehle und Prüfsummen. Die vollständigen Kontextbeobachtungen beider Stände sind byteidentisch. Die vorhandenen Repository-Tests bleiben unverändert und werden nicht nachträglich als bestanden umetikettiert.

## Maschinenlesbare Auswertung

- [FINDINGS.json](FINDINGS.json): jeder der271 Fälle mit musikalischem Kontext, geplanter Restdauer, tatsächlichem Beginn/Ende, beiden Aufrufpfaden, Herkunftsrolle und Lösungsvorschlags-ID.
- [FINDINGS.csv](FINDINGS.csv): kompakte271-Zeilen-Tabelle.
- [SUMMARY.json](SUMMARY.json): Ursachen-/Profilzählung, Timingdeskription und Grenzen.
- [TEST_ORACLES.json](TEST_ORACLES.json): sämtliche Testgruppen-/Kontrollzahlen.
- [SOLUTION_OPTIONS.json](SOLUTION_OPTIONS.json): konkrete Vorschläge, Nutzen, Risiken und zwingende Abnahmekriterien, ausdrücklich keine Implementierung.

Die jeweils nächste Note wird anhand des realen MIDI-Kanals bestimmt. Bei gemeinsamem Routing ist das kein alleiniger Nachweis einer bestimmten Rolle. Fehlt im restlichen Aufnahmefenster ein nächster Anschlag, wird der Fall als zeitlich abgeschnitten gekennzeichnet. Die Harmonie-Snapshots tragen ihren eigenen Sample-Zeitpunkt; nur `exact_at_zero_sample=true` behauptet einen Snapshot direkt am Gate.
