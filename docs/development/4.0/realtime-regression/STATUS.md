# Echtzeit-Regressionsuntersuchung – Arbeitsstand

Die musikalische Entwicklung und das organische Spielgefühl von ebc9dac werden gemäß Anwenderbericht positiv bewertet. Wegen schwerer CPU-Spitzen in Studio One Pro8 ist dieser Stand **nicht performance-abgenommen**. M6.2/M7 und andere musikalische Erweiterungen sind gestoppt. Sämtliche Referenzen und Release4.0 bleiben unverändert.

Untersuchung auf `fix/morphing-realtime-regression`, zunächst ohne Produktänderung. Auftrag vollständig unter AUFTRAG.md. Neue öffentliche APVTS-/Host-Steuerung und tatsächliche processBlock-Aufrufe; optimierte historische Builds, gleiche JUCE-/Assetbasis. Die zeitnehmende Messung enthält weder Dateiausgabe noch GUI-Arbeit; Diagnose und MIDI-Hash danach. CPU-Uhr des ausführenden Threads und monotone Wandzeit werden getrennt erfasst. Quantile/Maxima/Budgetüberschreitungen und langsamste musikalische Zustände werden aufbewahrt.

Erste Vergleichsstände M4/03d62ff, M5/c716dd9 und M6/ebc9dac. Unterer Herrmann-/Williams-Bereich, insbesondere X17/Y30–37, hat Vorrang. Noch keine Ursache bestätigt und noch keine Runtime-Korrektur in diesem Zwischenstand.

## Erster Nachweis und abgegrenzter Korrekturversuch

Optimierte tatsächliche Pluginprozessoren: M3/M4 zeigen ebenfalls Budgetüberschreitungen; deshalb keine unbelegte Behauptung, M6 allein habe die Ursache eingeführt. In den ersten M5/M6-Fällen sind sämtliche MIDI-/CC-Digests identisch. Williams zeigt bei hektischer unterer Fahrt in M5/M6 höhere p99.9-Werte als M4; Herrmann reagiert anders. Wiederholungen und breitere Matrix folgen.

M6 erster Herrmann-Spitzenblock:96,3ms Thread-CPU bei rund98,6ms Wandzeit, Budget2,67ms. Aufrufstichproben des tatsächlichen Prozessors zeigen vor allem `nextOnset` → melodische Rollenfenster → wiederholte vollständige `authoredMotif`-Vorprüfung und deren Harmoniezugriffe. Kein Messbeleg für eine CUSTOM-Publikationssperre als Ursache dieser nativen Profilfälle.

Erste begrenzte Optimierung: ausschließlich temporäre Wiederverwendung reiner Abfragen innerhalb **eines** `nextOnset`-Aufrufs. Kein Cache über reale Notenaufnahmen, Dispatches oder Parameteränderungen hinweg; Zustandskopien können den Scratch eines anderen Generators nicht verwenden. Kein neues musikalisches Auswahlverfahren, keine neue Zeitarchitektur oder Wartezeit. Sechs erste tatsächliche Plugin-MIDI-/CC-Digests unverändert. Neue gezielte Prüfung96Stil-/Tonartkontexte bestanden. Erste Spitzen sinken deutlich, bei hektischem Williams bestehen noch einzelne Überschreitungen; keine abschließende Performance-Freigabe. Die genauere Normalisierung rein zeitunabhängiger Einführungsprüfungen wird derzeit separat geprüft.

Geplanter gemeinsamer Windows-Meilenstein enthält einen eingefrorenen ebc9dac-Vergleichsprozessor und den gleichen öffentlichen Steuerungstreiber für Vorher/Nachher. Zahlen des instrumentierten Samplers werden nicht als ungestörte Deadline-Messung verwendet. Windows-GetThreadTimes ist für kurze Einzelblöcke grob quantisiert; Wall-/Zyklusdaten und diese Einschränkung müssen in der Auswertung sichtbar bleiben.
