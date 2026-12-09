# Quellen, Verfahren und Beleggrenzen

9. Dezember 2026. Runtime97f5f0f / Dokumentationsbasis7cc193a. Alle Pfade relativ zum Repository.

## Aktuelle technische Wahrheit

1. `Source/HarmonyCatalog.generated.h`, `ChordTypes.generated.h`, `CompositionPolicy.h` und die dort gebundenen generierten Stilquellen: tatsächlich kompilierte Objekte und Policy-Verbindungen. Ausgelesen durch `tools/RuntimeInventory.cpp` → `measurements/runtime-tables.json`. `INVENTORY.json/.csv` verbindet diese mit den Quelldaten, eingeschalteten und ausdrücklich ausgeschalteten Entwürfen. Eine disabled-JSON-Zeile ist keine aktive musikalische Möglichkeit.
2. `data/harmony/catalog.json`, `data/{americana,barry,carpenter,goldsmith,herrmann,shore,williams,xmas}/`: kanonische Import-/Authoringdaten und Herkunft. Gemeinsame Harmonydefinitionen enthalten u. a. Morricone und Pop-Rock. Ergänzende Arrangements und Morphingdaten wurden inventarisiert. Bestehende ID/Herkunft nicht durch Vermutung aus Namen ersetzen.
3. `Source/ScoreEngine.h`: tatsächliche Ausführungsreihenfolge, RISS, normale Flächen-/Bass-/Arp-Verbraucher, Motivplanung, Notenansprüche und CC-Ausgabe. `OrchestralColoursAdapter.h`: vollständige Palettezulassung/Phasen/Register/Aufgabenübernahme. `CustomIdentityAdapter.h`: wirklich gespeicherte Inhalte. `MusicalExpression.h`: heutige Referenzmodelle und Kurveninterpolation. `Articulation.h`/`ArticulationState.h`: technischer Mapping-/Besitzvertrag. `DrumSequencer.h`: unabhängiger manueller Drum-Pfad.
4. Laufzeitprüfer `tools/ProductionProbe.cpp`: öffentlicher tatsächlicher Prozessor, kein privater Quellindex und kein erzwungener Satz. Link gegen vorhandenes P2-Shared-Code-Archiv, SHA-256 unter `RUNTIME_INTEGRITY.json`; Buildrezept `tools/PRODUCTION_BUILD.json`. Enthaltene absolute Pfade dokumentieren diese konkrete Maschine und müssen für eine andere Umgebung angepasst werden. Es ist kein neuer Plugin-Build.

## Musikalische Quellen

Vertieft für die neue Palette und deren heute tatsächliche Quellenbindung:

- `docs/research/orchestral-colours/p1/canonical/00_LIESMICH.md` bis `07_Codex_Uebergabe.md`, insbesondere `02_Piano_Module`, `03_Blechsaetze`, `04_Stilregeln`, `05_Aufgabenuebernahmen_und_Uebergaenge`, `06_Konsistenzbericht` sowie `daten/` und die vorhandenen Modell-MIDI. Diese Quellen definieren Hand-/Atem-/Funktionserwartungen; ihr eigener Prüfer bestätigt Modellstudien, nicht automatisch jede Runtime-Projektion auf jede andere Harmonie.
- `docs/research/orchestral-colours/MATERIALBESTAND.md`, `ARCHITEKTUR.md`, `INSTRUMENTE.md`, `ENTWICKLUNGSPLAN.md`: vorherige Studie, gegen die heute gebaute Implementierung abgeglichen. Ihr Zukunftsstatus ist nicht ungeprüft die heutige Runtime.
- Bereits archivierte kanonische Barry-, Williams-, Herrmann-, Carpenter/Dark-Synth-, Morricone-, Goldsmith-, Shore-, X-MAS- und Americana-Definitionen, soweit über die konkrete aktuelle Quelle referenziert. Einzelne Forschungs-ID z. B. AM-R08/R09/R10/R11/R22, XM-R14, HS-R11/R26, JG-H-065/JG-M-017, JW-H56/JW-H61 und HE-H51 wurden zur tatsächlichen Rollen-/Satzzuordnung herangezogen. Nicht jeder archivierte wissenschaftliche Absatz wurde in diesem Auftrag neu textkritisch gelesen.
- `ARCHIVED_INVENTORIES.json`: historische technische Einstufungen als maschinenlesbare Referenz. Ein dort genanntes damaliges Defizit kann inzwischen implementiert sein. Nicht als neue Befunde zählen, alte Bibliotheksfassungen nicht doppelt importieren.

Herstellerquellen werden aus dem bereits belegten `docs/research/orchestral-colours/QUELLEN.md` wiederverwendet: einzelne öffentliche ARO-/BBC-Handbücher mit damaligem Abruf8.12.2026 und SHA-256. Besonders S07/BBC Pro, S10/Thematic Horns und S11/Foundations. Kein neuer Herstellerabruf, keine neue tatsächliche Patchprüfung und keine allgemeine UACC-/Sound-Variations-Unterstützung behauptet. Bestätigte Foundations-Tasten0–6 stammen aus der Anwenderangabe; unmittelbarer Wechsel/Erhalt alter Noten und nötiger Vorlauf bleiben akustisch zu prüfen.

## Wiederverwendete aktuelle technische Nachweise

- `docs/development/5.0/p1/{P1,STATUS,PERFORMANCE,WINDOWS}.md`: vorhandene musikalische Architektur und eingefrorener P1-Vergleich. Historische Zähler nicht als heute erneut durchgeführte Tests darstellen.
- `docs/development/5.0/p2/{RUNTIME,PERFORMANCE,WINDOWS,HOERTEST}.md`, `windows/VERIFICATION.json`, `validation/runtime/` und vorhandene CI-Artefakte. Finaler Windowslauf [48309526461](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48309526461):91/91 zielgerichtete Gruppen,9/9 echte LIVE-Gruppen, pluginval Strictness8, sieben Paketprüfer-Tests. Dazu je192 rohe P1/AUS-Vergleiche unter Windows/Linux und tatsächliche Prozessor-/Export-/Lern-/GUI-Sanitizerprüfung.
- Bestehende Start-/Spitzenmessungen werden unverändert zitiert. Die neue Diagnose führt keine allgemeine Performanceabnahme durch; ihre JSON- und Dateioperationen würden Einzelblockzeiten verfälschen.

## Reproduzierbarkeit

- `tools/inventory.py`: verbindet Authoring-/Runtimebestände; vorher `RuntimeInventory.cpp` als unabhängigen Headerprüfer ausführen.
- `tools/ProductionProbe.cpp` + `PRODUCTION_BUILD.json`: tatsächlichen unveränderten Prozessor aus bereits vorhandenem Releasearchiv verlinken. Betrieb mit gültigem Display und lokalen Diagnosepfaden wie in den Metadaten dokumentiert. Keine private LIVE-Datei ins Archiv übernehmen.
- `tools/run_matrix.py` / `run_custom.py`: definierte endliche Steuerwege und drei unveränderte gespeicherte Felder. Neue Läufe würden musikalisches Verhalten aufzeichnen, keine Produktquellen ändern. Bereits vorhandene Fälle werden wiederverwendet.
- `tools/analyse.py`: vollständiger Note-on/off-Ledger, Gatezeiten, klingende Vereinigungszeit, Rollen-/Tonhöhen-/Velocitydaten, Viertelsnapshots, CC-Werte und Notengruppen. Die zwei Viertel lange Gruppierungspause und drei gleichen Rollenpitches sind Analysefenster, **keine neuen Enginekonstanten**.
- `tools/refinement_tables.py`: abgeleitete Tabellen und sechs Beleg-MIDI. SMF enthält dieselbe tatsächliche Kanalnachrichtenfolge; bei100BPM/48kHz entspricht ein960PPQ-Tick30Samples. Rundung auf nächsten Tick maximal15Samples; für exakte Samplebeweise gilt `events.csv.gz`. Keine verstärkten Velocities, keine erfundenen Reparaturnoten, kein CC-Reset hinzugefügt.
- `tools/run_causes.py`: nur privates Header-Fixture außerhalb des Repositorys; prüft vorher den eingefrorenen ScoreEngine-SHA. Drei Varianten: unverändert bis auf Trace; RISS nur diagnostisch AUS; Barry-Ablösebedingung nur diagnostisch AUS. Zusätzlich Neutral-Morphing nur diagnostisch AUS. `--prepare-only` wurde ausgeführt und das resultierende Headerfile bytegleich mit dem tatsächlich verwendeten Ursachenfixture verglichen. Die gespeicherten nativen Prozessorfälle bleiben der Hauptbeleg. Kein kopierter Header ersetzt eine Produktdatei.

Pro Ursachenexperiment werden `sample,type,output,channel,note,velocity` ausgegeben; `output` ist der **nullbasierte Generator-Ausgang**, nicht die MIDI-Kanalnummer. Native Prozessor-CSV verwendet dagegen MIDI-Statusbytes und damit eindeutig enthaltene1–16-Kanäle.

## Nicht aus diesen Daten ableitbar

Akustische Noteausklänge, subjektive Ausdrucksstärke, Verständlichkeit unter Sprache, tatsächliche Sampler-Überblendung, bestätigter minimaler Keyswitch-Vorlauf, jede denkbare CUSTOM-Palette und vollständige stilwissenschaftliche Bewertung jedes Katalogeintrags. Die endlichen Wege umfassen wichtige Ränder, ersetzen aber kein dichtes dreidimensionales Vollraster für jedes Instrument. Registerdaten sind MIDI-Noten mit Benennung0=C−2; bibliotheksspezifische Oktavnamen können abweichen.
