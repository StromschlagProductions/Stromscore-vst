# Startperformance – gesicherter Arbeitsstand

Endgültige Runtime: **a331219d** (S1 + S2 + S3). Keine weiteren Runtime-Änderungen vorgesehen.

## Lokal abgeschlossen

- Jede der drei Fassungen separat: 1869/1869 geordnete MIDI-/CC- und musikalische Zustandsvergleiche, 36/36 tatsächlich vorhandene SMF-Dateien exakt.
- Endfassung direkt gegen aus 11425be aufgebauten tatsächlichen Prozessor: 144/144 Projektlade-/Transport-/Swing-/Subtick-Spuren exakt.
- Direkte historische Messungen mit 600748d, a2358685 vor A2 und 11425be.
- Alle endgültigen Matrix-, Bestätigungs-, Kontroll- und Peak-Replaymessungen abgeschlossen. Kein musikalischer Hashunterschied.
- Rohdaten vollständig, verlustfrei und per SHA-256 verifiziert archiviert; keine entfernten Ausreißer.
- Vollständiger lokaler Bericht: [STARTUP_PERFORMANCE.md](STARTUP_PERFORMANCE.md). Gültigkeit: [VALIDITY.md](VALIDITY.md).

## Windows abgeschlossen

Native Schlussabnahme: [48641734493](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48641734493), a331219d, vollständig erfolgreich.

86/86 gezielte Tests, neun LIVE-Gruppen, pluginval Strictness 8, Paket-/Versions-/x64-Prüfung bestanden. Paket und originale Prüfarchive dauerhaft unter `windows/`, Details in `WINDOWS_RESULT.json` und im Bericht. Der vorläufige S1/S2-Lauf wird nicht als bestandene Schlussabnahme gezählt.

Quellcode bleibt eingefroren. Paket dauerhaft archiviert; direkter GitHub-Download mit HTTP 200 und exakter nativer SHA-256 geprüft (DOWNLOAD_VERIFIED.json). Entwicklungsstopp.

## Verbindliche Grenzen

Die gemeldete starke Studio-One-Regressionsursache ist keinem späteren Commit eindeutig zugeordnet. Startlasten sind bereits in 600748d vorhanden. Verbesserte Medianwerte bedeuten keine universell eingehaltenen Echtzeitbudgets: besonders Shore bei UNRUHE 0 bleibt kritisch; seltene Linux-CPU-Spitzen bleiben ungeklärt. Bericht und Daten weisen dies ausdrücklich aus.

11425be, a2358685, Goldreferenz 600748d, die unabhängige 5.0-Entwicklung und das offizielle Release 4.0 werden nicht verändert. Keine Tags oder Releases.
