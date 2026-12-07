# RISS: zurückgenommene Basis-Velocity

Einzige musikalische Änderung: `67 + 38 * r` statt `72 + 48 * r`, bei unverändertem normiertem RISS-Level `r`. Doppelstöße bleiben zehn Velocity-Schritte leiser, zusätzliche hohe Reibungstöne acht Schritte leiser als der jeweilige Hauptstoß. Vorhandene rollenbezogene Velocity-Verarbeitung bleibt erhalten.

Gezielter Test `RissVelocity` rendert die tatsächliche Generatorausgabe, isoliert über die vorhandene Flächen-Solo-Funktion mit gehaltener Fläche. CC-Ausdruck ist aktiv, sodass keine zusätzliche Gain-Skalierung die untersuchten MIDI-Velocities verändert. Gemessene Anschlagsgruppen über 40 Viertel bei 48 kHz/120 BPM:

| UNRUHE | Basis-Velocity | RISS-Anschlagsgruppen |
|---|---:|---:|
| 75 % | kein RISS | 0 |
| 80 % | 67 | 2 |
| 82 % | 70 | 2 |
| 90 % | 85 | 8 |
| 95 % | 95 | 28 |
| 100 % | 105 | 32 |

Die diskreten Zwischenwerte enthalten die bestehende Float-/Integer-Konvertierung. Der Test prüft die tatsächlichen MIDI-Werte, Halbtonpaare und relativen Abstufungen. Keine Änderungen an Tonwahl, Einsatzplanung, Dauer, Routing oder Häufigkeit; kein eigener Windows-Build.

Der zusätzlich gestartete alte, nicht zum gezielten DEV-Prüfumfang gehörende `Engine`-Sammeltest erreicht seine RISS-Prüfung nicht: Er scheitert zuvor an einer historischen CC-Wertebereichsannahme (Tests/EngineTests.cpp:601). Diese fachfremde Erwartung wurde nicht geändert. Der eigenständige RISS-Test vermeidet, diesen Abbruch als erfolgreiche RISS-Prüfung auszugeben.
