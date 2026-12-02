# Auftrag 10 – Bidirektionale Anbindung an STROMSCHLAG LIVE

Stand: 2. Dezember 2026, STROMSCORE **4.0 DEV**. Basis `4753281`, ausschließlich
`develop/stromscore-4.0`. Runtime-Commits `ba94f4c` und **`9ee958e`**.

## Ergebnis

Das Plugin besitzt eine optionale, tatsächlich bidirektionale lokale Schnittstelle.
Sie verwendet dieselben Parameter und Befehle wie die lokale Bedienung und liefert
beobachteten Enginezustand statt simulierter Musik. Die Kompositionsentscheidungen,
Musikkataloge und MIDI-Ausgangsstruktur sind unverändert.

Aktivierung: **MIDI / CC → STROMSCHLAG LIVE zulassen**. Standardmäßig ausgeschaltet;
Freigabe gilt für diese Laufzeitinstanz und wird nicht durch Presets aktiviert.
**LIVE-Verbindungsdaten …** zeigt Kennung, Status und Deskriptorpfad.

Fernsteuerbar sind X/Y/Z, DICHTE, HARMONIE HALTEN, Stil, vorhandenes Custom-Feld,
ALTERNATIVE und ZURÜCK. Rückmeldungen umfassen dieselben Bedienwerte, tatsächliche
Materialübernahme und ausstehende Pläne, Harmonie/Tonart, neun Rollen, Transport,
Alternative-Verlauf sowie Custom-Punkte und exakte Voronoi-Polygone.

**Pluginseite und Testclient sind funktionsfähig.** Der vorhandene LIVE-Prototyp
und seine iPad-Oberfläche sind noch nicht umgestellt. Das Partnerrepository wurde
nur gelesen; dessen zuständiger Entwickler integriert den Schnittstellenvertrag.

## Technische Umsetzung

| Bereich | Tatsächlicher Pfad |
|---|---|
| Transport | `Source/LiveBridge.h/.cpp`: JUCE-TCP nur an `127.0.0.1`, freier Port pro Instanz, NDJSON `stromscore.live/1` |
| Audioaufnahme | `Source/LiveObservation.h`, `Generator::liveObservation()`, `StromscoreProcessor::publishLive()`; feste Werte in bestehender ValueMailbox |
| Bedienung/Zustand | `Source/LiveProcessor.inc`: APVTS, `beginManualPosition()`, `requestInterpretation()`, bestehende Custom-Dokumentänderung |
| Feldgeometrie | Vorhandenes `customFieldDescription()`/Schema `stromscore.custom-field.live/1`; kein zweiter Geometriealgorithmus |
| Felddokumente | Revisionsmetadaten am bestehenden unveränderlichen Store; konsistente Dokument-/Versionsaufnahme und erwartete Revision bei Fernwahl |
| Freigabe | Zwei Einträge im vorhandenen MIDI/CC-Menü; keine zusätzlichen kreativen Parameter oder Layoutänderungen |
| Partnerclient | `tools/live/stromscore-client.mjs`, Node ≥22, nur Standardbibliothek; importierbar oder als CLI |

Netzwerk und JSON laufen ausschließlich außerhalb des Audiothreads. Der Callback
kopiert bei eingeschalteter Freigabe einen festen trivially-copyable Beobachtungswert;
keine neuen Callback-Allokationen, Dateioperationen oder blockierenden Sperren.
Netzwerk-Warteschlangen und Zustandsserialisierung befinden sich im Worker bzw.
Nachrichtenthread. Häufige `set`-Befehle werden pro 50-ms-Zyklus feldweise gebündelt;
Feld-/Aktionsbefehle bilden Reihenfolgegrenzen. Zustände werden höchstens mit 10 Hz
übertragen. Der Netzwerkthread verwendet nichtblockierende Sockets und begrenzte
Rahmen, Warteschlangen, Authentifizierungs- und Schreibfristen.

Jede Freigabe hat eigene Kennung, Port und zufälligen lokalen Token. Jede Verbindung
hat eine neue Sitzung mit monotonen Befehlssequenzen. Verbindungsabbruch entwertet
wartende Befehle; maximal 750 ms alte Befehle werden verworfen. Der Client besitzt
keine Offlinewarteschlange und wiederholt verlorene Aktionen nicht automatisch.
Mehrere Plugin-Instanzen bleiben getrennt. Der Deskriptor wird privat und atomar
angelegt und beim Ausschalten entfernt. Die lokale Benutzeridentität ist die
Zugriffsgrenze; keine Internet- oder Mehrbenutzer-API.

`accepted` bestätigt Bedienung, nicht bereits erklungene Musik. Aktuelle Parameter,
Audioaufnahme und pending-Pläne sind getrennt. Unterbrochene Host-Callbacks lassen
`performed.sequence` stehen; der Partner darf keine Musikuhr oder Rollenaktivität
dazuerfinden. Notenansprüche und physische Anschlagszähler stammen aus der Engine.

Custom-Feldindizes gelten nur innerhalb einer Bibliotheksrevision. Bei gehaltenem
Material bleibt die nachweislich verwendete historische Feldreferenz erhalten,
auch wenn die Bibliothek umsortiert wird. Nicht beweisbare Herkunft bleibt `null`;
identische Favoriten in mehreren Feldern begründen keine erfundene Zuordnung.

## Gezielte Prüfungen

**Alle ausgeführten abschließenden Prüfungen bestanden.** Nachweise unter
[`auftrag10/QUALIFICATION.json`](auftrag10/QUALIFICATION.json).

- **9 Node-Ende-zu-Ende-Gruppen** gegen zwei tatsächliche Pluginprozessoren mit
  tatsächlichem Editor, echter Generatorausgabe und MIDI-Notenbilanz. Kein
  musikalischer Mock/Simulator. APVTS-/GUI-Dichte und Hold, lokaler Parameterwechsel,
  physischer MIDI-CC, schnelle XYZ-Gesten, Custom-Polygone, historische Feldherkunft,
  Feldversionsabwehr, echte Alternative-/Zurück-Übernahme, TTL bei verzögertem
  Nachrichtenthread, falscher Token/Instanz, Reconnect ohne Replay, Stop/Neustart/Seek,
  Abschalten und unbeeinflusste zweite Instanz.
- **11 gezielte Prozessorgruppen:** State, StylesV4, CustomStyle, Density,
  HarmonyLock, Alternatives, AlternativesGui, BassTransitions, Live, Expression,
  CcOutput. Keine Wiederholung der vollständigen Plattformabnahme.
- **8 vollständige Prozessor-MIDI-/CC-Vergleichspaare**, je 16 Takte, ausgeschaltete
  Schnittstelle gegen authentifizierten nicht eingreifenden Beobachter: geordnete
  Ereignisse identisch. Swing, warmes Loop, Stop und sichere Notenfreigabe geprüft;
  C- und C++-Heapwächter um tatsächliche Audiocallbacks aktiv.
- **32 bytegleiche Engine-Vergleiche zu Auftrag 09**, je 40 Takte: acht Stile,
  statisch/Fahrt und CC aus/ein, insgesamt **100.333 Ereignisse**. Probe unverändert
  aus `tools/expression09_probe.cpp`; 48 kHz, 512 Samples, 100 BPM, 4/4, Swing 0,6.
  Referenz war das erhaltene ausführbare Auftrag-09-Prüfprogramm. Zusätzlich stammt
  der neue Generatorunterschied ausschließlich aus der lesenden Beobachtungsfunktion.
- Datenbaum unverändert: `9154f980e3fb5b03d6aa70e3c12fec7278131f6d`.

Reproduzieren nach gezieltem Build von `ProcessorTests` (GUI-Tests benötigen Display):

```sh
node Tests/live10.integration.mjs /pfad/zu/ProcessorTests
/pfad/zu/ProcessorTests --live
ctest --test-dir /pfad/zum/build -R '^Processor(State|StylesV4|CustomStyle|Density|HarmonyLock|Alternatives|AlternativesGui|BassTransitions|Live|Expression|CcOutput)$' --output-on-failure
```

## Übergabe und Grenzen

Vollständiger deutscher Vertrag: [LIVE_INTERFACE.md](LIVE_INTERFACE.md).
Ungekürzte echte Zustandsbeispiele: [Normal](auftrag10/STATE_EXAMPLE.json),
[Custom mit Polygonen](auftrag10/CUSTOM_STATE_EXAMPLE.json).
Clientkurzanleitung: [tools/live/README.md](../../../tools/live/README.md).
Abgeglichenes Partnerprojekt: `StromschlagProductions/Stromschlag-Live`, Branch
`dev/prototype-0.1`, Commit `3a24b6bf9e733f6c04eb6a50c4cd21c6d260f51a`.

Die Partnerintegration muss den bisherigen musikalischen Simulator im realen
Verbindungsbetrieb ersetzen. Das dortige `presence` wird auf DICHTE abgebildet;
Mixerlautstärke gehört nicht in diesen Pluginvertrag. Feldgeometrie vollständig
übernehmen, Instanz ausdrücklich zuordnen und Zustandsmeldungen nicht als neue
Schreibbefehle zurücksenden. Das Plugin übernimmt keine Storyboards oder Audioplayer.

Noch offen: reale Windows-/Studio-One-/iPad-Netzwerkabnahme und Einbau des Adapters
im Partnerprojekt. Keine harte Latenzgarantie: Host und Nachrichtenthread können
Bedienung verzögern; alte Befehle verfallen dann. Aktuelle Rückmeldungen sind die
letzte beobachtete Audioaufnahme, kein Ersatz für ausbleibende Host-Callbacks.
Feldbeschreibungen über dem dokumentierten Rahmengrenzwert werden nicht verkürzt,
sondern die Verbindung beendet.

Wie beauftragt: kein vollständiger CI-/Windows-/Sanitizerzyklus, kein Installationspaket,
kein Release, kein Tag. Version bleibt **4.0 DEV**. Auftrag 10 abschließen;
keine weiteren Entwicklungsaufträge beginnen.
