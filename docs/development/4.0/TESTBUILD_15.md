# STROMSCORE 4.0 DEV – Organische Übergänge hören

4. Dezember 2026. **[Windows-x64-VST3-Testbuild herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47286385643/artifacts/15819150587)**.
GitHub-Anmeldung erforderlich, verfügbar bis **3. Januar 2027**.

Produkt-/Testcommit **`2d03a89`**, Branch `develop/stromscore-4.0`.
Nachfolgende Commits ergänzen ausschließlich Bericht und Prüfnachweise; Source,
Daten, Tests und Buildkonfiguration des qualifizierten Produkts bleiben identisch.
Enthaltenes Installations-ZIP: `Stromscore-v4.0-DEV-2d03a89-Windows-VST3.zip`.

SHA-256 des **inneren Installations-ZIP**:

```text
4fefd2f69eb8c9de16fa00ca644a94f3e4c1c480459bbf35d1b865c9c6a0b6d4
```

## Prüfung

- **33/33 gezielte Windows-CTests**, 325,27 Sekunden. Neuer Übergabetest 3,14s.
- **9/9 echte bidirektionale LIVE-Gruppen** mit zwei Plugininstanzen.
- **pluginval Strictness 8 SUCCESS**.
- **7/7 Paketprüfer-Tests**, Windows-x64/VST3-Metadaten/Version/ZIP-Struktur/CRC.
- Das tatsächlich hochgeladene Artefakt wurde zusätzlich heruntergeladen:
  äußeres und inneres ZIP CRC-geprüft, SHA-256 mit Runner-Prüfsumme verglichen,
  inneres Installationspaket lokal erneut mit `validate_release.py` geprüft.
- Lokal 3/3 Kern- und 11/11 gezielte Prozessorgruppen. 79 MIDI-Paare und acht
  stationäre 128-Takt-Regressionen; Einzelheiten im Umsetzungsbericht.

[CI-Lauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47286385643) ·
[Windows-Funktionsnachweise und GUI-Bilder](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47286385643/artifacts/15819930076) ·
[pluginval-Originalprotokolle](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47286385643/artifacts/15818681365).
Dauerhaft archiviert unter [auftrag15/validation/windows](auftrag15/validation/windows),
einschließlich vollständigem CI-Log, Original-Testartefakt, XML, Paketnachweis,
Quellbaumhashes und [maschinellem Ergebnis](auftrag15/validation/windows/RESULT.json).
Keine vollständige Linux-/Sanitizer-Abnahme wiederholt. Kein Release und kein Tag.

## Installation in Studio One

Studio One schließen. GitHub-Artefakt entpacken, anschließend das darin enthaltene
Installations-ZIP entpacken. Den vollständigen Ordner `Stromscore.vst3` nach
`C:\Program Files\Common Files\VST3\` kopieren und den bisherigen DEV-Ordner ersetzen.
Studio One starten, gegebenenfalls Plugins erneut durchsuchen. Projekte zuvor sichern.
Version bleibt **4.0 DEV**. Die Instrumentierung bleibt in der DAW.

## Kurzer Hörtest

1. Zunächst 4/4 bei 100 BPM, unbegrenzte Wiedergabe ohne Fahrt/Aufbau. Dichte100,
   Auto-Spielweisen, Follow EIN. Erst ohne Hauptmelodie, anschließend mit beiden
   melodischen Rollen prüfen. Dieselben Patches/CC-Zuordnungen für A/B verwenden.
2. CUSTOM JAM: zwei deutlich verschiedene gespeicherte Spielarten auswählen,
   beispielsweise Barry→Herrmann oder Williams→Goldsmith. Während der Wiedergabe
   WECHSEL nacheinander auf Schlag, Takt, zwei und vier Takte stellen. Die
   angeforderte Region und die tatsächlich übernommene Spielart unterscheiden;
   der Wechsel soll am zugehörigen Termin erfolgen, nicht nach der längsten alten Figur.
3. Auf LF/LB achten: geeignete konkrete Töne können ohne erneuten Anschlag liegen
   bleiben. Nicht jede Paarung bietet einen solchen Ton. Ein kurzer deutlicher
   Kontrast darf ohne zusätzliche Übergangsfloskel erfolgen.
4. Rasch A→B→C und zurückfahren. Veraltete Wünsche dürfen nicht später nachgeholt
   werden; ein bis zum jeweiligen Termin wirklich aktueller Zwischenwunsch darf erklingen.
   Identisches gespeichertes Material an zwei Positionen darf keinen Neustart verursachen.
5. Normalen Dark Synth mit WECHSEL vier Takte und einer deutlichen XYZ-Änderung
   hören: Bass und Harmonie sollen zeitlich zusammenpassen. Danach stationär
   weiterlaufen lassen; die bisherige langfristige Entwicklung bleibt erhalten.
6. Custom-Unruhe: **80** = gespeicherte Spielart, **100** = maximale Zusatzunruhe.
   Mausrad im Hauptfeld, großen JAM-Feld und am Regler vergleichen. Normale
   Z-Achse anschließend separat prüfen; sie behält ihre Bedeutung und Empfindlichkeit.
7. HARMONIE HALTEN, manuelle Spielweisen, Dichte, Mute/Solo und eigenes Instrumenten-
   register wie gewohnt nutzen. Stop/Neustart und Loop prüfen; keine hängenden Noten.

Für nachvollziehbare direkte Vergleiche:
**[neun MIDI-A/B-Paare herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/raw/0c9e38a/docs/development/4.0/auftrag15/validation/MIDI_AB.zip)**.
Jeweils 24 Takte/57,6s, erste Anfrage bei10,5s, neun Rollen-/Kanalspuren,
CC1/11 und Anfragemarker. Die beigefügte deutsche Anleitung erklärt jedes Paar.
[Noten-/CC-Grafiken](auftrag15/validation/TRANSITIONS_AB.pdf) und
[vollständiger Umsetzungsbericht](IMPLEMENTATION_15.md).

Die technischen Prüfungen sind erfolgreich. Eine akustische Qualitätsfreigabe
wird daraus nicht abgeleitet; sie erfolgt durch den Anwender in Studio One.
Entwicklungsstopp zur musikalischen Hörabnahme.
