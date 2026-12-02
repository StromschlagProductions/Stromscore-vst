# STROMSCORE 4.0 DEV – Hörtest nach Auftrag 12

Qualifizierter Runtime-/Teststand `b64c6b4` auf `develop/stromscore-4.0`. Alle bisherigen Aufträge enthalten. Neu: instrumentale CC-Gesten aus tatsächlichen Aufführungsdaten, ohne Y-/Energie-Grundwertkopplung; korrekt ausgerichtetes Custom-ZURÜCK. Version 4.0 DEV, kein Release/Tag.

## Download und Prüfung

[Windows-x64-VST3-DEV-Testbuild herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46985410299/artifacts/15664096640)

Buildcommit **e68c412**, Runtime-/Teststand **b64c6b4**, Version **4.0 DEV**.
GitHub-Anmeldung erforderlich; Artefakt bis **1. Januar 2027** verfügbar.
Enthalten: `Stromscore-v4.0-DEV-e68c412-Windows-VST3.zip` und Prüfsummendatei.

**Windows bestanden:** 30/30 gezielte CTests (275,31s), 9/9 echte bidirektionale LIVE-Gruppen, pluginval Strictness8 SUCCESS, 7/7 Paketprüfer-Tests sowie ZIP-Struktur/CRC/x64/Version. Der echte GUI-Test bestand in94,10s einschließlich beider Themes und Skalierungen.

SHA-256 des **inneren Installations-ZIP**:

```text
479129acb52b09845e7464e5a28a9f8088e1a714235f2d364c391ccb061f42d3
```

[Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46985410299) · [Originalprüfungen und GUI-Bilder](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46985410299/artifacts/15664062124) · [pluginval-Protokolle](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46985410299/artifacts/15661907879).
Dauerhaft im Repository: [Ergebnis](auftrag12/validation/WINDOWS_RESULT.json), [vollständiges CI-Protokoll](auftrag12/validation/WINDOWS_LOG.txt), Run-/Job-/Artefaktmetadaten.

Das Paket wurde im Windows-Runner vor Upload geprüft und sein tatsächlicher Upload über die GitHub-API bestätigt. Ein zusätzlicher Rückdownload in diese Cloud wurde vom signierten Artefaktspeicher mit „Forbidden“ abgelehnt; kein zweiter lokaler Paket-Readback wird behauptet. Der reguläre GitHub-Artefaktlink oben ist für den Anwender bestimmt.

## Installation

Studio One schließen. Das GitHub-Artefakt und anschließend das darin enthaltene Windows-VST3-ZIP entpacken. Den vollständigen Ordner `Stromscore.vst3` nach `C:\Program Files\Common Files\VST3\` kopieren und den bisherigen DEV-Ordner ersetzen. Studio One starten, gegebenenfalls Plugins neu durchsuchen. Bestehende Projekte zuvor separat sichern.

## Gezielter Hörtest

1. Externe lange Streicher verwenden. Tatsächliche Library-Zuordnung überprüfen: üblicherweise Dynamik CC1, Ausdruck CC11. MIDI / CC aktivieren; je Kanal zunächst beispielsweise 60–127. Keine anderen Ausdrucksautomationen parallel laufen lassen.
2. Unbegrenzte Wiedergabe, Aufbau/Fahrt/Abschlussblende AUS, 4/4, 100 BPM, Dichte 100 %. Lange Fläche auswählen. Zunächst andere Rollen muten, Hauptmelodie ist nicht erforderlich.
3. Neutral bei XYZ 0,30/0,35/0,20 **mindestens 32 Takte / 76,8 Sekunden unverändert** hören. Dasselbe mit Williams. Anschließend eine kräftige Position, beispielsweise 0,65/0,85/0,80, unverändert hören. Controllerkurven oder MIDI-Monitor gleichzeitig beobachten. Bereits der erste Neuansatz hat eine kurze CC11-Geste, die Entwicklung des CC1-Gedankens ist dagegen mehrtaktig.
4. Harmoniewechsel dürfen nicht jedes Mal die gesamte Fläche neu einblenden. CC11 darf während einer CC1-Entwicklung stabil bleiben. Auch ohne XYZ-Bewegung müssen anschwellende, zurückgehende und fortgeführte Gedanken vorkommen. Nicht nach zwei Sekunden beurteilen.
5. Echte Basspedale dürfen stabil bleiben; entwickelte lange Basslinien sowie Melodie/Gegenstimme zusätzlich prüfen. Kurze Spielweisen behalten ihre Velocity und sollen nicht pro Anschlag künstlich anschwellen.
6. CC abschalten: einmaliger bestehender Reset auf127, danach keine automatische CC-Ausgabe; gespeicherte Bereiche bleiben erhalten. Wiedereinschalten und Projekt laden prüfen.
7. Custom Builder in beiden Themes: ZURÜCK steht rechts oben bündig zu LADEN/SPEICHERN, schmaler, etwas höher nach unten, orange Schrift auf neutralem Hintergrund. Übrige Bedienung bleibt erhalten.

[Zehn A/B-MIDI-Paare](auftrag12/validation/EXPRESSION12_MIDI_AB.zip), [vollständige tatsächliche CC-Kurven mit Notengates](auftrag12/validation/ENGINE_STATIONARY_CURVES.pdf), [gemessene Ausgangsgesten](auftrag12/validation/MEASURED_GESTURE_BASIS.pdf), [Bericht](IMPLEMENTATION_12.md). Nur eine A/B-Fassung gleichzeitig wiedergeben. Standardkanäle 1–9: LF, KF, LB, KB, AR, TU, ST, GS, HM. Keine fremden Referenznoten enthalten.

LIVE bleibt unverändert: [Aktivierung und Verbindung](LIVE_INTERFACE.md).

Technischer Funktionsnachweis und musikalische Hörabnahme sind getrennt. Ob die Gesten mit der externen Library natürlich klingen, beurteilt der Anwender. Kein vollständiger erneuter Linux-/Sanitizer-Zyklus und keine weiteren Funktionen.
