# Aktuell: STROMSCORE 4.0 DEV – Auftrag 06A in Arbeit

Aktiver neuer Auftrag: `docs/development/4.0/auftrag06A/REQUEST.md`; Referenz `aa93e9c`, Produkt05 `359f73c`. Nur `develop/stromscore-4.0`. Der Entwicklungsstopp von05 unten ist historisch und durch06A aufgehoben. Kein Release/Tag/Main-/Homepage-/Bundle-Eingriff, keine Folgefunktionen.

Schritt1 separat lokalcommittet: `5c31c9c`, BACK benötigt keinen neuen hörbaren Zweitakt-Unterschied mehr, tatsächliche Zulassung bleibt verbindlich. ALT unverändert streng. Gezielte Lebenszyklusprüfung bestanden.

Neue gemeinsame Materialauswahl vorhanden (Zwischenstand, nicht final qualifiziert): `MaterialDevelopment.h`/`DevelopmentAdapter.h`,64 begrenzte tatsächliche Inhalts-/Nutzungseinträge je Instanz, keine Kataloggrenze. Physische Beiträge aus bestehender AdmissionReceipt melden Verwendung; ungehörte Pläne zählen nicht. Harmonie- und Begleitrezepte bleiben getrennt; Alias-IDs kaufen keine zusätzlichen Auswahlchancen, unterschiedliche vorhandene Begleitrezepte bei gleicher Harmonik bleiben unterscheidbar. Materialwahl an bestehenden Grenzen, maximal18% Wiederverwendungsabschlag innerhalb unveränderter Eignungsräume, gemeinsame Policy. Stock-Bass/ARP phrasenweise gecacht, Williams-Rhythmus ganze bestehende Zweitaktzellen; Quellen-/Sequencer-/Ereignispräferenzen erst nach bestehenden Fitprüfungen. Keine ständige Suche/Hilfsthreadarbeit im normalen Ablauf. Laufende passende Sequencer behalten ihre Lebensdauer; Motive werden nicht automatisch ausgetauscht.

Settings `automaticDevelopment=false` bleibt expliziter Kern-Diagnosestandard für alte Auswahlvergleiche; tatsächlicher Prozessor startet mit `automaticMaterial=true`. Bestehendes Expertenmenü kann Automatik oder bisherige Variation wählen. Kein neuer kreativer Parameter; bool wird als Projektproperty gespeichert. GUI-/State-/Preview-Übergabe erhält kohärente Wertansicht einschließlich Auswahlmodus; kein Rückgriff auf veraltete Autoidee beim unmittelbaren Speichern eines Expertenpresets. Kleine passende XYZ-Bewegungen dürfen explizite Ideen behalten; Beibehaltung .5 relativer Eignung von strikter Neuaufnahme getrennt.

Vorprüfungen: vier Development-Kerngruppen bestanden (Gedächtnis, deterministische statische/langsame/schnelle Verläufe,12 Tonarten/Instrumenten-/manuelle Vorgaben,ungerade Takte,Seek/Loop/Stop,128/1024); keine Callback-Allokation, ausgeglichene Noten. Alternative-Lifecycle mit Automatik bei allen8Stilen/128 vs1024 bestanden. Vorläufig Prozessor25/26 bestanden; einziger Fehler war ein absichtlich per altem Variationshash konstruierter Interlock-Test. Dieser Fall und die exakte alte pick()-GUI-Bindung nun ausdrücklich im Diagnosemodus, harte Assertions bleiben. Korrigierter Haupttest besteht. Neue Mode-State- und Alternative/Live-/Exportprüfungen2/2 bestehen. Nach letzter rein inhaltsbezogener Fingerprint-Ergänzung müssen Prozessor und finale Kerngruppen noch einmal qualifiziert werden.

Vergleichswerkzeuge: `tools/development_probe.cpp`, `scripts/analyze_development.py`. Gefrorene Referenz-Source aus aa93e9c unter `/tmp/stromscore-06-reference/Source`. Lokaler Build `/workspace/work/stromscore-4-build`, CMake/CTest `/workspace/work/build-tools/cmake/data/bin`, sysroot-Wrapper `/tmp/stromscore4-build-env.sh`. Kernel-Probe direkt -O2/-DNDEBUG kompilierbar. GUI-Tests über `scripts/headless_realtime.py`/Xvfb99.

Explorative Analyse in `auftrag06A/analysis/`:256 Vorher/Nachher-Renderings einschließlich128Takt-Langläufen,128 Expertenläufe,64 kurze Diagnose-Renderings exakt zur Referenz. Noch NICHT finaler Nachweis des letzten Quellstands. Roharchiv enthält wegen inzwischen korrigiertem Dateinamensfehler doppelte pool50-Namen; nach Quellfrost mit korrigiertem Skript neu erzeugen, nicht so ausliefern. Compileroptionen des ersten Vorher/Nachher-Probes verschieden; Performancewerte daraus NICHT als fairen Vergleich ausgeben. Einmaliger100ms-DarkSynth-Wert im instrumentierten Ausgabeprozess wurde beim isolierten -O2/-DNDEBUG-128Takt-Nachlauf nicht reproduziert (dort max1,02ms). Noch matched/repeated Matrix64/128/256/512/1024 gegen05, inklusive exakter Diagnose- und manueller Gleichklangkontrolle, durchführen. Keine spekulative Runtime-Reparatur.

Umfang ehrlich begrenzen: ABWECHSLUNG bestimmt weiterhin harmonischen Kandidatenraum, bleibt vorläufig sichtbar. Einige Ausführungs-/Stimmführungs-/Langzeit- und Motivzugänge sind noch nicht vollständig autonom ersetzt. Expertenzugriffe bleiben; keine erzwungene volle Ablösung durch größeren Pool/feste10%-Konstante oder rotierende Variation. Vorhandene natürliche Grenzen/Strategien und Motivspeicher bleiben; keine neue vollständige Identitäts-/Formgrammatik behaupten. Funktionierenden musikalisch geprüften Zwischenstand gemäß Auftrag abschließen, verbleibende Schritte konkret dokumentieren.

Noch erledigen: finale Tests/ggf.nur nachgewiesene Fehler; fairer zusätzlicher CPU-Aufwand; qualifizierte A/B-Rohdaten/MIDI und Material-/Phrasierungsbericht; angemessene volle Regressionen einschließlich Diagnosepfad und realem Standardprozessor; Sanitizer, Linux-VST3, Windows/pluginval8/Paket; Produktquellstand einfrieren, Zwischenstände sichern/pushen, technischen Abschluss und direkten geprüften Windows4.0-DEV-Link liefern. Keine Follow-up-Funktionen eigenständig anfangen.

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
