# Echtzeit-Regression – gesicherter Stand

Laufzeitkorrektur und Vergleichstreiber sind auf **71d9673** eingefroren. Nachfolgende Commits sichern ausschließlich Messdaten und Dokumentation. Vollständiger aktueller Befund: [PERFORMANCE_REPORT.md](PERFORMANCE_REPORT.md); lesbare Tabellen: [MEASUREMENTS.md](MEASUREMENTS.md).

384 tatsächliche gepaarte Pluginfälle ohne MIDI-/CC-Abweichung, zusätzlich1.215 exakte Generatorreferenzen. Erhebliche redundante Motivvorprüfungen beseitigt; verbleibende kleine-Puffer-/Startspitzen ausdrücklich offen. Windows-Workflow47697338414 erfolgreich abgeschlossen:68/68 native Tests, neun LIVE-Gruppen, sieben Paketprüfer-Tests, pluginval Strictness8, heruntergeladenes ZIP zusätzlich geprüft. [Download und Anleitung](windows/README.md), [Prüfnachweis](windows/VERIFICATION.json). Praktische Studio-One-Performance-Abnahme steht aus. Implementierung gestoppt. M6.2/M7 gestoppt, keine musikalischen Erweiterungen. Release4.0 und Referenzstände unverändert.

## Nachtrag 7. Dezember 2026

71d9673 wurde in Studio One Pro8 bei64Samples/Dropout-SchutzNiedrig praktisch sehr positiv bewertet: keine erneuten massiven Spitzen, keine aufgefallenen Knackser/Wiedergabeunterbrechungen. Weitere Leistungsreserven werden in [Performance-Phase2](../realtime-phase2/PERFORMANCE_REPORT.md) untersucht. Die ursprünglichen Messungen bleiben unverändert erhalten.
