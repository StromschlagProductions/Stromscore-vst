# Aktuell: Windows-DEV-Hörtest der harmonischen und Rollen-Korrekturen

4.12.2026. Branch `develop/stromscore-4.0` wurde ohne Merge-/Musikänderung auf
den gesicherten Korrekturstand vorgezogen und gepusht. Runtime-Korrektur770b274,
Bericht4c5ad62, Windows-Buildcommit **9c4022c**. Ausschließlich CI ergänzt:
37 gezielte Windows-Tests einschließlich RoleReentry/ProcessorRoleReentry;
9 LIVE-Gruppen, Paketprüfung, pluginval Strictness8. Kein Release, kein Tag.

Lauf https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47412995646
Status: **SUCCESS**. 37/37 gezielte Windows-Tests,9/9LIVE,7/7Paketprüfer,
pluginvalStrictness8 bestanden. Tatsächliches Artefakt zurückgeladen und
Prüfsumme/CRC/WindowsAMD64/VST3-Version/DEV sowie Source-/Datenbäume geprüft.
Download https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47412995646/artifacts/15884425738
Inneres ZIP Stromscore-v4.0-DEV-9c4022c-Windows-VST3.zip
SHA256 2a188ef0b531196b9ec1a4020b3758f4d8406e809de696d9e7590c1501c0d8ad
Originalnachweise docs/development/4.0/role-activity-audit/results/windows/

Keine weiteren Änderungen an CUSTOM-Motivik, Tonbindungen, Sequencern oder
Profilen. Das bestehende offizielle Release bleibt unangetastet.
Bericht docs/development/4.0/ROLE_DROPOUT_AUDIT.md
Höranleitung docs/development/4.0/TESTBUILD_ROLE_REENTRY.md
Danach Entwicklungsstopp zur Studio-One-Hörabnahme.

# Historisch: harmonische Reaktionsfähigkeit Schritt 1

4.12.2026. Branch `develop/musical-responsiveness-step1`. A separat `ba1a059`,
A+B qualifizierter Produkt-/Teststand `e407a07`, Messdaten-Zwischenstand `876e635`.
Nachfolgende Änderungen ausschließlich Dokumentation/Nachweise. Release4.0,
main, regulärer Releasezweig und Tags unberührt. Keine neue musikalische Funktion.

A verhindert unbeabsichtigte Zeitneustarts bei derselben Wendung. B schließt
neues Material über ein bereits etabliertes Grundton-/Bassfeld an, unter Nutzung
des vorhandenen Eintrittsindex und der harmonischen Uhr. Keine zufälligen oder
pauschal übernommenen Slots. Verfasste Bindungs-/Pedal-/Schichtobjekte behalten
ihre Voraussetzungen; CUSTOM-Einzelfall separat unverändert. Motivkern,
Stimmführungsverfahren, Sequencer, Profile, Instrumentengrenzen und GUI unverändert.

1.080 neue64-Takt-Läufe A/B/AB plus360 gesicherte Ausgangsläufe,72 weitere
Rasterkontrollen,24 CUSTOM-Streams exakt alt/neu,24 vollständige Produkt-Reproduktionen.
B statisch192/192 bytegleich; AB statisch192/192 gleich A. A184/192 gleich alt,
alle8 Änderungen mit realen identischen Fehlneustarts kausal dokumentiert.
Schnelle X-Fahrt: Slot0 Median Barry98,83→89,84%, Williams93,75→71,88%;
langsame Rechteckfahrt Barry93,75→69,14%, Williams83,98→68,75%.
Keine Quotenvorgabe. Lange Anfangsfelder und komplexe geschützte Objekte bleiben
teilweise beharrlich. Musikalische Qualität erst nach Anwender-Hörtest bewerten.

Lokal: Kernprüfung alle8 Stile/12 Tonarten/ungerade Takte/Swing/Blöcke/Seek/Loop,
12/12 tatsächliche Prozessorprüfungen einschließlich Live/Export,2/2 gezielte
Sequencer-/Übergangsprüfungen. Keine neue vollständige Linux-/Sanitizer-Abnahme.
Windows47383667139 für e407a07 SUCCESS:35/35 Tests,9/9LIVE,7/7Paket,pluginval8.
Tatsächliches Artefakt zurückgeladen, SHA256/CRC/WindowsAMD64/Version/DEV geprüft.

Download https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47383667139/artifacts/15868626468
Inneres ZIP Stromscore-v4.0-DEV-e407a07-Windows-VST3.zip
SHA256 4d9fe39a744ab1ad659cd50aaab4250bf4815e7a5f3aa93938be774fb9d15a61
Bericht docs/development/4.0/HARMONIC_RESPONSIVENESS_STEP1.md
Anleitung docs/development/4.0/TESTBUILD_HARMONIC_RESPONSIVENESS_STEP1.md
MIDI/Rohdaten/Prüfungen docs/development/4.0/responsiveness-step1/

Entwicklungsstopp. Keine weiteren Motive, Bindungsänderungen oder CUSTOM-Korrekturen
vor der praktischen musikalischen Abnahme beginnen.

# Historisch: Auftrag 15 technisch abgeschlossen – Entwicklungsstopp zur Hörabnahme

Branch `develop/stromscore-4.0`, Basis c59ccbd, Version4.0DEV. Auftrag vollständig
unter docs/development/4.0/auftrag15/REQUEST.md. Runtime-Zwischenstände8894562,
d20adcb,b5ca471; finaler gemeinsamer Quell-/Nachweiscommit2d03a89 ist gepusht.
Bericht: docs/development/4.0/IMPLEMENTATION_15.md. Finale lokale3/3+11/11,
79 Produktionspaare mit ausgeglichener Notenbilanz,33/36 normaleStreams sowie
8/8 stationäre128-Takt-Streams unverändert. Drei beabsichtigte normale Dark-Synth-
Zeitkorrekturen. CUSTOM vierWechselraster, tatsächliche LF/LB-Übernahme,
unveränderte Sequencer-Phase und Custom-Unruhe80–100 implementiert.
Nachweise/MIDI/PDF/Hashes unter auftrag15/validation. Keine weitere Musikfunktion.
Windows-Workflow47286385643 für2d03a89 mit dev_targeted/publish=false erfolgreich:
33/33gezielteTests,9/9LIVE,7/7Paketprüfer,pluginvalStrictness8 SUCCESS. Tatsächlich
hochgeladenes ZIP rückgeladen, CRC/Prüfsumme/x64/Version erneut geprüft.
Download https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47286385643/artifacts/15819150587
Inneres ZIP Stromscore-v4.0-DEV-2d03a89-Windows-VST3.zip
SHA2564fefd2f69eb8c9de16fa00ca644a94f3e4c1c480459bbf35d1b865c9c6a0b6d4
Ergebnis/Anleitung in docs/development/4.0/TESTBUILD_15.md, Originalnachweise unter
auftrag15/validation/windows. Nachfolgende Commits ausschließlich Doku/Nachweise,
Produkt-/Testquellbäume2d03a89 unverändert. KeinRelease/Tag/Partnerrepoeingriff.
Stopp zur Anwender-Hörabnahme; keine technische Prüfung als akustische Freigabe ausgeben.

## Historisch: Auftrag 13

Branch develop/stromscore-4.0. Basis f7ab04f; Auftrag12 durch Anwender positiv abgenommen.
Runtime0f2e78d, qualifizierter Produkt-/Teststande068db0, Windows-Buildf52f55f.
Erfolgreicher Lauf47192820231.
Download: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47192820231/artifacts/15768303237
Inneres ZIP: Stromscore-v4.0-DEV-f52f55f-Windows-VST3.zip
SHA256: b594ce6296a429a481b7954159f6cd9682e3cf785ea4c5fdf8443afe4b1f7243

CUSTOM JAM im vorhandenen Builder, geschützte EDIT-Bearbeitung, gleicher XY-
Produktionspfad, unabhängiger Parameter customUnruhe, eigene LIVE-Erweiterung
customUnrest (z unverändert), synchronisierte Hauptansicht. Zusätzliche Riss-/
Reibungsakzente nur geeignet und sicher; keine Materialidentitätswechsel.
ZURÜCK jetzt26 hoch/bündig, Breite140/orange Schrift/neutraler Hintergrund erhalten.

32/32+48/48 bytegleiche MIDI-Vergleiche zu f7ab04f,16 weitere normale Stile mit
ZusatzMAX unverändert.8/8 gezielte vorhandene lokale CTests,9/9 LIVE,2/2 finale
JAM-Prozessor-/GUI-Tests mit echter Wiedergabe/Übergang, beiden Themes/Skalierungen,
Register/Mute/Solo/Seek/Loop/Note-on/off, Zustand und tatsächlichem Export bestanden.
Windows32/32,9/9 LIVE,pluginval8 SUCCESS,7/7 Paketprüfer und ZIP/CRC/x64/Version.
Neuer nativer GUI-Test15,15s, vorhandener94,13s. Upload/API bestätigt; extra Cloud-
Rückdownload Forbidden. Keine lokale Zweitprüfung und keine komplette Linux-/
Sanitizer-Abnahme behauptet. Runtime/Tests/Daten/Tools identisch zum Windows-Build.

Bericht docs/development/4.0/IMPLEMENTATION_13.md; Download/Anleitung TESTBUILD_13.md.
Vollständige Nachweise unterauftrag13/validation. Keine weitere Entwicklung, kein
Release/Tag, kein Main-/Homepage-/Bundle-Eingriff. Version4.0DEV. Praktische
Anwenderabnahme von Auftrag13 steht aus; Ausdrucksautomatik aus Auftrag12 erhalten.

# Aktuell: Auftrag 12 technisch abgeschlossen – Entwicklungsstopp zur Hörabnahme

Branch develop/stromscore-4.0. Runtime-/Daten-/Teststand b64c6b4,
Windows-Build e68c412, erfolgreicher Lauf46985410299.
Download: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46985410299/artifacts/15664096640
Inneres ZIP: Stromscore-v4.0-DEV-e68c412-Windows-VST3.zip
SHA256: 479129acb52b09845e7464e5a28a9f8088e1a714235f2d364c391ccb061f42d3

Keine direkte Y-/Energie-/Velocity-CC-Grundwertkopplung; zwölf quellbelegte Gesten,
Noten/Phrasen getrennt, gebundene Fortführung ohne Amplitudenverlust, keine
unnötigen Akkord-Neueinblendungen; echte Pedale/kurze Artikulationen dürfen stabil bleiben.
Custom-ZURÜCK rechts in derselben Zeile, schmaler, orange Schrift/neutrales Panel.
32/32+48/48 exakte Notenregressionen, zehn echte stationäre32-Takt-A/B-Paare,
Kern-/Allokationsprüfung,8/8 gezielte lokale CTests, nativer GUI-Test und9/9 LIVE.
Windows30/30 gezielte CTests,9/9 LIVE,pluginval8 SUCCESS,7/7 Paketprüfer und
ZIP/CRC/x64/Version bestanden. Upload/API bestätigt. Extra Cloud-Rückdownload
Forbidden; keine lokale Zweitprüfung behauptet. Keine komplette Linux-/Sanitizer-Abnahme.

Bericht docs/development/4.0/IMPLEMENTATION_12.md, Download/Anleitung TESTBUILD_12.md.
Kurven, Notengates, ausgewählte Referenzen, Messbasis, MIDI-A/B und vollständige
CI-Protokolle unterauftrag12/validation. Source/Tests/Daten seit b64c6b4 unverändert.
Klangliche Anwenderabnahme steht aus. Keine weiteren Funktionen beginnen.
Version4.0DEV, kein Release/Tag, kein Main-/Homepage-/Bundle-Eingriff.

Die folgenden Abschnitte sind historische Übergaben.

# Aktuell: Auftrag 11 abgeschlossen – Windows-Hörabnahme

Branch develop/stromscore-4.0. Forschung5fbb591; Produkt-Sourcebe024c1,
Source-Tree56c79682603c0a5239e59ce4e3af0ba63d624ef7; Tests0f1f580.
Windows-Buildf981bfa: vollständiger Erfolg im Lauf46964661771.
Download: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46964661771/artifacts/15654671372
Inneres ZIP: Stromscore-v4.0-DEV-f981bfa-Windows-VST3.zip
SHA256: 66750c23f39e5735afcbddbe5b98485c9cc0e356abef8d767abc2bc58031f698

29/29 gezielte Windows-CTests,9/9 echte LIVE-Gruppen, pluginval Strictness8,
7/7 Paketprüfer, ZIP-Struktur/CRC/x64/Version bestanden. Nativer OS-GUItest mit
allen16 Kanal-Popups, Zustand, zwei Themes/Skalierungen und mehrsekündigem Custom-
Drag/Drop95,77s bestanden. Lokal17/17 Funktionsgruppen plus finaler nativer GUItest
und9/9 LIVE-Gruppen bestanden. 32/32 exakte Notenregressionen gegen74e7db5,
8 identische A/B-Notenströme und19 vollständige Rollenkurven archiviert.

Auftrag: docs/development/4.0/auftrag11/REQUEST.md.
Bericht: docs/development/4.0/IMPLEMENTATION_11.md.
Download/Installation/Höranleitung: docs/development/4.0/TESTBUILD_11.md.
Dauerhafte Originalprotokolle/Job-/Artefaktmetadaten und eigene Ergebnisdatei unter
auftrag11/validation/WINDOWS_*. Kein erneuter Grundlagen-/Architekturauftrag offen.
Paket ist im Windows-Runner geprüft, tatsächlicher Upload API-bestätigt. Zusätzliches
Cloud-Readback wurde vom signierten Artefaktspeicher mitForbidden abgewiesen;
kein zweiter lokaler Paket-Readback behauptet. GitHub-GET-Status nötigenfalls mit
?fresh=<timestamp> abrufen (sonst in dieser Cloud teilweise veraltete Cacheantworten).

Umgesetzt: musikalisch geplante CC-Stützpunkte statt enger Standardwelle,
getrennte Energie/Phrase/Artikulation, stabile Pedale/kurze Artikulationen,
gebundene Fortsetzung, Controller am tatsächlichen Einsatz. Bestehende eigene
Controller/Reset/Bereiche und gemeinsame Kanäle bleiben erhalten. CC-Callout bei
Kanal-Popup korrekt, Custom-Drag stabil, ID-basierte Merkliste, größere ZURÜCK-
Schaltfläche, Raster und UTF-8/Theme-Kontrast. Dichte, Noten, Harmonik, Vokabular,
Custom-Dateiformat/Identitäten und LIVE-Vertrag unverändert. Kein Partnerrepo geändert.

Version4.0 DEV. Kein Release/Tag, keine vollständige Linux-/Sanitizer-Abnahme.
Keine weiteren Funktionen beginnen. Entwicklungsstopp für Anwender-Hörabnahme.

Die folgenden Abschnitte sind historische Übergaben.

---

# Aktuell: STROMSCORE 4.0 DEV – gemeinsamer Windows-Testbuild 01–10

Entwicklungsstand `74e7db5` einschließlich Aufträge 01–10 bereitgestellt.
Windows-Buildcommit `8e496c0` verändert ausschließlich Workflow/Anleitung;
Source/Daten/Tests/Tools/CMake/VERSION sind exakt unverändert zu `74e7db5`.
Ausschließlich `develop/stromscore-4.0`. Keine Runtime-Korrektur nötig.

Windows-Lauf **46839548319 erfolgreich**: 28/28 gezielte CTest-Prüfungen,
9/9 tatsächliche Node↔Plugin-LIVE-Gruppen mit zwei Instanzen, pluginval Strictness 8,
7/7 Paketprüfer-Tests und Paketvalidierung. Der unverändert strenge vollständige
Swing-/Live-/Export-Vergleich ProcessorBassTransitions besteht jetzt auch Windows;
CC-Ausdruck und LIVE-Neutralität/Bedienung ebenfalls geprüft.

Download: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46839548319/artifacts/15583833267
Inneres ZIP: `Stromscore-v4.0-DEV-8e496c0-Windows-VST3.zip`.
SHA-256: `5d8664c4d6caabcc555e939b779c90b1dac6b9fb2ee76cab95fc1ef725864124`.
Artefakt bis 2027-01-01. Windows hat Struktur/CRC/AMD64/Version/Prüfsumme vor Upload
geprüft. Zusätzlicher lokaler Artefaktdownload durch Proxy-HTTP-CONNECT-403 zum
Azure-Blob-Host blockiert; keine zweite lokale ZIP-Nachprüfung behaupten.
CI-Protokolle und bestätigte API-Metadaten erfolgreich ausgelesen/archiviert.

Anleitung: `docs/development/4.0/TESTBUILD_10.md`; Qualifikation/Prüfprotokolle:
`docs/development/4.0/testbuild10/`. LIVE Standard AUS; MIDI/CC-Menü zur Freigabe.
Partner-/iPad-Integration weiterhin separat; Vertrag und Client aus Auftrag 10.

Version 4.0 DEV. Kein Release, kein Tag, keine Main-/Homepage-/Bundle-Eingriffe.
Keine neue Funktion, Architekturuntersuchung oder vollständige Linux-/Sanitizer-
Wiederholung. Nach Bereitstellung Entwicklungsstopp auf nächsten Auftrag warten.
Die folgenden Abschnitte sind historische Übergaben.

---

# Aktuell: STROMSCORE 4.0 DEV – Auftrag 10 abgeschlossen

Ausschließlich `develop/stromscore-4.0`, Basis `4753281`. Runtime-Commits `ba94f4c`
und **`9ee958e`**, Source-Baum `4356d49c2976fe41bfbe044a8032936a65630ebd`.
Datenkatalog unverändert. Die folgenden Abschnitte sind historische Übergaben.

Optionale echte bidirektionale LIVE-Pluginverbindung: Loopback-TCP/NDJSON
`stromscore.live/1`, Standard AUS, Freigabe/Instanzinfo im bestehenden MIDI/CC-Menü.
Pro Instanz eigener Port/Token, neue Sitzung je Verbindung, monotone Befehle,
TTL 750 ms, begrenzte Warteschlangen, kein Offline-Replay. APVTS und bestehende
ALT/BACK-/Custom-Wege; keine musikalischen Entscheidungsänderungen. Audio nur
fester read-only Snapshot in bestehender ValueMailbox; Netzwerk/JSON außerhalb.
Aktuelle Bedieneingaben, tatsächliche Audioübernahme und pending-Pläne getrennt;
exakte vorhandene Custom-Voronoi-Polygone, kohärente Dokumentrevisionen und
nachweisliche Feldherkunft. Keine erfundenen Regions-/Musikdaten.

Abschließend 9/9 Node-Ende-zu-Ende-Gruppen mit zwei tatsächlichen Prozessoren/Editor,
11/11 gezielte Prozessorgruppen, 8/8 vollständige MIDI-/CC-Neutralitätspaare mit
authentifiziertem Beobachter und Callback-Heapwächtern bestanden. 32/32 bytegleiche
40-Takt-Vergleiche zu Auftrag 09, insgesamt 100.333 Ereignisse. State/GUI/MIDI,
Custom-Geometrie/Feld-Umsortieren/Hold, ALT/BACK, TTL, Abbruch/Reconnect ohne Replay,
Instanztrennung, Stop/Seek/Loop und Notenbilanz erfasst.

Vertrag: `docs/development/4.0/LIVE_INTERFACE.md`; Bericht: `IMPLEMENTATION_10.md`
im selben Verzeichnis; Nachweise: `auftrag10/QUALIFICATION.json` und Einzeldateien.
Funktionsfähiger Node-Testclient: `tools/live/stromscore-client.mjs` mit README.
Partnerrepository nur gelesen (Commit `3a24b6bf9e733f6c04eb6a50c4cd21c6d260f51a`).
Dessen Adapter-/iPadintegration erfolgt dort separat; kein Simulatorfallback im
realen Betrieb. Reale Windows-/Studio-One-/iPad-Abnahme noch offen.

Kein vollständiger CI-/Windows-/Sanitizerzyklus, kein Installationspaket, kein
Release/Tag/Main-/Homepage-/Bundle-Eingriff. Version bleibt 4.0 DEV.
Auftrag 10 beenden; keine weiteren Entwicklungsaufträge eigenständig beginnen.

---

# Aktuell: STROMSCORE 4.0 DEV – Auftrag 09 abgeschlossen

Ausschließlich `/workspace/work/stromscore-final`, `develop/stromscore-4.0`.
Basis `aa1c7d3`; Runtime-Commit **`3d5cf2b`**, Source-Baum
`ef3e847e750a6d22734826f4f7d80b664c418edf`. Datenkatalog unverändert.
Die nachfolgenden Abschnitte sind historische Übergaben.

Die vorhandene CC-Automatik durch gespielte Rollen-/Noten-/Phrasengesten ersetzt:
unterschiedliche Dynamik-/Ausdrucksfunktionen, statische Pedale, kurze Artikulationen,
Legato, harmonischer Farbhinweis, Kanalaggregation und begrenzte Änderungen.
Keine periodischen/globalen Y-Kurven, kein Dichte-Lautstärkefaktor. Eigenständige
CC-Abtastung ohne zusätzliche Notenplanung; die alte CC-Raster-Sonderbedingung entfällt.
CC-Konfiguration, Projektformat, Benutzerbereiche, Ein-/Ausschalter und Anzeige erhalten.
Einmaliger Reset auf127 merkt alle bisherigen eigenen IDs/Kanäle, auch nach Umbelegung;
keine fremden IDs/CC121 und danach keine automatische CC-Ausgabe im ausgeschalteten Zustand.

Der konkrete 08-Swing-/Echo-Lebensdauerfehler ist behoben: nominales Figurenende durfte
nicht vor ihrem geswingten ersten Ton den Plan löschen. Vollständiger unveränderter
ProcessorBassTransitions-Vergleich jetzt12/12Fälle bestanden. 480/512 Samples liefern
beide1598statt zuvor1596/1598 Ereignisse; fehlendes Tupfer-Note-on/off-Paar wiederhergestellt.

12/12 unterschiedliche gezielte Prüfgruppen bestanden.16/16 bytegleiche CC-AUS-
Referenzfassungen (acht Stile, statisch/Fahrt, je40Takte); actual notes+CC Live-/Export,
CUSTOM, State/Instanzen, Zuordnungen/Bereiche/Reset, geteilte Kanäle, Dichte/Hold/ALT/BACK,
3/8/5/8/7/8, Stop/Loop und Heapwächter erfasst. Kein Vollzyklus/Windows-/Sanitizerpaket.
Sechs zurückgelesene A/B-SMFs aus echter Engineausgabe. Bericht
`docs/development/4.0/IMPLEMENTATION_09.md`, Nachweise/MIDIs unter `auftrag09/`.
Musikalische Anwenderabnahme offen; Patchantwort und tatsächliche Klangbalance hören.

Version4.0DEV; kein Release/Tag/Main-/Homepage-Eingriff. Keine neuen Funktionen oder
weiteren Entwicklungsaufträge beginnen. Auftrag10 – STROMSCHLAG LIVE bleibt separat.

---

# Aktuell: STROMSCORE 4.0 DEV – Auftrag 08 abgeschlossen

Ausschließlich `/workspace/work/stromscore-final`, `develop/stromscore-4.0`. Basis `d6d4e29`, Runtime-Commits `12a1aba`, `27215c2`, abschließend **`79bd7ea`**. Source-Baum **`c968dd4a5a0b8b93431a96730f6ec396c121d5a5`**. Die nachfolgenden Abschnitte sind historische Übergaben; maßgeblich ist dieser oberste Abschnitt.

MERKEN erfasst physisch beigetragenes Kernmaterial; zwölf kürzlich gehörte Materialfamilien. Portable musikalische Werte mit konkreter Harmonik/Farben, Figurenreferenzen, abgeschlossenen Motiven und musikalischem Quellkontext, keine Parameterpreset-/MIDI-Loop-Sammlung oder Generatorabbilder. Aufnahme ohne mutierende Auswahlabfragen. Ein stummer Import allein gilt nicht als gehörte Musik.

CUSTOM ist zusätzliche GUI-Auswahl und nutzt intern den vorhandenen gemeinsamen Generator und acht Herkunftsstile. Separater Builder: wählen, hinzufügen, benennen, frei verschieben, entfernen, automatisch verteilen/manuelle Positionen bewahren, mehrere Felder und Dateiaustausch. Neue Punkte sind zunächst automatisch verteilbar; Ziehen markiert manuelle Platzierung. Feldadresse und musikalische Identität getrennt. Tatsächliche Voronoi-Einflussbereiche; keine zufällige Favoritenvermischung.

UNRUHE, DICHTE, Tonart/Tempo, Mute/Solo, manuelle Entscheidungen und Instrumentengrenzen erhalten. Übergabe nach tatsächlich begonnenen Figuren und am Takt; vorhandene Ownership/Dispatcher. Identische Grundlagen können weiterliegen. HARMONIE HALTEN bindet im Custom-Feld die ganze Spielart; ihr Material wird auch bei anders positioniertem Zeiger zuverlässig im Projekt wiederhergestellt. ALTERNATIVE/ZURÜCK verändern keine gespeicherten Favoriten. Bei Seek keine vergangenen Motivfenster als Wartezeit übernehmen.

Format `.stromscore-field`, Schema1/960PPQ. Projekt enthält Bibliothek/aktive Auswahl und gegebenenfalls gehaltene Spielart. Validierung/Dateioperationen außerhalb des Audiothreads, atomarer Leserbesitz für unveränderliche Dokumente; keine neuen Callback-Allokationen/Dateioperationen/blockierenden Sperren. Maschinenlesbare JSON-Feldbeschreibung vorhanden, keine Netzwerkverbindung.

**Prüfungen:** sechs gezielte Gruppen bestanden (Kern/Custom-Prozessor/Stilzustand/Dichte+Hold/ALT+BACK/bestehende GUI),64/64 bytegleiche normale MIDI-/CC-Renderings gegen07. Acht tatsächliche Stile, zwölf Tonarten,3/8/5/8/7/8,97/120/143.5BPM, Positionierung, Source-Kontext, Motive, eigene Akkorde/manuelle Figuren, State/Datei/Instanzen, stummer Import, Callback-Heapwächter, Notenbilanz, tatsächliche Noten+CC-Live-/Exportgleichheit einschließlich Custom-Fahrt, beide Themes und echte Builderaktionen geprüft. Custom-Seekfehler reproduziert (altes Fenster bisTick23040 nach Sprung aufTick1920), gezielt korrigiert und regressionsgeprüft.

Grenzen: keine eingefrorene musikalische Vorgeschichte/kein alter MIDI-Loop; nur abgeschlossene Motive werden als vollständig gespeichert. Lange Figuren können die Übergabe verzögern. Katalogkompatible Referenzen notwendig; keine stille Ersatzmusik bei ungültigen Dateien. Dichte-/Instrumenten-/Benutzergrenzen können Bestandteile pausieren lassen. Bei gebrochenen Samplegrenzen maximal ein Sample Rundungsabweichung bereits im unveränderten `d6d4e29` nachgewiesen; keine globale Scheduleränderung dafür. Keine automatische kollisionsfreie Beschriftung sehr dichter Felder. Musikalische Anwenderabnahme bleibt offen.

Bericht `docs/development/4.0/IMPLEMENTATION_08.md`, Format `auftrag08/FORMAT.md`, Prüfnachweis `auftrag08/QUALIFICATION.json`, Screenshots und tatsächliches Austauschfeld unter `auftrag08/validation/`.

**Verbindlich:** nur gezielte lokale Prüfungen; keine vollständigen Linux-/Windows-/Sanitizerzyklen, kein Installationspaket, kein Release/Tag/Main-/Homepage-/Bundle-Eingriff. Umfassende Prüfungen erst am ausdrücklich beauftragten Meilenstein. Auftrag08 beenden; Expression, Remote und sonstige Folgefunktionen nicht eigenständig beginnen.

---

# Aktuell: STROMSCORE 4.0 DEV – Auftrag 07 abgeschlossen

Repository `/workspace/work/stromscore-final`, ausschließlich `develop/stromscore-4.0`. Basis `d09c358`. Runtime-Commits `9fb16f5`, `1efb03e`, final **`f54236d`**. Bericht `docs/development/4.0/IMPLEMENTATION_07.md`, exakter Prüfstand `auftrag07/QUALIFICATION.json`, MIDI/Messdaten im selben Bereich.

DICHTE ersetzt die bisherige Arbeitsbezeichnung PRÄSENZ. Ein globaler automatisierbarer APVTS-Parameter `dichte`, Bereich0–1, Standard1 (=100%). Exakte frühere ABWECHSLUNG-Position; beide Themes, TAKT/SWING und208×208 unverändert. Im Projektzustand und Export enthalten. Keine weiteren Regler oder Modi.

Musik: 100% bleibt die bisherige vollständige Ausgabe. Niedrige Dichte entscheidet über vollständige vorhandene Einheiten statt über einzelne Noten oder Lautstärke. Keine Skalierung von Y, Velocity, CC1/CC11. Notwendige Harmonik/Komponenten/Bindungen/Pedale erhalten; explizite Spielweisen/Solo/positive Rollenentscheidungen haben Vorrang. Bestehende Sequencer-/Gruppen-/Bass-/Motivzyklen und reale Standard-Arpeggio-Konturen respektiert. Lange Akkorde bilden keinen beliebig langen Arpeggio-Dichteblock. Bei Seek keine alte100%-Weiterlaufzusage. Quellen, Profilgewichte, Vokabulare und MIDI-Ausgangsstruktur unverändert.

Prüfstand: drei abschließende gezielte Gruppen bestanden (`CompositionDensity`, `CompositionDensityMaximum`, `ProcessorDensity`), zusätzlich unveränderte bestandene100%-HarmonyLock-/Alternative- und tatsächliche GUI-Prüfung beider Themes wiederverwendet. **Kein neuer vollständiger Prüflauf behauptet.** 32/32 bytegleiche100%-MIDI/CC-Vergleiche gegen d09c358;128 echte16-Takt-Fassungen bei0/25/60/100% in acht Stilen,32MIDI-Hördateien. MaximaleY/Z beiD0, tatsächliche vollständige Motivwiederkehr/Originalidentität, gebrochene Polychord-Komponenten, Dichteautomation,128/1024 Samples,3/8/5/8/7/8, Loop/Seek/Stop, manuelle Vorgaben/Registernoten/Heapwächter, State/Instanzen/ALT/BACK/Lock und echte Noten+CC-Live-/Exportgleichheit geprüft.

Bekannte Grenzen: keine lineare Noten-/Rollenquote; komplexe notwendige Klangobjekte und manuelle Entscheidungen begrenzen die Reduktion. Dichteänderungen warten auf vollständige musikalische Einheiten; kein Not-Aus. Freie Entwicklung aus tatsächlich gehörtem Verlauf bleibt aktiv. Kalte Seek-Vorgeschichte und kleine Blockbudgets unverändert; keine neue harte Echtzeitgarantie. Musikalische Anwenderabnahme und gebündelte Plattformqualifikation offen.

Verbindlicher Entwicklungsrhythmus: gezielte lokale Prüfungen, sichere Git-Stände; **keine vollständigen CI-/Windows-/Sanitizerzyklen und keine Installationspakete ohne ausdrücklich beauftragten gemeinsamen Meilenstein**. Kein Release, kein Tag, keine Main-/Homepage-/Bundle-Eingriffe. Vorhandenes06A-Windows-Paket enthält weder06B noch07.

**Auftrag 07 beenden. Bereit für Auftrag 08 – MERKEN und Custom Style Builder; noch nicht beginnen.** Auch Expression/Remote und andere Folgefunktionen nicht eigenständig implementieren.

---

# Aktuell: STROMSCORE 4.0 DEV – Auftrag 05 technisch abgeschlossen

Ausschließlich `develop/stromscore-4.0`. Geprüfter Produktcommit `359f73c7bb81fc1b0d113b663085e68e13a149f0`, Source-Baum `78ad014ae33452fa3c4ea5abf99272cd622645e8`. Spätere Commits sind Test-/Dokumentationsnachweise bei unverändertem Source-/Daten-/CMake-/Workflowstand. Kein Release/Tag/Main-/Homepage-/Bundle-Eingriff. Bericht: `docs/development/4.0/IMPLEMENTATION_05.md`, exakter Prüfnachweis: `auftrag05/QUALIFICATION.json`.

Abgeschlossen:
- Linux `46660066428`: 80/80 eindeutige Kernprüfungen ASan/UBSan, vier disjunkte Gruppen; alle Inventare und JUnit-Ergebnisse heruntergeladen/abgeglichen, keine Auslassung oder Doppelzählung. Tatsächlicher Prozessor 26/26 Release +26/26 ASan/UBSan.
- Windows `46660072700`: 84/84, pluginval Strictness 8 SUCCESS, Paketprüfung. Installations-ZIP heruntergeladen, SHA-256/CRC/PE-x64/4.0-DEV geprüft. Download: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46660072700/artifacts/15496700840 . Inneres ZIP `Stromscore-v4.0-Windows-VST3.zip`, SHA-256 `f62d6c2a4284346de0f88fb20a6b49fe79e719493824655f84b18ddef81885a5`, Artefakt 30 Tage verfügbar.
- Lokal 4/4 neue Kerngruppen, 26/26 Prozessor, 736/736 geordnete Note-/CC-Vergleiche ohne neue Bedienung exakt gleich zu `fa3da47`. Zusätzliche tatsächlich ausgeführte Loop-/Seek-/Stop-Neustart-Vergleiche aller acht Stile bei 128/1024 Samples und Swing bestehen Release sowie ASan/UBSan. Linux-VST3 gebaut. Beide GUI-Themes visuell geprüft; XYZ 208 × 208.
- 24/24 kontinuierliche 64-Takt-A/B-Paare mit realen Material-/MIDI-Unterschieden. 71/72 ALT und 36/48 BACK angenommen; Ablehnungen ehrlich, keine erzwungene Mindestaktivität. Hörarchiv: 48 vollständige MIDI-Dateien plus deutsche Anleitung/konkrete Notenbeispiele in `auftrag05/midi/ALTERNATIVE_AB_MIDI.zip`. Experten-Materialstichprobe: 128 × 64 Takte; Grenzen explizit dokumentiert.

Implementierung: explizite stabile Materialrezepte, höchstens acht Vorschläge / 2048 Einheiten auf instanzeigenem Hilfsthread, feste musikalische Übernahme; keine neue Zufallszahl als Auswahl. Inhalt und tatsächlich ausgeführte Tonklassen-/Rhythmus-/Gateunterschiede müssen passen; Velocity/Kanal/Oktave/Alias/ungehörter Plan allein genügen nicht. Keine Audio-Proberenderings, neuen Audio-Heapallokationen oder wartenden Audio-Sperren. Sichere Wertmailboxen; keine GUI-Abfrage der Engine-Thread-API. Unveränderte Quellen/Phasen, Motivgedächtnis und unabhängige Pedalbesitzer erhalten. Nicht angeforderte Quellen werden nicht gelöscht. MSVC-GUI-Capture-Fix im Produktcommit; erster gescheiterter Windows-Lauf ist als verworfen dokumentiert.

Verlauf acht tatsächlich beschlossene Vorgänger, 16 jüngste Fingerprints; natürliche Entwicklung separat. BACK an aktueller Position/unter aktuellen Vorgaben, kein Rewind/keine Rekonstruktion alter MIDI- oder Motivcursor. Strenges zweitaktiges Nachweisfenster kann aktuell äquivalente/erst später hörbar unterschiedliche Rückkehr ablehnen. Späte Ergebnisse ausdrücklich verworfen; Offlinevergleich wartet nur außerhalb der Callbacks. Keine unter beliebiger OS-Last garantierte rechtzeitige Alternative. Projekt speichert aktuelle Idee, Verlauf nur Sitzung. Export wie bisher frische Szene mit aktueller Idee, kein Mitschnitt historischer Bedienung. Harmoniepräsentation begrenzt, danach natürliche Entwicklung; kein dauerhafter Harmony Lock.

Experten-Variation hinter „…“ bleibt: vollständiger Ersatz der 16 Variationsentscheidungen nicht bewiesen, Originalmotive werden nicht automatisch ausgetauscht, kein Repertoire entfernt. Abwechslung/natürliche automatische Vielfalt nicht überarbeitet. Callback-Messung trennt Übergabe und Generator; weiterhin einzelne Budgetüberschreitungen bei 64/128 Samples, keine harte Echtzeitgarantie. Quellen/Belege/Tools im Repository gesichert.

**Entwicklungsstopp.** Praktische musikalische Hörabnahme für Auftrag 05 steht aus; Auftrag 03 bleibt ebenfalls ohne abschließende Hörabnahme. Keine Implementierung intelligenter Abwechslung, Harmony Lock, Präsenz, Favoriten, Custom-Feld, Remote oder anderer Folgepakete ohne nächsten Auftrag.

---

# Aktuell: STROMSCORE 4.0 DEV – Auftrag 04 technisch abgeschlossen

Produktquellstand `3c93d0a9c2d8543b27e9cb7ad989a3c81bf7e955`, Source-Baum `6b3e57d11e61db65ece2d31e1d4f9e6cbc5325dd`, eingefroren. Referenz `4c63314` / Produkt aus Auftrag 03 `2492ea7`. Engine-Thread-API `Generator::musicalState()` beschreibt getrennt musikalische Identität, Entwicklung, vorhandene Ausführungsansprüche und tatsächliche Kern-MIDI-Beiträge. Keine neue musikalische Auswahl, GUI, Parallelengine oder Notenverwaltung. Keine Rohzeiger im Snapshot; keine automatische Kopie der 22184 Bytes je leerem Audioblock.

Vollständig geprüft:
- CI `46628630951` auf genau `3c93d0a` erfolgreich: 76/76 eindeutige Kernprüfungen ASan/UBSan in vier disjunkten Gruppen, Prozessor 24/24 Release und 24/24 ASan/UBSan. JUnit-Ergebnisse/Inventare heruntergeladen und abgeglichen; keine Kernprüfung ausgelassen.
- Strikter Vorher/Nachher-Vergleich gegen Auftrag 03 `4c63314`, lokal und instrumentiert: 736/736 vollständige geordnete Note-/Controllerströme identisch. Keine Ausnahme für Dark-Synth-Bassübergänge.
- 24×128-Takt-Produktionsverläufe (acht Stile, statisch/langsam/schnell) unverändert; Quellen-, Motiv-, Plan-/Beitragsbeispiele bis Takt 127.
- Lokal 26/26 Prozessor-/Bass-/Zustandsprüfungen, neue Lebenszyklus-/Quellen-/Ownership-/Getter-Tests und Linux-VST3 bestanden. Zustand je Instanz, keine neuen Audio-Thread-Allokationen oder blockierenden Synchronisierungen.

Bericht: `docs/development/4.0/IMPLEMENTATION_04.md`. Nachweise: `auftrag04/QUALIFICATION.json`, `REGRESSION.json`, `TRACE_SUMMARY.json`, `validation/`. Der neue Snapshot beschreibt Generator-MIDI, nicht unbekannte externe Patches oder eine zusätzliche akustische/endgültige Host-MIDI-Bestätigung. Kein vollständiges Wiederherstellungsformat/Retrospektivpuffer; diese und weitere Grenzen sind explizit dokumentiert. Empfehlung für Auftrag 05 Alternative/Zurück ist ausschließlich Planung.

**Entwicklungsstopp: auf nächsten Auftrag warten.** Keine Umsetzung von Alternative, Zurück, Harmony Lock, Präsenz, Merken, Custom, Remote oder weiteren Folgefunktionen. Version 4.0 DEV. Kein neuer Windows-Hörtestbuild angefordert oder erstellt; Auftrag 04 hat keine hörbare Produktänderung. Auftrag 03 wartet weiterhin auf die praktische Hörabnahme. Nur Entwicklungsbranch `develop/stromscore-4.0`; kein Release, Tag, Main-, Homepage- oder Bundle-Eingriff.

---

# Aktuell: STROMSCORE 4.0 DEV – Auftrag 03 technisch abgeschlossen

Produktquellstand `2492ea76ba405716977237b674b869636b31ec79`, Source-Baum `753b072de645aa9333beae0f11e803f4f6fcbbbb`. Ausschließlich `develop/stromscore-4.0`, vollständig gepusht. Begrenzte gemeinsame Bassübergabsicht, zunächst nur Dark Synth Auto-Bass. Andere Stile/Rollen, Bibliothek, Harmonieauswahl, Gewichte, Motive und GUI erhalten. Kein Folgepaket implementiert.

Prüfungen abgeschlossen:
- Windows `46610994758` auf Produktcommit `2492ea7`: 77/77, pluginval Strictness 8 SUCCESS, Hersteller-/Versions-/Paketprüfung bestanden. Installations-ZIP heruntergeladen, SHA-256, CRC, PE-x64 und Kennzeichnung 4.0 DEV geprüft.
- Linux `46614925338` auf Testcommit `9b53a2e`: gesamte Suite erfolgreich, 74/74 eindeutige Kernprüfungen ASan/UBSan in vier disjunkten Gruppen, Prozessor 24/24 Release und 24/24 ASan/UBSan. Inventare und JUnit-Ergebnisse abgeglichen, keine Kernprüfung ausgelassen. Source, Daten, C++-Tests, Tools und CMake identisch zum Windows-Produktstand.
- Lokal 25/25 sowie gezielter ASan/UBSan und Linux-VST3 bestanden. 135/135 statische/andere Stil-MIDI-Regressionen unverändert. Vollständiger 736-Fall-Stilvergleich lokal und instrumentiert: 728 bytegleiche + acht beabsichtigte reine Dark-Synth-Bassänderungen. Veraltete Bytegleichheitsanforderung für genau diese Übergänge korrigiert, keine Produktänderung deswegen.

Windows-Download: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46610994758/artifacts/15469790071
Inneres ZIP: `Stromscore-v4.0-Windows-VST3.zip`, SHA-256 `c91e76425c29c2855880ddb7d9a29bb770db58e908581c1b373ecb079f92811e`. GitHub-Artefakt 30 Tage verfügbar. Vollständige Prüfnachweise und Bericht: `docs/development/4.0/IMPLEMENTATION_03.md`, `auftrag03/QUALIFICATION.json`, `auftrag03/validation/`. Drei vollständige 64-Takt-A/B-Paare und deutsche Höranleitung in `auftrag03/MIDI_AB.zip`.

Praktische musikalische Hörabnahme steht aus. Keine Garantie kontinuierlicher Bassaktivität, keine Rekonstruktion beliebiger vergangener XYZ-Fahrten bei kaltem Seek. Manual/Mute/Solo/Follow/Register/Sicherheitsregeln sowie unabhängige Pedalbesitzer behalten Vorrang. Beabsichtigte Änderungen und Grenzen sind im Bericht konkret dokumentiert. Kein Release, kein Tag, keine Main-/Homepage-/Bundle-Änderung. **Entwicklungsstopp: auf praktische Hörabnahme/nächsten Auftrag warten.**

---

# STROMSCORE 4.0 DEV – Auftrag 01

Entwicklung ausschließlich auf `develop/stromscore-4.0`. Referenz v3.0/fd8df90, main und 3.0-Release unverändert. Achtteilige Stilauswahl implementiert, bisherige Genre-Buttons entfernt. Die vollständige Pop/Rock-Strategie wird über Stil-ID 7 aufgerufen. Alte IDs 0–6 bleiben erhalten; 3.0-State wird einmalig migriert. Alte Host-Automationsspuren erfordern gegebenenfalls manuelle Zuordnung; Details unter docs/development/4.0/IMPLEMENTATION_01.md.

736 geordnete Engine-MIDI-Vergleiche zu v3.0 bytegleich, 240 tatsächliche Prozessor-Digests ebenfalls gleich. 12 Datenpfadtests und 14 Legacy-Importfälle/acht Stil-Roundtrips bestanden. Lokaler Hauptprozessor-Test bestanden; alle drei zunächst mangels X11-Display nicht gestarteten GUI-Fälle bestehen nach Bereitstellung von Xvfb. CI: Windows 46584625378 und Linux/Sanitizer 46584630864. Beide CI-Läufe erfolgreich: Windows 75/75 + pluginval 8; Linux Kern-ASan/UBSan 73/73 und Prozessor 23/23 regulär + 23/23 instrumentiert. Windows-ZIP heruntergeladen, Version 4.0 DEV und Integrität geprüft. Praktische Anwenderabnahme steht noch aus.

Masterplan mit sämtlichen zukünftigen Paketen A–J: docs/development/4.0/MASTERPLAN.md. Keines davon implementieren. Kein Release, kein Tag, keine Main-/Homepage-/Bundle-Änderung. Auftrag 01 technisch abgeschlossen; auf praktische Anwenderabnahme und nächsten Auftrag warten. Download und Grenzen: docs/development/4.0/IMPLEMENTATION_01.md.

---

## Historischer Abschluss 3.0

# STROMSCORE 3.0 – fortgesetzter Abschlussstand

Die ursprüngliche Sicherung bleibt unverändert auf `rescue/stromscore-3.0-20261129`, Commit `ee9e09a`, einschließlich ihrer ursprünglichen HANDOVER.md.

Aktuelle Konsolidierung: `production/stromscore-3.0-final`; Produktquellstand `a854833`. Version verbindlich 3.0. Musikalische Referenz `5ed30a1`, Dokumentation `ce7ffeb`. Keine musikalischen Erweiterungen.

Die geretteten Korrekturen für gemeinsame Musik-/Keyboard-/Einzeltonnoten und den Editor-Callout-Use-after-free sind erhalten. Die Release-Vorbereitung aus main ist übernommen. Originaler schmutziger Entwicklungs-Arbeitsbaum wurde nicht überschrieben.

- Windows 46296888577: 74/74, pluginval 8 und Paketprüfung bestanden.
- Linux 46296885901: Prozessor 22/22 Release und 22/22 ASan/UBSan, instrumentierter Kern zunächst 70/72, nach vollständigem Nachlauf 72/72.
- Zwei historische Vergleiche waren durch O2-Referenz gegen O1-Prüfprogramm unter GCC 15.2 nicht gleichartig. Beide eingegrenzten Fälle stimmen bei gleicher Optimierung alt/neu überein. Vollständiger korrigierter Nachlauf 46300999613 bestanden: beide Tests erfolgreich, ASan/UBSan unverändert aktiv. Alle 72 eindeutigen Kernprüfungen abgedeckt.
- 1.831 Generatorvergleiche und 240 Prozessor-Prüfsummen gegen musikalische Referenz identisch.
- Isolierte Performance-Matrix abgeschlossen; seltene CPU-Spitzen nicht kausal vollständig erklärt, keine spekulative Runtime-Änderung. Für Studio-One-Abnahme zunächst 1024 Samples.
- Historischer Studio-One-Absturz und damalige Range-/Patchbeobachtungen mangels Original-Hostdaten nicht kausal zugeordnet. Nachgewiesener eigener Lebensdauerfehler ist behoben, aber nicht zur historischen Ursache umetikettiert.

Dauerhafte Einzelheiten: `docs/production/3.0/TECHNICAL_REVIEW.md`, `PERFORMANCE.md`, `CONTINUATION.md`, `validation/`. Version 3.0 ist nach ausdrücklicher Anwenderfreigabe veröffentlicht; Tag `v3.0` zeigt auf `fd8df90`. Technische Prüfungen abgeschlossen. Windows-Installationssatz und exakte Prüfnachweise sind in `docs/production/3.0/QUALIFICATION.json` verlinkt. Keine zusätzlichen Funktionen entwickeln.

## Veröffentlichung abgeschlossen

[Release](https://github.com/StromschlagProductions/Stromscore-vst/releases/tag/v3.0) · [Windows-Download](https://github.com/StromschlagProductions/Stromscore-vst/releases/download/v3.0/Stromscore-v3.0-Windows-VST3.zip). Beide Veröffentlichungsworkflows erfolgreich; öffentliches ZIP heruntergeladen, SHA-256 und Tag geprüft. Details: `docs/production/3.0/PUBLICATION.json`. Homepage und Gesamtbundle unverändert; bestehende Ausschlussregeln bestätigt. Keine Runtime-, GUI- oder musikalischen Änderungen im Veröffentlichungsauftrag.
