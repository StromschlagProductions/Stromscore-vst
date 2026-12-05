# Prüfstand

Lokale Implementierung `886e511`, 5. Dezember 2026:

- 3/3 gezielte Transporttests bestanden (`local-unit.*`).
- 7/7 Engine-Regressionen bestanden (erste sieben Fälle in `local-related-first.*`). Die sechs anschließenden Prozessorstarts dieses Laufs überlappten versehentlich den erneuten Link des Executables und wurden als BAD_COMMAND/permission denied **nicht ausgeführt**. Dies war kein musikalischer Testerfolg und wird nicht als solcher gezählt.
- Nach vollständig beendetem Link: alle 6/6 betroffenen Prozessorprüfungen bestanden (`local-processor.*`). Darunter tatsächliche Live-/Exportvergleiche aller Stile und die neuen Transport-/CUSTOM-/JAM-Fälle.
- Echte Tooltip-GUI-Prüfung bestanden: beide Themes, sofortiges Ausblenden, XY und Dialoge, erhaltene Texte, globale Instanzen, Projektunabhängigkeit und Speicherung einschließlich Lesen durch einen neuen Prozess (`local-tooltip-gui.log`). Der zuvor fehlgeschlagene Linux-Speichertest führte zur expliziten Auswertung von XDG_CONFIG_HOME; die Fehlerprüfung wurde nicht abgeschwächt.
- 9/9 echte bidirektionale LIVE-Prüfgruppen bestanden (`live-local.json`).
- 32/32 ununterbrochene Noten-/CC-Vergleichsfenster stimmen mit der Referenz nach den beiden akzeptierten Fehlerkorrekturen überein (`measurements.json`). `engine-before.csv` stammt aus `ded32cc`, `engine-after.csv` aus dem implementierten Transportpfad. Fallnamen und Diagnosewerkzeug sind beigefügt; Slots sind nullbasiert, Zeiten 960-PPQ-Ticks.

Die abschließende Windows-DEV-Abnahme mit 44 CTests, LIVE, Paketprüfung und pluginval Strictness 8 folgt im vorhandenen Workflow. Noch kein neues geprüftes Installationspaket zugesichert. Kein vollständiger neuer Linux-/Sanitizer-Zyklus.
