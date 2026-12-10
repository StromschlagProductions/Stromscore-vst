# Startperformance – gesicherter Arbeitsstand

Ausgangsbasis: `11425be`, musikalische Vergleichsreferenz `600748d`.

## Implementierte, noch in Abnahme befindliche Kandidaten

1. `bde48053`: Endgültig ausgeschiedene Motivkandidaten nicht weiter über alle restlichen Noten prüfen. Zulässige Kandidaten durchlaufen unverändert sämtliche Prüfungen.
2. `dc1f8894`: Chase-Einsatzprognosen nur für den tatsächlich rekonstruierbaren Zeitbereich berechnen; keine Prognose eines ohnehin außerhalb liegenden Folgeereignisses. Subtick-Positionen und Swing werden weiterhin berücksichtigt.

Keine musikalischen Regeln, Parameter, GUI, Caches über Abfragegrenzen oder neuen Vorbereitungs-Threads eingeführt.

## Nachweise / weiterer gezielter Kandidat

- S1 und S1+S2: jeweils alle 1.869 Referenz-/Auditfälle, musikalische Zustände und alle 36 vorhandenen SMF-Dateien exakt. Direkter Projektlade-/Transportvergleich: 144/144 exakt. Zeitmessungen: 1.008 Matrixläufe und 640 Bestätigungsläufe, alle 800 geordneten MIDI-/CC-Hashpaare unverändert. Rohdaten vollständig und hashgeprüft komprimiert.
- Direkte historische Messungen abgeschlossen. Kein großer allgemeiner kalter Startkostensprung nach `600748d` nachgewiesen; bereits dort kritische Lasten. Endgültige Auswertung folgt.
- S3 `a331219d`: unveränderte Rangformel erlaubt eine sichere Ranguntergrenze vor teurer Kandidatenprüfung. Pilot: Shore etwa 1,93 → 1,14 ms. Noch vollständige Abnahme erforderlich; siehe VALIDITY.md.
- Der vorläufige S1/S2-Windowslauf 48636030773 wurde nach Aufnahme von S3 beendet. Maßgeblich ist jetzt https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48641734493 auf `a331219d`. Keine Auslieferungsfreigabe vor allen endgültigen Nachweisen.

## Historischer Erstbefund, noch kein kausaler Messnachweis

`PluginProcessor.cpp` ist zwischen `600748d` und `11425be` bytegleich. Die nachfolgenden Runtime-Korrekturen betreffen RISS-Ownership, lokale Gate-/Wiedereinstiegsfehler und die bereits abgenommene begrenzte Passing-Prüfwiederverwendung A2. Die zusätzliche bekannte Schichtrekonstruktion aus `1d73f5bd` greift nicht beim kalten ersten Start ohne bekannte Schichtharmonie. Die alten schweren Chase-Prognosen reichen mindestens bis `bd119bc6` zurück. Historische und aktuelle Startlasten müssen gemessen werden; daraus wird keine vorweggenommene Erklärung des Studio-One-Befunds abgeleitet.

Referenzbuilds, Hauptbranch, offizielles Release und musikalische Goldreferenz werden nicht verändert.
