# Auftrag 02 – reproduzierbare Untersuchungsdaten

Referenz: `5a17f8f`, Produktquellbaum unverändert. Untersuchung vom 01.12.2026.
Der vollständige deutschsprachige Befund steht in [Untersuchung und Konzept](../INVESTIGATION_02.md).

## Wiederholung

Vom Repository-Hauptverzeichnis, Python 3 und C++17-Compiler erforderlich:

```sh
python3 scripts/audit_identity_v4.py
python3 scripts/summarize_identity_v4.py
```

Nur die kleineren MIDI-/Übergangsläufe erneut ausführen: erster Aufruf mit `--traces-only`.
Der zweite Aufruf erzeugt das dichte Auswahlsampling selbst; `--selection-csv DATEI` erlaubt Wiederverwendung einer vollständigen Rohmessung.
Keine JUCE-/Plugin-Builds, keine Änderung produktiver Header. Beobachtung ausschließlich in temporären Kopien; unveränderte produktive Header liefern die Vergleichs-Ereignisströme.

## Dateien und Messgrenzen

- `PROVENANCE.json`: Produktquellbaum, Einstellungen, Beobachter und temporäre Diagnoseeinfügungen. 32 exakte geordnete Ereignisvergleiche und Prüfsummenvergleiche zwischen beobachtetem und unverändertem Generator.
- `VARIATION_MATRIX.json`: 384 Läufe, jeweils 128 Takte; acht Stile × 16 Variationen × 10/50/100 % Abwechslung. XYZ 0,45/0,65/0,45, D, 4/4, 100 BPM, 48 kHz, Block 1920, unbegrenzt ohne Aufbau/Fahrt, Hauptmelodie und beide Motivfunktionen aktiv, Auto/Follow, Standardregister. Die Hashes umfassen den geordneten MIDI-Strom während der Wiedergabe einschließlich Kanal und Controllerart, nicht den abschließenden Stop. Keine Aussage über kollisionsfreie musikalische Identität.
- `VARIATION_SUMMARY.json`: Wendungs-ID-Mengen, Überschneidungen und Wechsel. **IDs sind keine Zählung garantiert verschiedener musikalischer Ideen.** `patterns` in der Rohmatrix sind gespeicherte Begleitpräferenzen einer Vorlage, nicht die tatsächlich ausgeführte Spielweise. `sequence_ids` sind belegte Planreferenzen, nicht der Nachweis jedes einzelnen Einsatzes.
- `MIDI_PAIR_COMPARISON.json`: 32 zusätzliche Läufe à 32 Takte; Variation 1 gegen 2 für jeden Stil bei 10/100 %. Verglichen werden tatsächliche Tonhöhen, Anfangs- und Endzeiten; Velocity/CC werden dafür getrennt ausgeblendet. Nicht aus der Notenzahl auf musikalische Qualität schließen.
- `LIVE_VARIATION_SWITCH.json`: acht zusätzliche 64-Takt-Läufe mit Wechseln 1↔2 alle acht Takte. Tatsächlich weiterbestehende Motividentitäten und Harmoniereferenzen; für jeden Lauf exakter Vergleich gegen den unveränderten Generator. Nur diese Teiluntersuchung wiederholen: `python3 scripts/audit_identity_v4.py --switches-only`.
- `SELECTION_SUMMARY.json`: tatsächliche `Generator::candidates/pick`-Funktionen, 125 XYZ-Punkte einschließlich aller Ecken, drei Abwechslungswerte, 16 Variationen, 16 zeitliche Salts: 48.000 Zeilen und 768.000 Auswahlentscheidungen. Kandidatenzahlen pro Rasterpunkt und ausgewählte IDs je Variation. Keine vollständige Prüfung aller kontinuierlichen Koordinaten, aller Salts oder nachgeschalteter Instrumenten-/Rollenfreigaben.
- `DARK_SYNTH_PATH_1/2/3.csv`: je 64 Takte, reale Notenereignisse und gespeicherte Planentscheidungen; jeweiliger Verlauf steht in `tools/diagnostics/identity_audit.cpp`. Zeitursprung 0; Taktnummern in den Auswertungen ebenfalls 0-basiert.
- Gleichnamige `.mid`: dieselben tatsächlichen Ereignisse einschließlich Stop-Freigaben, 960 PPQ, 100 BPM, Standardkanäle 1–9. Keine künstlich ergänzten musikalischen Töne. Bei diesen Einstellungen sind 30 Samples genau ein Tick. Die Dateien dienen der Untersuchung vorhandener Übergänge, nicht als Hörbeispiele bereits implementierter Verbesserungen.
- `TEXTURE_SUMMARY.json`: Ursachenproben, Bassbesetzungen und tatsächliche Notendauern. Notenbilanz pro Ausgang/Ton bis einschließlich Stop geprüft. Kein Ersatz der vorhandenen umfassenden Transport-/Ownership-Regression.

CSV-Zeilentypen:

- `N`: Sampleposition, Ausgang 0–8, Ton/Controller, Velocity/Wert, Art (0 Note, 1 Controller). Velocity 0 ist Note-off. Standardkanal = Ausgang + 1.
- `D`: Blockanfang in Samples, X/Y/Z; danach Wendungsindex/ID, Akkordindex/Grundton/Typ, Phrase; Pad-/Bass0-/Bass1-/Arp0-/Arp1-Präferenzen; für KB/AR/GS jeweils Quellen-ID/Ursprung/Zyklus in Ticks; sechs Rollenfreigaben; GS-Motividentität/Anzahl und HM-Motividentität/Anzahl. Zustandsbeobachtung **nach** dem Block, Zeitmarke am Blockanfang: für genaue Ereigniszeit `N/R/Q` verwenden.
- `R`: exakter Planungstick, Ausgang, alte Sequenz-ID, Ursache (1 = Domäne am Zyklusende verlassen, 2 = ganzer Zyklus harmonisch/instrumentell nicht mehr passend), Ursprung, Zyklusdauer, Beginn des geprüften Zyklus. Enthält nur diesen Zweig der Neubewertung, keine vollständige Protokollierung aller denkbaren Freigabegründe.
- `Q`: exakter Planungstick, Ausgang, zugelassene Sequenz-ID, Basisnote vor Benutzeroktave, Ursprung, Zyklusdauer. Wiederzulassung derselben ID kann eine andere Lage besitzen.
- `H`: deterministische Wiedergabe-Prüfsumme, kein musikalischer Identitätsbezeichner.

Keine neue musikalische Abnahme: Das Anwenderurteil „hektisch“ beziehungsweise „organisch“ wird hier nicht durch eine Notenzahl oder Quellenstatistik ersetzt. Die praktische Studio-One-Abnahme von Auftrag 01 bleibt offen.
