# STROMSCORE LIVE Testclient

Node.js ≥22, keine Pakete installieren. Das Plugin unter **MIDI / CC →
STROMSCHLAG LIVE zulassen** freigeben. Die Instanz ausdrücklich auswählen:

```powershell
node tools/live/stromscore-client.mjs --list
node tools/live/stromscore-client.mjs --instance "KENNUNG_AUS_DER_LISTE"
```

Alternativ `--file "DESKRIPTORPFAD"` aus **LIVE-Verbindungsdaten …** verwenden.
`--directory` wählt ein abweichendes Discovery-Verzeichnis. Keine gleichzeitige
Steuerung sämtlicher gefundener Instanzen. Token nicht protokollieren/weitergeben.

Nach Verbindungsaufbau einzelne JSON-Zeilen eingeben:

```json
{"op":"set","values":{"x":0.3,"y":0.8,"z":0.6,"density":0.4}}
{"op":"set","values":{"harmonyLock":true}}
{"op":"alternative"}
{"op":"back"}
{"op":"set","values":{"style":8}}
{"op":"selectField","index":1,"libraryRevision":7}
```

Feldindex und Revision aus dem **aktuellen** `state.library` übernehmen.
`reconnect` verbindet mit neuer Sitzung; `quit` beendet den Client. Keine
Wiederholung alter Offline-Befehle. `accepted` ist keine musikalische Übernahmebestätigung.
Die tatsächliche Übernahme steht separat unter `performed`/`transition`.

Das Modul exportiert `StromscoreClient`, `listInstances` und `schema` für den
lokalen Node-Server von STROMSCHLAG LIVE. Es enthält keinen Musiksimulator.
Vollständiger deutscher [Schnittstellenvertrag](../../docs/development/4.0/LIVE_INTERFACE.md).

Gezielter Integrationstest mit echtem Pluginprozessor und Display:

```sh
node Tests/live10.integration.mjs /pfad/zu/ProcessorTests
```
