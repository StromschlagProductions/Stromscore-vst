# STROMSCORE 4.0 DEV – gemeinsamer Windows-Hörtest nach Auftrag 10

Beauftragter Entwicklungsstand: **74e7db5**, `develop/stromscore-4.0`, Aufträge 01–10.
Die ergänzende Workflow-/Dokumentationsänderung verändert weder `Source/` und
`data/` noch die bestehenden Tests, Werkzeuge, CMake-Konfiguration und Version.
Version bleibt **4.0 DEV**. Kein Release, kein Tag.

## Ergebnis und Download

[Windows-x64-VST3-DEV-Testpaket herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46839548319/artifacts/15583833267)

GitHub-Anmeldung erforderlich; verfügbar bis **1. Januar 2027**. Im Artefakt liegen
`Stromscore-v4.0-DEV-8e496c0-Windows-VST3.zip` und die SHA-256-Datei.
Buildcommit **8e496c0**, vollständiger musikalischer und technischer Quellstand
weiterhin exakt **74e7db5**. Der zusätzliche Commit betrifft nur Workflow/Anleitung.

**Windows vollständig grün:** 28/28 gezielte CTest-Prüfungen, 9/9 echte
LIVE-Verbindungstestgruppen, pluginval Strictness 8, 7/7 Paketprüfer-Tests und
Paketvalidierung. Der frühere Swing-/Export-Befund ist in diesem Windows-Lauf
mit dem vollständigen `ProcessorBassTransitions`-Vergleich bestanden.
CC-Ausdruck ist durch `MusicalExpression`, `ProcessorExpression` und
`ProcessorCcOutput` geprüft; die LIVE-Verbindung durch `ProcessorLive` und den
tatsächlichen Node-Verbindungstest mit zwei Instanzen.

SHA-256 des **inneren Installations-ZIP**:

```text
5d8664c4d6caabcc555e939b779c90b1dac6b9fb2ee76cab95fc1ef725864124
```

[CI-Lauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46839548319),
[originale gezielte Prüfartefakte](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46839548319/artifacts/15584885905),
[pluginval-Protokolle](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46839548319/artifacts/15584471290).
Dauerhafte Nachweise: [testbuild10/QUALIFICATION.json](testbuild10/QUALIFICATION.json)
und ausgelesene abgeschlossene CI-Protokolle im selben Verzeichnis.

ZIP-Struktur, CRC, AMD64, VST3-/Windows-Version und Prüfsumme wurden unter Windows
vor dem Upload geprüft. Ein zusätzlicher Download in die Entwicklungsumgebung
scheiterte an deren Proxy-Sperre für den Azure-Blob-Artefakthost (HTTP CONNECT 403).
Deshalb keine Behauptung einer zweiten lokalen ZIP-Nachprüfung. Erfolgreicher
CI-Lauf, Artefakt-ID, Upload-Digest und nicht abgelaufene Bereitstellung sind über
die GitHub-API bestätigt. Kein Release und kein Tag.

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
stehen oben. Ein erzeugtes Artefakt allein gilt nicht als bestandene Prüfung.
Keine vollständige Linux-/Sanitizer-Abnahme.
