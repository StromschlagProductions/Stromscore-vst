# Praktisch abgenommene Referenz 121671b

Am 7. Dezember 2026 hat der Anwender den Windows-DEV-Build 121671b nach der zweiten Performance-Optimierung in Studio One ausdrücklich positiv bewertet: musikalisch überzeugend, intuitiv spielbar, im erneuten Praxistest keine hörbaren Aussetzer oder Knackser.

## Dauerhafte Sicherung

- Quellcode: Git-Commit `121671b3e2561b659ac719ea328b9d8736ed6ae7`; vollständige Sicherung einschließlich Prüfbelegen: `305b9ab4ce9e3a8dae571212c92c6f1bbbb4ab0e`.
- [Installationspaket](realtime-phase2/windows/Stromscore-v4.0-DEV-121671b-Windows-VST3.zip), SHA256 `a5d0a681e0ce8cc720272364e7525757d7ce14ad45dcaec4bfcbe932b9c19bdb`.
- [Windows-Prüfnachweis](realtime-phase2/windows/VERIFICATION.json), einschließlich pluginval Strictness 8, Paketprüfung und Tests.
- [Performance-Bericht und Rohmessungen](realtime-phase2/PERFORMANCE_REPORT.md), [musikalische M6-Referenzen](morph-m6/IMPLEMENTATION.md), einschließlich gespeicherter persönlicher Felder und MIDI-A/B-Dateien im selben Verzeichnis.
- Die frühere musikalische Referenz `3c1ced0`, V9 und die Rhythmuscache-Korrektur bleiben erhalten; V11 bleibt ausgeschlossen.

Die Performance-Optimierung ist vorläufig abgeschlossen. Offene Prüfpunkte sind der spätere Test auf dem schwächeren Live-Laptop, die dokumentierte Startlast kleiner Puffer und seltene noch nicht geklärte Linux-Ausreißer. Sie blockieren nach ausdrücklicher Anwenderentscheidung die musikalische Weiterentwicklung nicht. Der Befund ist keine allgemeine Echtzeitgarantie.

M6.2 baut auf dieser Referenz auf; Release 4.0 bleibt unverändert.

## Nur vorgemerkt: ORCHESTRAL COLOURS

Später musikalische Machbarkeit optionaler Tremolo- und Glissando-Rollen anhand vorhandenen Materials untersuchen, etwa für Harfe und andere geeignete Instrumente. Seltene dramaturgische Einsätze, keine mechanische Wiederholung. DRUMS auf Kanal 10 berücksichtigen; Kanäle 11 und 12 sind mögliche zusätzliche Ausgänge, noch keine beschlossene Belegung. Keine Implementierung im M6.2-Auftrag; ebenso kein Vorgriff auf M6.3 oder M7.
