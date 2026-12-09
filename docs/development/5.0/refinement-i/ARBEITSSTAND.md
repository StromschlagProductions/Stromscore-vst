# Musical Refinement I – gesicherter Abschlussstand

9. Dezember 2026. Branch `develop/musical-refinement-5.0`. Runtime und integrierter Windows-Build: **58791c68c5ddad4661fc274915a7a9c880f9697b**. Grundlage: Runtime 97f5f0f, Audit 525a8d2. Nachfolgende Sicherungscommits enthalten Dokumentation und Nachweise, keine weitere Runtime.

A01/A02 und alle 44 A03-Ursachenfälle korrigiert; B02 an die bestehende Ausdrucksplanung angebunden; B01 um tatsächliche Handbewertung ergänzt; D01 einschließlich offener Ensemble-/Einzelspielerentscheidung dokumentiert; F02 korrigiert. Keine neuen Vokabeln, Profile, Instrumentengruppen oder GUI-Funktionen.

Abgeschlossen: Replay sämtlicher 393 Prozessorverläufe, vollständiger MIDI-/CC-Vergleich, 408 gepaarte Performance-Läufe, gezielte lokale Prozessorprüfungen, Kernprüfung mit ASan/UBSan, Windows 92/92 Funktionstestgruppen, neun echte LIVE-Prüfgruppen, pluginval Strictness 8, Paketprüfung. Ein gemeinsames endgültiges Windows-Paket; keine ausgelieferten Zwischenbuilds.

Ergebnisse und Grenzen: [IMPLEMENTATION.md](IMPLEMENTATION.md). Installation, Hörwege und A/B-Dateien: [HOERTEST.md](HOERTEST.md). Die akustische Abnahme erfolgt anschließend mit den tatsächlichen Instrumenten in Studio One.

## Historische Zwischenstände ausdrücklich unterscheiden

- `validation/production/`, `INTEGRITY.json` und `local-targeted.*`: Messungen des Zwischenstands 28e31e3, keine Endabnahme.
- Der erste interne Windows-Lauf 48349405634 wurde abgebrochen, nachdem der vollständige Vergleich drei zu weit reichende Umordnungen sichtbar gemacht hatte. Sie wurden vor Auslieferung in 58791c6 eingegrenzt. Der Abbruch bleibt dokumentiert.
- `validation/production-final/`, `INTEGRITY_FINAL.json`, `local-final.*`, `SANITIZER_FINAL.log`, `performance/` und Windows-Lauf **48352476777** betreffen den Endstand 58791c6.
- Die frühe reine RISS-Umordnung wurde verworfen und durch eindeutigen Anspruchsbesitz ersetzt. Ihre fehlgeschlagene Kontrolle bleibt als Entwicklungshistorie erhalten.

Entwicklungsstopp nach Sicherung dieses Pakets. C01–C03, automatische Sample-Swells, neue Satzbindungen und weitere Erweiterungen sind nicht begonnen. Research-Referenz, unabhängige 4.x-Linie und offizielles Release unverändert.

## Gesicherter GUI-Nachtrag

Auf ausdrücklichen Folgeauftrag: GUI-Source **21b7f82**, ohne Änderung der musikalischen Runtime von 58791c6. AUTO-Kopftexte entfernt, VERFÜGBAR, echte Artikulationsprofilauswahl und persönliche lokale Profilbibliothek. Sechs lokale Prüfgruppen und die visuelle Kontrolle beider Themes bestanden. Windows-Lauf 48370129512: 26/26, LIVE 9/9, pluginval 8 und Paketprüfung erfolgreich. [Bericht und neuer Download](gui-followup/README.md). Der ursprüngliche Refinement-I-Build 58791c6 bleibt separat und unverändert erhalten.
