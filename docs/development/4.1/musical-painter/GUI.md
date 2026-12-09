# GUI-/Versionsschritt auf 600748d

Musikalischer Kern, Daten und Parameterdefinitionen unverändert. Versionsnummer 4.1 DEV, Zusatz „THE MUSICAL PAINTER“. LIVE meldet dieselbe Buildversion; das Protokoll bleibt unverändert. Hersteller-, Plugin- und VST3-Identität unverändert.

Die ursprüngliche Vierer-Oberfläche bleibt Grundlage, einschließlich aller sechs Instrumentenkästen und der neun musikalischen MIDI-Ausgänge. Keine zusätzlichen Rollen, Seiten, Palette, Keyswitches oder Instrumentenprofile.

- Normalansicht 1200×600 eingeklappt statt bisher 1200×656.
- Ausgeklappt 1200×660; Szene/Fahrt schieben die Instrumentenreihe um genau 60 Punkte.
- Unverändertes logisches XY-Feld 208×208, unveränderte Hauptbedienelemente.
- Alle sechs Kästen einschließlich Gegenstimme und Melodie gleich hoch (220 Punkte). Einheitliche 28-Punkte-Zeilen und bestehende einzelne M/S-/Aktivitätsdarstellung.
- Szene beenden, Szenenstatus und Drum-M/S bleiben in der kompakten Kopfzeile erreichbar.
- Faltung standardmäßig geschlossen, als globale persönliche UI-Einstellung gespeichert, ohne DAW-Parameter oder Änderung musikalischer Werte. Andere Instanzen übernehmen die Ansicht im GUI-Timer.
- Drum-/CUSTOM-Editoren erhalten bei Bedarf die bisherige Mindesthöhe 656. Beim Schließen Rückkehr zur gewählten Faltungshöhe. Hilfe bleibt scrollbar erreichbar.

Der tatsächliche JUCE-GUI-Test prüft beide Themes bei 1200/960/600 Pixel Breite, beide Faltungszustände, gleich hohe Kästen, APVTS-Identität beim Umschalten, persönliche Speicherung, Wiederöffnen, Drum-/CUSTOM-Wechsel und Hilfe. Alle Prüfschritte bestanden. Zwölf Hauptansichten und drei Editor-/Hilfsansichten wurden tatsächlich gerendert; visuell geprüfte Aufnahmen unter [screenshots](screenshots/).

**Direkte neue musikalische Aufnahme: 1.649/1.649 vollständige MIDI-/CC-Ströme bytegleich zu 600748d; 1.649/1.649 beobachtete Harmoniefolgen identisch.** Auch die 3.515 vorhandenen Null-Gates bleiben in diesem reinen GUI-/Versionsschritt absichtlich gleich; die nachfolgenden Korrekturen werden separat bewertet. Keine Hänger oder unbalancierten physischen Noten in dieser Matrix. [Einzelfälle und Prüfsummen](validation/gui/RESULTS.json), [Build-/Source-Provenienz](validation/gui/BUILD.json).
