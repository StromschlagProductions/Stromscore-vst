# Isolierte Korrektur des Barry-Rhythmuscaches

5. Dezember 2026. Grundlage ff59b65 / V9. V11 bleibt nicht übernommen.

Der Auswahlschlüssel in `Generator::authoredRhythm()` enthält nun zusätzlich die drei tatsächlich an `barry::chooseRhythm()` übergebenen XYZ-Werte. Bei einer reinen Änderung dieser Werte wird die Auswahl neu geprüft, einschließlich des Übergangs zu/von „keine passende Studie“.

Die Änderung setzt weder `sceneTime` noch `wendungTime`, Figurenordinal, Harmonie, Motivgedächtnis oder Quelleninhalt zurück. Eine unverändert ausgewählte Quelle behält ihren Ausgangspunkt und damit sämtliche Einsätze. Eine neue Quelle verwendet weiterhin die bestehenden szenen-/harmoniebezogenen Phasen; keine erzwungene Wiedergabe ihrer ersten Note. Manuelle Spielweisen und die bestehenden Eignungsprüfungen bleiben unangetastet.

Der Fix macht die ursprüngliche Auswahlberechnung aktuell. Er führt keine allgemeine neue Wechselraster-Semantik ein: Der aktuelle Verbraucher prüft seine Auswahl mit den ihm übergebenen Einstellungen; die spätere Machbarkeitsstudie zur Feldreaktion bleibt davon getrennt.

Gezielte Tests: `BarryRhythmCacheTests` prüft alle Achsen getrennt, sämtliche 4/4-Quellen, nullfähige Auswahl, zwölf Tonarten, unveränderte Zeitursprünge/Identität und Allokationsfreiheit. `BarryLowerFieldTests` prüft die tatsächliche Ausgabe mit Feldbewegungen, zwölf Tonarten, Hold, Bass-Mute, Loop/Seek, Determinismus und unterschiedlichen Blockgrößen. `BarryVocabularyTests` prüft die vorhandenen 20 Motiv- und 16 Rhythmusquellen. Die direkte Vorher/Nachher-MIDI-Auswertung und ihre Ergebnisse werden im anschließenden Machbarkeitsbericht festgehalten.

Keine anderen Runtime-Änderungen in diesem Korrekturcommit. Keine GUI, kein neues Material, kein Push oder Plugin-Testbuild, Release unverändert.
