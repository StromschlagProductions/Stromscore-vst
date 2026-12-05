# Prüfstand

Lokale Implementierung `886e511`, 5. Dezember 2026:

- 3/3 gezielte Transporttests bestanden (`local-unit.*`).
- 7/7 Engine-Regressionen bestanden (erste sieben Fälle in `local-related-first.*`). Die sechs anschließenden Prozessorstarts dieses Laufs überlappten versehentlich den erneuten Link des Executables und wurden als BAD_COMMAND/permission denied **nicht ausgeführt**. Dies war kein musikalischer Testerfolg und wird nicht als solcher gezählt.
- Nach vollständig beendetem Link: alle 6/6 betroffenen Prozessorprüfungen bestanden (`local-processor.*`). Darunter tatsächliche Live-/Exportvergleiche aller Stile und die neuen Transport-/CUSTOM-/JAM-Fälle.
- Echte Tooltip-GUI-Prüfung bestanden: beide Themes, sofortiges Ausblenden, XY und Dialoge, erhaltene Texte, globale Instanzen, Projektunabhängigkeit und Speicherung einschließlich Lesen durch einen neuen Prozess (`local-tooltip-gui.log`). Der zuvor fehlgeschlagene Linux-Speichertest führte zur expliziten Auswertung von XDG_CONFIG_HOME; die Fehlerprüfung wurde nicht abgeschwächt.
- 9/9 echte bidirektionale LIVE-Prüfgruppen bestanden (`live-local.json`).
- 32/32 ununterbrochene Noten-/CC-Vergleichsfenster stimmen mit der Referenz nach den beiden akzeptierten Fehlerkorrekturen überein (`measurements.json`). `engine-before.csv` stammt aus `ded32cc`, `engine-after.csv` aus dem implementierten Transportpfad. Fallnamen und Diagnosewerkzeug sind beigefügt; Slots sind nullbasiert, Zeiten 960-PPQ-Ticks.

Die abschließende Windows-DEV-Abnahme mit 44 CTests, LIVE, Paketprüfung und pluginval Strictness 8 folgt im vorhandenen Workflow. Noch kein neues geprüftes Installationspaket zugesichert. Kein vollständiger neuer Linux-/Sanitizer-Zyklus.

## Erste Windows-Abnahme und gezielte Nachkorrektur

Der erste Windows-Lauf `47503307984` auf `c68922b` bestand 42/44 CTests. Neue Transport- und Tooltip-Prüfungen, 9/9 LIVE-Gruppen und pluginval Strictness 8 bestanden. Zwei echte Seek-Regressionen wurden erkannt; deshalb **keine Freigabe dieses Artefakts**. Vollständige CTest-Daten und Laufmetadaten: [windows-first-attempt](windows-first-attempt/RESULT.md).

Beide Befunde wurden lokal reproduziert, anschließend mit unveränderten Tests korrigiert:

- Ein bekannter Seek darf keine erst künftig beginnende Basssequenz und keinen alten Bass-Übergangsüberhang übernehmen. Deren vorhandene Rücksetzregeln gelten wieder nur für echte Positionsrekonstruktion. Fortsetzen behält den gültigen Bassplan.
- Ein Seek bewertet die Ereignisdichte am Ziel neu. Die alte Voll-Dichte-Fortsetzungsfrist und die gespeicherte Entscheidung dürfen nicht über den Sprung hinweg wirken. Beim bloßen Fortsetzen bleiben vollständige gültige Figuren erhalten.

Danach lokal **2/2** `BassTransitions`/`CompositionDensity` und **3/3** Transporttests bestanden (`local-seek-after.*`, `local-core-after-seek.*`). Tests wurden nicht abgeschwächt. Zusätzlich sind Häkchen/Rahmen der Hilfecheckbox ausdrücklich an Akzent-/Dim-Farbe des jeweiligen Themes gebunden. Der gemeinsame Windows-Lauf wird mit diesen gezielten Korrekturen wiederholt; bis zu seinem Abschluss keine Windows-Freigabe.

## Abschließende Windows-Freigabe

**Bestanden auf `33f387c`**, [Run 47505417047](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47505417047). **44/44 CTests**, keine ausgelassenen Tests, **9/9 echte LIVE-Gruppen**, **pluginval Strictness 8 SUCCESS**, **7/7 Paketprüfer-Tests**. Die beiden zuvor fehlgeschlagenen Prüfungen bestehen unverändert; auch die neuen Transport- und Tooltip-GUI-Tests bestehen. Vollständige Ergebnisdateien, Quellbaumbezug und pluginval-Protokolle: [windows/VERIFICATION.json](windows/VERIFICATION.json).

Das tatsächlich heruntergeladene Installations-ZIP wurde unabhängig vom CI-Status geprüft: veröffentlichte SHA-256 stimmt, ZIP-CRC und direkte Bundle-Struktur gültig, Windows AMD64, VST3-Version 4.0. [Geprüfter Windows-DEV-Download](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47505417047/artifacts/15927022267). Paket: `Stromscore-v4.0-DEV-33f387c-Windows-VST3.zip`.

Die abschließende Sicherung ergänzt ausschließlich Dokumentation und Nachweise. Source-/data-Bäume entsprechen dem Windows-Build. Kein Release, kein Tag, kein neuer vollständiger Linux-/Sanitizer-Zyklus. Entwicklungsstopp zur praktischen Studio-One-Hörabnahme.
