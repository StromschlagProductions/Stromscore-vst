# STROMSCORE ↔ STROMSCHLAG LIVE – Schnittstellenvertrag 1

STROMSCORE **4.0 DEV**, Auftrag 10, Basis `4753281`. Protokoll
`stromscore.live/1`. Maßgeblich ist der tatsächliche Pluginzustand.

## Bestand und Zuständigkeit

Abgeglichen mit `StromschlagProductions/Stromschlag-Live`, Branch
`dev/prototype-0.1`: `src/server.js` ist ein lokaler Node-HTTP-/WebSocket-Server;
`src/simulator.js` ist ausdrücklich die noch simulierte musikalische Grenze.
README, Masterplan, Modell und Projektformat wurden berücksichtigt. Dieses
Partnerrepository wurde **nicht geändert**. Sein zuständiger Entwickler integriert
den folgenden Vertrag. Die aktuelle iPad-Anwendung ist dadurch noch nicht automatisch
mit dem Plugin verbunden.

Das Plugin enthält weder Storyboard-/Präsentationsverwaltung noch Hörspielplayer,
Mixersteuerung oder eigene Audioengine. Der Windows-Node-Server vermittelt zwischen
iPad-WebSocket und Plugin-Loopback-TCP. Der vorhandene LAN-Zugangsschlüssel von LIVE
ist ein anderer Schlüssel als der folgende lokale Plugin-Token.

## Freigabe und Instanzen

Im Plugin unter **MIDI / CC → STROMSCHLAG LIVE zulassen** einschalten. Standard AUS,
Sitzungseinstellung, kein kreativer Hostparameter und nicht automatisch durch ein
Preset eingeschaltet. **LIVE-Verbindungsdaten …** zeigt Kennung, Status und Dateipfad.
Ausschalten beendet den Endpunkt und entfernt seinen Deskriptor; Musik läuft weiter.
Es muss kein Server installiert oder erreichbar sein, um STROMSCORE zu verwenden.

Jede Freigabe besitzt eine eigene Laufzeit-Instanzkennung, einen eigenen zufälligen
Token und einen eigenen freien TCP-Port. Der Listener bindet **nur IPv4-Loopback
127.0.0.1**. Kein Plugin-Listener im WLAN, kein HTTP-/Browserendpunkt und keine feste
Portkollision bei mehreren Instanzen. Ein authentifizierter Node-Partner pro Instanz;
dieser verteilt Zustände an seine iPad-/Browserclients.

Deskriptor unter Windows:

```text
%APPDATA%\Stromschlag Audio\STROMSCORE\live\<instanceId>.json
```

Das Plugin zeigt den tatsächlich verwendeten Pfad an; für andere Systeme und Tests
kann der Client diesen explizit erhalten. Datei im privaten Benutzerprofil:

```json
{"schema":"stromscore.live/1","instanceId":"INSTANCE","host":"127.0.0.1","port":49163,"token":"LOCAL_TOKEN","version":"4.0 DEV"}
```

Port/Kennung/Token sind Beispiele. Der Node-Server liest die echte Datei. Unter
Windows gelten die geerbten Rechte des persönlichen AppData-Verzeichnisses; unter
Linux wird das Verzeichnis auf 0700 und die Datei auf 0600 begrenzt. Token wird ohne
öffentlich lesbaren Zwischeninhalt geschrieben und atomar installiert. Er gehört
nicht in iPad-Daten, URL-Parameter, Projektdateien oder Logs. Gleicher lokaler
Benutzer ist die Vertrauensgrenze, keine allgemeine Mehrbenutzer-/Internet-API.

**Niemals alle Deskriptoren gleichzeitig steuern oder den ersten Eintrag einer
mehrdeutigen Liste wählen.** Benutzer/Serverkonfiguration ordnet eine ausdrückliche
Instanzkennung zu. Nach Pluginneustart oder erneuter Freigabe neu auswählen; IDs sind
keine dauerhaften Projekt-/Track-IDs. Verwaiste Dateien nach einem Prozessabsturz
stellen keine bestätigte Verbindung dar. Erst Handshake und authentifizierter Zustand
bestätigen die Verbindung.

## Transport und Handshake

Node verwendet `node:net`; Plugin JUCE `StreamingSocket`. UTF-8-JSON, **eine
vollständige Nachricht pro Zeile**, Abschluss LF. TCP-Pakete können Nachrichten
teilen oder mehrere enthalten. Keine Audiodaten. Plugin verwendet nichtblockierende
Sockets ausschließlich in seinem eigenen Netzwerkthread.

1. Node verbindet die ausgewählte Adresse aus dem Deskriptor.
2. Plugin sendet `hello` mit neuer **Sitzungskennung pro TCP-Verbindung**.
3. Node antwortet innerhalb 3 s mit `auth`, richtigem Token und exakt denselben Kennungen.
4. Erst der erste `state` mit `connected:true` und `simulated:false` aktiviert die
   Remote-Bedienung. Ohne Authentifizierung werden keine Zustände/Befehle freigegeben.

```json
{"schema":"stromscore.live/1","type":"hello","instanceId":"INSTANCE","session":"SESSION"}
{"schema":"stromscore.live/1","type":"auth","instanceId":"INSTANCE","session":"SESSION","token":"LOCAL_TOKEN"}
```

Falsche Instanz, Sitzung, Schema oder Authentifizierung schließen die Verbindung.
Befehle maximal 8192 Bytes pro Zeile, JSON-Tiefe maximal 16. Zustandszeilen maximal 4 MiB;
Geometrie wird niemals stillschweigend abgeschnitten. Langsam lesende/blockierte
Gegenstellen werden getrennt; Netzwerkprobleme stoppen nicht die Musik.

## Steuerbefehle

Alle Befehle enthalten `schema`, `type:"command"`, `instanceId`, `session` und
`seq`. `seq` ist eine streng steigende positive JSON-Ganzzahl bis 2^53−1 innerhalb
der aktuellen Verbindung. Alte/doppelte Sequenzen werden nicht erneut ausgeführt.
Ein neuer Handshake beginnt mit neuer Sitzung und neuer Sequenz.

| op | Daten | Funktion |
|---|---|---|
| `set` | `values` | Vorhandene Hostparameter ändern |
| `selectField` | `index`, `libraryRevision` | Vorhandenes persönliches Feld wählen |
| `alternative` | keine | Bestehende ALTERNATIVE-Anforderung |
| `back` | keine | Bestehende ZURÜCK-Anforderung |
| `snapshot` | keine | Aktuellen Gesamtzustand anfordern |

`set.values` akzeptiert ausschließlich:

| Name | Bereich/Typ | Vorhandener Hostparameter |
|---|---|---|
| `x` | Zahl 0–1 | `faerbung` |
| `y` | Zahl 0–1 | `intensitaet` |
| `z` | Zahl 0–1 | `unruhe` |
| `density` | Zahl 0–1 | `dichte` |
| `harmonyLock` | JSON-Boolean | `harmonyLock` |
| `style` | Ganzzahl 0–8 | `komponist` |

Stilwerte sind stabile Parameter-IDs, **nicht** die Reihenfolge im GUI-Menü:
0=Neutral, 1=Barry, 2=Herrmann, 3=Williams, 4=Morricone, 5=Dark Synth,
6=Goldsmith, 7=80s Pop/Rock, 8=CUSTOM.
Die tatsächlichen Beschriftungen stehen zusätzlich in `state.styles`; Partnercode
soll diese verwenden. Tonart ist Rückmeldung, hier kein fernsteuerbarer Parameter.

```json
{"schema":"stromscore.live/1","type":"command","instanceId":"INSTANCE","session":"SESSION","seq":1,"op":"set","values":{"x":0.3,"y":0.8,"z":0.65,"density":0.35,"harmonyLock":false,"style":3}}
{"schema":"stromscore.live/1","type":"command","instanceId":"INSTANCE","session":"SESSION","seq":2,"op":"selectField","index":1,"libraryRevision":7}
{"schema":"stromscore.live/1","type":"command","instanceId":"INSTANCE","session":"SESSION","seq":3,"op":"alternative"}
{"schema":"stromscore.live/1","type":"command","instanceId":"INSTANCE","session":"SESSION","seq":4,"op":"back"}
```

Komplette `set`-Nachricht wird vor jeder Änderung geprüft. Unbekannte Werte,
Nichtzahlen und ungültige Bereiche werden abgelehnt, nicht musikalisch umgedeutet.
XY-Handbewegung verwendet wie die lokale Bedienung `beginManualPosition()` und
beendet gegebenenfalls die Fahrt. Z/Dichte allein beenden sie nicht. Unveränderte
Werte erzeugen keine erneuten Hostgesten.

Aufeinanderfolgende `set`-Befehle werden pro 50-ms-Bedienzyklus feldweise zusammengefasst;
der letzte Wert je Parameter gilt. Feld-/Alternative-Befehle bilden Reihenfolgegrenzen.
Mehrere Alternative-/Zurück-Aktionen im selben Bedienzyklus werden mit `action_busy`
begrenzt; keine unkontrollierte Ereigniswiederholung.

`selectField` ist dieselbe Dokumentänderung wie im Builder, kein Import und keine
neue Musik. Sie schaltet nicht automatisch auf CUSTOM: dafür `set.style=8` verwenden.
`libraryRevision` muss zur gemeldeten Bibliotheksversion passen. Eine atomare
Versionsprüfung beim Veröffentlichen schützt gegen paralleles Laden/Ändern.
Bei `stale_library` oder `field_busy_or_stale` aktuellen Zustand lesen; **nicht blind
wiederholen**. Indizes gelten nur innerhalb ihrer Bibliotheksrevision.

## Bestätigung und musikalische Übernahme

```json
{"schema":"stromscore.live/1","type":"ack","instanceId":"INSTANCE","session":"SESSION","seq":1,"status":"accepted"}
{"schema":"stromscore.live/1","type":"ack","instanceId":"INSTANCE","session":"SESSION","seq":2,"status":"rejected","error":"stale_library"}
```

`accepted` heißt: vorhandener Parameter-/Befehlsweg wurde bedient, **nicht**, dass
eine musikalische Figur schon gewechselt hat. Zwischenwerte einer schnellen Bewegung
können zusammengefasst sein. `rejected` bedeutet keine Ausführung, `expired` verworfen
wegen Verzögerung/Verbindungswechsel. Beispiele für Fehler: `invalid_values`,
`invalid_unit_value`, `invalid_style`, `invalid_harmony_lock`, `unknown_parameter`,
`unknown_command`, `unknown_field`, `stale_library`, `field_busy_or_stale`, `action_busy`.

## Vollständiger Zustand, maximal 10 Hz

`state` enthält denselben Umschlag (`schema/type/instanceId/session`),
`connected:true`, `simulated:false` und folgende echte Daten:

| Feld | Inhalt |
|---|---|
| `stateRevision` | Reihenfolge vollständiger Nachrichtenthread-Aufnahmen |
| `parameters` | Aktuelle XYZ-/Dichte-/Stil-/Hold-Bedienwerte, auch GUI/MIDI/Automation |
| `styles` | Tatsächliche auswählbare IDs/Namen |
| `library` | Dokumentrevision, aktiver Index, vorhandene Feldnamen/Indizes |
| `customField` | Vollständiges Schema `stromscore.custom-field.live/1`, siehe unten |
| `performedCustomField` | Nachweislich verwendete Feldreferenz oder `null` |
| `requested` | Stil, Custom-Zielidentität, `resolved`, gegebenenfalls vorhandener Alternativplan |
| `performed` | Konsistente Audioaufnahme: `observed`, `sequence`, `atTick`, Originalstil, tatsächliche Identität/Label, XYZ/Dichte/Key/Hold und explizite Interpretation |
| `transition` | Tatsächlich ausstehende Custom-/Alternative-Pläne und deren Ticktermine |
| `harmony` | Gültigkeit, stabile Vorlagen-ID/Name, Akkordindex, relativer Grundton, Typ, echter Akkordname und Tonart |
| `roles` | Neun echte Ausgänge: Code/Name, konfigurierter Kanal, aktive Kanalmaske, Notenansprüche, aktiv, tatsächliche Anschlagszahl/-zeit und geplante/gehörte Materialreferenzen |
| `alternative` | Echter Status, Verlaufslänge, `backAvailable` |
| `transport` | `observed`, musikalische Wiedergabe, `hostPlaying`, `preview`, `bypassed` |

Alle musikalischen Zeiten sind 64-Bit-Ticks mit **960 PPQ**, hier numerisch innerhalb
des exakten JSON-Ganzzahlbereichs. Tonart 0=C … 11=H, kein erfundener Dur-/Mollmodus.
`rootRelative` wird mit dem gemeldeten Key transponiert; für Anzeige ist `harmony.name`
bereits korrekt. Ungültige Harmonie bleibt ungültig, kein Rückgriff auf Eintrag 0.

Rollen in der Reihenfolge **LF,KF,LB,KB,AR,TU,ST,GS,HM**. `active` bedeutet vorhandene
Notenansprüche; `attacks` ist eine tatsächliche kumulierte Anschlagszahl und erfasst
auch zwischen zwei Netzwerkaufnahmen beendete kurze Ereignisse. Zähler können bei
Szenenneustart zurückgesetzt werden. `channel` ist aktuelle Konfiguration;
`activeChannelMask` beobachteter Notenbesitz (Bit 0=Kanal 1). Keine Rollenwerte aus XYZ
simulieren. ST bleibt der vorhandene feste/tonale Akzentmodus, kein Netzwerk-Trigger.

`performed.sequence`/`atTick` kennzeichnen die **letzte Audioaufnahme**, nicht eine
vom Node-Server fortgeschriebene Musikuhr. Vor dem ersten Callback ist `observed:false`.
Liefert der Host keine Callbacks mehr, steht die Sequenz; die Oberfläche muss dann
fehlende/frühere Hostbeobachtung kenntlich machen. Transport wird nicht über diese
Schnittstelle gestartet. `playing` umfasst internes Vorhören; `hostPlaying` grenzt
DAW-Wiedergabe ab. Parameter können bereits angenommen, aber noch nicht im Audio
übernommen sein. Unter Fahrt zeigt `performed.x/y` die echte klingende Position.

`requested.resolved:false`/Interpretation`null` ist zulässig: für eine normale
XYZ-Änderung existiert nicht zwingend schon eine bestimmte neue Materialentscheidung.
Sie darf der Partner nicht selbst ausrechnen oder als erfolgte Übernahme darstellen.
Auch eine explizite Interpretation kann fehlen, obwohl die normale Engine Musik
spielt; dann sind tatsächliche Harmonie, Label und Rollenmaterialien maßgeblich.
Alternativstatus: `ready/searching/waiting/applied/unavailable/back_unavailable/cancelled/stopped/expired`.

## Konkrete Zustandsbeispiele aus dem echten Prozessor

Vollständige ungekürzte Aufnahmen mit sämtlichen Rollen und Felddaten:
[STATE_EXAMPLE.json](auftrag10/STATE_EXAMPLE.json) und
[CUSTOM_STATE_EXAMPLE.json](auftrag10/CUSTOM_STATE_EXAMPLE.json).
Sie stammen aus dem tatsächlichen Plugin-Testhost; Instanz-/Sitzungskennungen
sind flüchtige Beispiele, kein wiederverwendbarer Verbindungszugang. Kein Token
ist enthalten. Die zweite Aufnahme enthält das tatsächlich geladene Custom-Feld
und dessen vollständige Polygone. Kein simuliertes Musikfeedback.

Auszug der ersten Aufnahme (weitere Felder stehen in der vollständigen Datei):

```json
{
  "schema": "stromscore.live/1",
  "type": "state",
  "instanceId": "ed9cde7bee894232a15fd69091fc8946",
  "session": "5dcca65cf2634c37870123d987e717d7",
  "connected": true,
  "simulated": false,
  "parameters": {
    "x": 0.449999988079071,
    "y": 0.75,
    "z": 0.649999976158142,
    "density": 1,
    "style": 0,
    "harmonyLock": false
  },
  "performed": {
    "observed": true,
    "sequence": 8,
    "atTick": 154,
    "sourceStyle": 0,
    "label": "Terz-Treppe",
    "customIdentity": "0",
    "x": 0.449999988079071,
    "y": 0.75,
    "z": 0.649999976158142,
    "density": 1,
    "key": 9,
    "harmonyLocked": false,
    "interpretation": null
  },
  "harmony": {
    "valid": true,
    "templateId": 1012,
    "templateName": "Terz-Treppe",
    "chordIndex": 0,
    "rootRelative": 0,
    "type": 0,
    "name": "A",
    "key": 9
  },
  "transport": {
    "observed": true,
    "playing": true,
    "hostPlaying": true,
    "preview": false,
    "bypassed": false
  }
}
```

## Custom-Feld und Geometrie

`customField.points` enthält für jeden echten Punkt `name`, `identity` (Hexstring),
`x`, `y`, `region`. `region` ist die vollständige Liste normierter Polygon-Ecken
`[[x,y],…]` der vorhandenen exakten Voronoi-Berechnung. X links0/rechts1, Y unten0/oben1.
Keine Berechnung dieser Geometrie im iPad, keine rechteckigen Simulatorregionen.
Gleichstände folgen der bestehenden Feldreihenfolge. Die GUI und Remote verwenden
denselben Beschreibungs-/Geometriepfad und dasselbe veröffentlichte Dokument.

Weitere Felder des bisherigen Schemas (`activeIdentity`, `targetIdentity`,
`selection`, `playing`, `x/y/z`, `density`, `harmonyLock`, `roles`) bleiben erhalten.
`index` und `revision` ordnen das Dokument zu. Nur bei Stil 8 ist dieses persönliche
Feld das gewählte musikalische Feld; bei regulären Stilen keine erfundenen
Künstler-Mood-Regionen darüberlegen.

Eine gehaltene Spielart kann noch aus einem vorherigen Feld stammen. Deshalb
`performedCustomField` getrennt beachten. Dessen `index` gehört ausdrücklich zu
`selectionRevision`, nicht automatisch zur neuesten Bibliotheksliste. Die letzte
bewiesene Beschreibung wird bei Feld-Umsortieren erhalten. Ist keine eindeutige
beobachtete Herkunft verfügbar, folgt `null` statt einer geratenen Zuordnung über
ähnliche/mehrfach platzierte Favoriten. Die tatsächlich erklingende Materialidentität
bleibt trotzdem in `performed.customIdentity` vorhanden. Label ist Lesetext;
Materialidentität ist maßgeblich, identische Aliase beweisen keinen eindeutigen Punktnamen.

## Abbruch, Frische und Schleifenfreiheit

Befehle leben maximal 750 ms ab Empfang im Plugin-Netzwerkthread. Warteschlange maximal 64;
Überlast/ungültige Rahmen schließen die Verbindung. Keine Netzwerk-/JSON-Verarbeitung
oder blockierende Synchronisierung im Audiothread. Nur feste Werte werden über die
vorhandene dreifache ValueMailbox kopiert. Lokale Bedienung und physisches MIDI bleiben
unabhängig; DAW-Automation kann wie bisher denselben Parameter bedienen.

Bei Abbruch alle offenen Client-Promises/Bedienaufträge verwerfen, UI sperren und
`connected:false` anzeigen. **Kein Simulatorfallback im realen Betrieb.** Musik und
lokale Bedienelemente laufen weiter. Wiederverbindung: echten Deskriptor lesen,
neuer Handshake, neue Sitzung, vollständigen Zustand laden. Keine alten XYZ-Ziele,
Feldwechsel oder Aktionen automatisch nachsenden. Eine verlorene Bestätigung beweist
weder Ausführung noch Nichtausführung; aktuellen Zustand lesen, nicht blind wiederholen.

Zustandsnachrichten ändern nur Darstellung. Sie dürfen niemals automatisch wieder
zu Schreibbefehlen werden. Nur Benutzerabsicht/Cue-Aktion sendet `command`.
Ein eindeutiger Node-Adapter besitzt die Instanz; mehrere iPads teilen diesen Adapter.

## Ausführbarer Client und Übergabe an LIVE

`tools/live/stromscore-client.mjs`, Node ≥22, nur Standardbibliothek, kein npm-Download:

```powershell
node tools/live/stromscore-client.mjs --list
node tools/live/stromscore-client.mjs --instance "DIE_AUSGEWAEHLTE_KENNUNG"
# Alternativ --file "vollstaendiger Deskriptorpfad"; Tests/andere Systeme: --directory
```

Nach dem authentifizierten Zustand in stdin eingeben:

```json
{"op":"set","values":{"x":0.3,"y":0.8,"z":0.6,"density":0.4}}
{"op":"set","values":{"harmonyLock":true}}
{"op":"alternative"}
{"op":"back"}
{"op":"set","values":{"style":8}}
{"op":"selectField","index":1,"libraryRevision":7}
```

Für `selectField` echte Revision/Index aus dem letzten Zustand verwenden.
`reconnect` startet ausdrücklich einen frischen Handshake, `quit` beendet den Client.
Er druckt echte vollständige Zustände und Bestätigungen. Als Modul stehen
`StromscoreClient` und `listInstances` bereit. Kein automatischer Offline-Puffer.

Im Partnerprojekt `ScoreSimulator` an seiner bestehenden Grenze ersetzen:
`state` wird zur Quelle für Musikrückmeldungen, `command` für Benutzer-/Cue-Absichten.
Das bisherige `presence` heißt hier **density/DICHTE**; den Partnertext entsprechend
anpassen. `volume` gehört **nicht** in diesen Pluginvertrag und bleibt einer späteren
separaten Studio-One-Mixeranbindung vorbehalten. Simulierte Spielart-, Tonart-, Rollen-
und Regionswerte im realen Modus vollständig durch Pluginmeldungen ersetzen.
Der bestehende Node-HTTP-/iPad-WebSocket-/Storyboard-/Playerpfad bleibt zuständig.

## Prüfung und Grenzen

Gezielte echte Node↔JUCE-Prozessorprüfungen, kein Mock-Musiksimulator: zwei Instanzen,
GUI-Attachments, physische MIDI-Rückmeldung, schnelle Gesten, richtige Custom-Polygone,
Harmoniesperre, Alternative/Zurück, alte Dokumentversionen, verzögerte Befehle,
Authentifizierung, Abbruch/erneute Sitzung, Stop/Neustart/Seek und Notenbilanz.
Acht vollständige MIDI-/CC-Vergleiche mit authentifiziertem, nicht eingreifendem
Beobachter sowie Callback-C/C++-Heapwächter. Befunde im Auftragsbericht.

Keine Veränderung des Partnerrepositories, keine Behauptung einer bereits erfolgten
iPad-/Studio-One-/Windows-Hardwareabnahme. Kein vollständiger CI-/Windows-/Sanitizerlauf
und kein neues Installationspaket. Diese Plattformabnahme folgt am beauftragten Meilenstein.

## Additive Erweiterung Auftrag 13: Custom-Unruhe

`state.capabilities.customUnrest:true` kennzeichnet die Unterstützung. Der neue
Performanceparameter `state.parameters.customUnrest` besitzt den Bereich 0–1
(Default 0/AUS). Er wird mit `op:"set", values:{"customUnrest":0.6}` gesetzt,
atomar wie die übrigen Set-Werte validiert und unabhängig pro Instanz/Projekt
verwaltet. Keine Änderung am Schema-Umschlag `stromscore.live/1`.

`z` behält vollständig seine bisherige Bedeutung und ist **kein Alias** für die
Zusatzspannung. Normale Stile ignorieren `customUnrest` musikalisch. Im CUSTOM-
Modus steuern Builder-Regler/Mausrad und Hauptansichts-Unruhe den zusätzlichen
Wert; normale MIDI-/LIVE-Z-Nachrichten bleiben Z-Nachrichten. Die Spielart-ID
wird durch `customUnrest` nicht verändert. Ein empfangener Wert garantiert
kein Riss-Ereignis: harmonische Eignung, Rollenbesitz und Instrumentenregeln
bleiben maßgeblich. Das LIVE-Partnerrepository wurde nicht geändert.
