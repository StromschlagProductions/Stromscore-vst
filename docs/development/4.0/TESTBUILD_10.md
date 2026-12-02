# STROMSCORE 4.0 DEV – gemeinsamer Windows-Hörtest nach Auftrag 10

Beauftragter Entwicklungsstand: **74e7db5**, `develop/stromscore-4.0`, Aufträge 01–10.
Die ergänzende Workflow-/Dokumentationsänderung verändert weder `Source/` und
`data/` noch die bestehenden Tests, Werkzeuge, CMake-Konfiguration und Version.
Version bleibt **4.0 DEV**. Kein Release, kein Tag.

## Installation

Studio One schließen. Das innere `Stromscore-v4.0-DEV-…-Windows-VST3.zip` entpacken
und den **vollständigen Ordner `Stromscore.vst3`** nach
`C:\Program Files\Common Files\VST3\` kopieren. Vorhandene DEV-Version ersetzen,
keine zweite gleichnamige Kopie in einem anderen Scanpfad behalten. Studio One neu
starten und gegebenenfalls Plugins erneut scannen. Projekt vor dem Hörtest sichern.
MIDI-Ziele und externe Instrumentierung bleiben in Studio One zuzuordnen.

## STROMSCHLAG LIVE aktivieren

1. Im Plugin **MIDI / CC → STROMSCHLAG LIVE zulassen** einschalten. Standard AUS.
2. **LIVE-Verbindungsdaten …** zeigt Kennung, Status und Deskriptorpfad.
3. Der lokale LIVE-Server bzw. der Node-Testclient wählt **diese eine Instanz** aus:

```powershell
node tools/live/stromscore-client.mjs --list
node tools/live/stromscore-client.mjs --instance "KENNUNG_AUS_DER_LISTE"
```

Node ≥22; Client ohne npm-Abhängigkeiten im Repository unter `tools/live/`.
Alternativ `--file "DESKRIPTORPFAD"` verwenden. Der Deskriptor liegt im persönlichen
AppData-Verzeichnis unter `Stromschlag Audio\STROMSCORE\live` und enthält den
lokalen Zugriffstoken; diesen nicht weitergeben oder in iPad-Daten kopieren.

Beispiel nach erfolgreicher Authentifizierung:

```json
{"op":"set","values":{"x":0.3,"y":0.8,"z":0.6,"density":0.4}}
{"op":"set","values":{"harmonyLock":true}}
{"op":"alternative"}
{"op":"back"}
```

`quit` beendet den Client. `reconnect` beginnt ausdrücklich eine neue Sitzung;
keine alten Befehle werden nachgeholt. Ausschalten im Plugin beendet die Verbindung,
Musik und lokale Bedienung bleiben unabhängig. Die iPad-Anwendung benötigt noch
die gesonderte Partnerintegration; der aktuelle Prototyp verbindet sich dadurch
nicht automatisch. Vollständiger Vertrag: [LIVE_INTERFACE.md](LIVE_INTERFACE.md).

## Gezielter Windows-Prüfumfang

28 gezielte CTest-Gruppen: bestehende Materialentwicklung, Alternative/Zurück,
Harmoniesperre, Dichte, Custom, Zustand/Notenbesitz und Bassübergänge; neu einbezogen
MusicalExpression, ProcessorExpression, ProcessorCcOutput und ProcessorLive.
Der unverändert strenge `ProcessorBassTransitions` prüft den in Auftrag 09
korrigierten vollständigen Swing-/Live-/Export-Vergleich; kein Ausblenden des
früheren Tupfer-Fehlers. Der Node-Test prüft neun Gruppen gegen zwei echte
Windows-Prozessorinstanzen einschließlich GUI-Anbindung, Feldgeometrie, MIDI,
Authentifizierung, TTL und Wiederverbindung ohne Replay.

Dazu Windows-x64-VST3-Build, pluginval Strictness 8, sieben Paketprüfer-Tests,
Paket-/Versionsprüfung und SHA-256. Die endgültigen Ergebnisse und der Download
werden nach Abschluss dieses Laufs hier dokumentiert. Ein erzeugtes Artefakt allein
gilt nicht als bestandene Prüfung. Keine vollständige Linux-/Sanitizer-Abnahme.
