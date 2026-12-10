# Startperformance – gesicherter Arbeitsstand

Ausgangsbasis: `11425be`, musikalische Vergleichsreferenz `600748d`.

## Implementierte, noch in Abnahme befindliche Kandidaten

1. `bde48053`: Endgültig ausgeschiedene Motivkandidaten nicht weiter über alle restlichen Noten prüfen. Zulässige Kandidaten durchlaufen unverändert sämtliche Prüfungen.
2. `dc1f8894`: Chase-Einsatzprognosen nur für den tatsächlich rekonstruierbaren Zeitbereich berechnen; keine Prognose eines ohnehin außerhalb liegenden Folgeereignisses. Subtick-Positionen und Swing werden weiterhin berücksichtigt.

Keine musikalischen Regeln, Parameter, GUI, Caches über Abfragegrenzen oder neuen Vorbereitungs-Threads eingeführt.

## Laufende Nachweise

- Beide Kandidaten separat gegen die vorhandenen 1.649 Referenzverläufe und 220 Auditverläufe, einschließlich musikalischer Zustände und 36 vorhandener SMF-Dateien. Maßgeblich sind die abschließenden SUMMARY-Dateien, nicht Zwischenzähler.
- Uninstrumentierte direkte Prozessorvergleiche mit `600748d`, dem späteren 4.1-Stand vor A2 und `11425be` werden vorbereitet.
- Windows-DEV-Workflow: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48636030773 – noch keine Auslieferungsfreigabe.

## Historischer Erstbefund, noch kein kausaler Messnachweis

`PluginProcessor.cpp` ist zwischen `600748d` und `11425be` bytegleich. Die nachfolgenden Runtime-Korrekturen betreffen RISS-Ownership, lokale Gate-/Wiedereinstiegsfehler und die bereits abgenommene begrenzte Passing-Prüfwiederverwendung A2. Die zusätzliche bekannte Schichtrekonstruktion aus `1d73f5bd` greift nicht beim kalten ersten Start ohne bekannte Schichtharmonie. Die alten schweren Chase-Prognosen reichen mindestens bis `bd119bc6` zurück. Historische und aktuelle Startlasten müssen gemessen werden; daraus wird keine vorweggenommene Erklärung des Studio-One-Befunds abgeleitet.

Referenzbuilds, Hauptbranch, offizielles Release und musikalische Goldreferenz werden nicht verändert.
