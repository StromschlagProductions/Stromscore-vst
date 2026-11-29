# Goldsmith P1 – kurze abschließende Hörkontrolle

## Installation

Studio One schließen. Den bisherigen `Stromscore.vst3`-Ordner sichern und durch den Ordner aus dem inneren `Stromscore-2.2-DEV-…-Windows-x64-VST3.zip` unter `C:\Program Files\Common Files\VST3\` ersetzen. Gleiche Plugin-ID: nicht beide Fassungen parallel installieren. Studio One neu starten und gegebenenfalls neu scannen. Bestehende Projekte/Preset-Auswahl prüfen: sichtbar steht jetzt Neutral, John Williams, John Barry, Jerry Goldsmith, Bernard Herrmann, Ennio Morricone, Dark Synth; die gespeicherte Identität muss dieselbe bleiben.

## Gemeinsame Einstellungen

SCORE, **Jerry Goldsmith**, 4/4, **D**, **100 BPM**, Variation **3**, Abwechslung **50 %**, Aufbau/Fahrt AUS, unbegrenzte Szenenlänge. Fläche und Bass Auto; Follow EIN. Alle erforderlichen Rollen aktiv, kein versehentliches Solo/Mute. HM und GS zunächst AUS; später gemeinsam zuschalten. Die CC-Einstellung für A/B gleich lassen und externe Instrumente empfangsbereit halten.

- LB Kanal **3**, KB Kanal **4**. Bassoktave **−2**, Bereich **C0–G3 in Studio One**, entsprechend **MIDI 24–67**. Alternativ zum Kontrollvergleich Bereich ausschalten; dann können sehr tiefe Noten unterhalb des externen Patches liegen.
- TU Kanal **6**, normale Oktave, Bereich zunächst **MIDI 60–84 = C3–C5**. Die Grenzen müssen tatsächlich zum gewählten kurzen Holzbläser-/Reed-Patch passen. Kein fixer Stich-Trigger auf diesem Instrument. ST Kanal 7 unverändert.
- Für die isolierte akustische Beurteilung andere Instrumentenspuren in der DAW leiser stellen; ein Plugin-Solo verändert absichtlich die aktiven musikalischen Rollen.

## Drei reproduzierbare Einstiege

| Einstellung XYZ | Beobachtete echte MIDI-Ausgabe der Korrektur | Hördauer |
|---|---|---|
| **0 / 0 / 0 %** | Vorgesehener ruhiger LB sofort; D-Konfiguration ergibt MIDI **28 (E0)**, Velocity 48. In 64 Takten genau ein Bassanschlag, ohne periodischen Neuanschlag. Kein kurzer Pflichtbass. | mindestens 16 Takte, etwa 38 s |
| **40 / 70 / 60 %** | Erster TU bei **8,5 Vierteln = 5,1 s**, G3–Fis3 (MIDI 67–66); spätere Reprise und kontextgeeignete andere Zelle. **9 TU-Anschläge/64 Takte** statt 2. | 64 Takte, **2:33,6 min** |
| **50 / 50 / 50 %** | Erster TU bei **24,5 Vierteln = 14,7 s**; **14 TU-Anschläge/64 Takte** statt 0. Nicht jede Harmonie erlaubt dieselbe Quelle. | 64 Takte, **2:33,6 min** |

Die Angaben gelten für den definierten statischen Neustart mit diesen Einstellungen, nicht als garantierte Wartezeit nach beliebigem Profilwechsel. Bei XYZ-Fahrten oder anderer Variation ändern sich Harmonie und passende Gelegenheiten. TU bleibt sparsam; ein 16-Takt-Zeitfenster wird erst nach tatsächlichem TU-Note-on verbraucht. Es gibt keine Mindestquote. Basslose Quellen bleiben ausdrücklich möglich.

Danach Y langsam über **0, 5, 10, 15, 20, 25, 30 %** bewegen, X und Z variieren, anschließend HM/GS einschalten. Bassmute, Solo und manuelles Muster ausprobieren; nach Stop/Start, Seek und Loop dürfen keine hängenden Noten bleiben. Zwischen Neutral/Barry/Williams/Goldsmith wechseln und ein Projekt speichern/neu laden. Bestehende Drum-, CC-Reset- und Stich-Fest/Akkord-Funktionen bleiben erhalten.

## A/B-Dateien

`GOLDSMITH_KORREKTUR_MIDI.zip` enthält je vier zusammengehörige Vorher-/Nachher-MIDI-Dateien aus der tatsächlichen automatischen Engine, jeweils 64 Takte, alle Musikkanäle und reguläre CCs. `01_Ruhe`, `02_Tupfer`, `03_Mitte`, `04_Fahrt`; CSV-Rohdaten und README liegen bei. Gleiche Instrumentierung und Lautstärken für beide Fassungen verwenden. Die Hörabnahme bleibt beim Anwender.

Offene Studio-One-Stabilitätsfälle bleiben separat dokumentiert; diese kleine musikalische Korrektur behauptet keine abschließende Host-Stabilitätsfreigabe.
