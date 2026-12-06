# Abschließend geprüfter gemeinsamer M6-DEV-Build

Buildcommit **ebc9dac1716dbd650b86cc8602459f7a4327a4a3**, Windows-Lauf **47667127639**, Gesamtergebnis **success**.

- 67/67 ausgewählte native Windows-Tests, keine Fehler/Skips (results.xml und tests.json).
- 9/9 echte LIVE-Verbindungsgruppen (live-results.json).
- pluginval Strictness8: SUCCESS (vollständige ausgegebene Protokolle unter pluginval/).
- 7/7 Paketprüfer-Tests; unabhängige erneute Prüfung des heruntergeladenen Installers: SHA256, ZIP-CRC, erlaubte Pfade/Struktur, AMD64, Version4.0.
- Source-/Datenbaumzuordnung zu CI-Commit bestätigt; sämtliche musikalischen Katalogdaten sind gegenüber M5 unverändert. Nachfolgende Dokumentationscommits ändern keine Produkt-/Prüfprogramme.
- Kein Release/Tag; keine Linux-/Sanitizer-Abnahme gestartet.

[GitHub-Artefakt herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47667127639/artifacts/15996415273).

[Dauerhaft archiviertes identisches Installations-ZIP](Stromscore-v4.0-DEV-ebc9dac-Windows-VST3.zip). SHA256: `482b26fa93baffc3fb1753b05c2ae1aadc8dc457cb5422aecee247ca0e9d7fc6`.

[Höranleitung](../HOERANLEITUNG.txt), [Hörpaket mit Feldern/MIDI](../M6_LISTENING.zip), [Gesamtbericht](../../MUSICAL_MORPHING_M6.md). Die musikalische Hörabnahme ist noch offen; dieser Build gilt nicht als musikalisch abgenommen. Entwicklungsstopp.

Reproduktion der unabhängigen Kontrolle: `python3 docs/development/4.0/morph-m6/verify_windows.py 47667127639 15996415273 ARTEFAKTVERZEICHNIS ebc9dac`. Erwartet checks.zip, pluginval.zip und package.zip aus dem genannten Lauf; keine Produktänderungen zwischen CI-Commit und aktuellem Stand.
