# Aktuell: STROMSCORE 4.0 DEV – Auftrag 03

Produktquellstand `2492ea7` auf `develop/stromscore-4.0`, zu GitHub gepusht. Gemeinsame begrenzte Bassübergabsicht, zunächst nur Dark Synth Auto-Bass. Vorhandene Bibliothek/Harmonieauswahl, andere Rollen und andere Stile geschützt. Statische/andere Stil-MIDI-Regression: 135/135 unverändert; drei vollständige 64-Takt-A/B-Spuren unter `docs/development/4.0/auftrag03`. Gezielte Bass-/Prozessorprüfungen 2/2 sowie gezielter ASan/UBSan-Lauf bestanden. Langbassbindung und ausdrücklich erlaubter Zweischichtbass sind erhalten.

Vollständige Qualifikation läuft: Windows `46610994758`, Linux/Sanitizer `46610999056`, beide auf genau `2492ea7`. Vorläufe `46603077942`/`46603083406` absichtlich durch diesen korrigierten Stand ersetzt. Noch KEIN freigegebener Download; alle Ergebnisse und Artefakt nach Abschluss verifizieren. Lokale vollständige Prozessorregression auf 3b0a793: 24/24 bestanden. 2492ea7 enthält zusätzlich geprüften Wiedereintritt nach Mute/manueller Verwendung sowie den Abschluss tatsächlicher langer KB-Gates. Neuer Umfang eingefroren; nur CI-Fehler gezielt korrigieren, keine weiteren Untersuchungen auf Vorrat. Vollständige neue CI läuft. Dokumentation und Prüfstatus: `docs/development/4.0/IMPLEMENTATION_03.md`, `auftrag03/QUALIFICATION.json`. Nur Dokumentations-/Prüfnachweise danach ergänzen, sofern keine relevante Prüfung einen tatsächlichen Fehler zeigt. Version ausschließlich 4.0 DEV; kein Release, kein Tag. Anschließend praktische musikalische Hörabnahme, keine Folgepakete implementieren.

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
