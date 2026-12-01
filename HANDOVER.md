# Aktuell: STROMSCORE 4.0 DEV – Auftrag 04 in technischer Qualifikation

Referenz `4c63314` / Produkt `2492ea7`. Source-Metadatenmodell implementiert, keine musikalische Verhaltensänderung beabsichtigt. Öffentliche lesende Engine-Thread-API `Generator::musicalState()`, getrennte Identität, Entwicklung, Ausführung und Realisierung. Source-IDs, echte Motivmaterialien, Schichten, Pedale und unabhängige Sequenzzyklen erhalten. MIDI-Nachweise direkt am Note-on-/Ownership-Pfad; keine zweite Notenverwaltung. Nur zusätzlicher read-only Snapshot bestehender Claims.

Gezielte Vorprüfungen, 736 strikte MIDI-Vergleiche zu Auftrag 03 und 24×128-Takt-Verläufe ohne MIDI-Abweichung. Weitere vollständige technische Prüfungen laufen; Ergebnisse ausdrücklich noch nicht endgültig. Bericht `docs/development/4.0/IMPLEMENTATION_04.md`, Werkzeuge und Spuren unter `auftrag04`. Kein neuer Windows-Hörtestbuild angefordert. Nur auf `develop/stromscore-4.0` sichern und pushen. Keine Folgefunktionen, GUI-Änderungen, Release, Tags, Homepage oder Bundle. Nach Abschluss dokumentieren und stoppen.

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
