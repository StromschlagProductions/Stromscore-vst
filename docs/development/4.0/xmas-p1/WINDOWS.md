# X-MAS P1 – geprüfter Windows-Hörbuild

**Version 4.0 DEV, Build `1ccd685`.** Zehntes Stilprofil im vorhandenen Selektor. Eigenständiger Branch `develop/xmas-p1`; kein offizielles Release, kein Tag. Release 4.0 und alle bisherigen musikalisch abgenommenen Referenzen bleiben unverändert.

[Installations-ZIP](windows/Stromscore-v4.0-DEV-1ccd685-Windows-VST3.zip) · [SHA256](windows/Stromscore-v4.0-DEV-1ccd685-Windows-VST3.zip.sha256) · [Prüfnachweis](windows/VERIFICATION.json) · [Höranleitung](listening/HOERANLEITUNG.txt) · [MIDI-Hörpaket](listening/XMAS_P1_LISTENING.zip)

[Direkter GitHub-Artefaktdownload](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48045939995/artifacts/16161029532) · [Erfolgreicher Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48045939995). Das innere Installations-ZIP ist zusätzlich dauerhaft im Repository gespeichert und damit unabhängig von der begrenzten Actions-Aufbewahrungszeit verfügbar.

## Tatsächliche Windows-Ergebnisse

- **79/79** native Funktionsgruppen bestanden; null Fehler, null ausgelassene Tests. Rohes CTest-XML, tatsächlich ausgeführtes Inventar und LastTest-Protokoll unter `windows/`.
- **9/9** echte bidirektionale LIVE-Gruppen mit zwei Plugininstanzen bestanden, einschließlich Parameter-/CUSTOM-Übertragung, ALTERNATIVE/ZURÜCK, Transport, Reconnect und Ownership.
- **pluginval Strictness 8: SUCCESS**. Enthält unter anderem Cold/Warm Open, State, Automation, GUI, Thread-Safety und Parameter-Fuzzing. Der separate optionale Steinberg-Validator ist nicht eingerichtet und wird von pluginval ausdrücklich übersprungen; dessen unabhängige Abnahme wird nicht behauptet.
- Sieben Paketprüfer-Tests bestanden. Der tatsächliche Download wurde zusätzlich auf CRC, Struktur, Windows AMD64, VST3-Version 4.0 und SHA256 geprüft.
- Build-Commit `1ccd68577305e3f98fa763b27aab95195c0f4f6b`, Source-Tree `e58b521e38563a5785e07f5e4ba858bb84068f40`, Data-Tree `0647d24221c529ca87d26c29c3ea065df356b01c`. Identisch zum final lokal geprüften Runtime-Stand `9bafeb9`; nachfolgende Abschlussänderungen betreffen ausschließlich Dokumentation und Nachweise.

Installer-SHA256: `61b8ab84c0744b54665ee250c515e191ab9ba268c60fbb92dc834930758211c0`.

Die vorläufigen Läufe 48035643476, 48037593340, 48039046121 und 48044104854 wurden vor Auslieferung abgebrochen, nachdem Integrationsprüfungen weitere konkrete Korrekturen nötig machten. Sie gelten ausdrücklich nicht als bestandene Abnahmen. Maßgeblich ist ausschließlich der erfolgreiche finale Lauf 48045939995 mit dem hier gesicherten Quellstand und seinen tatsächlichen Ergebnissen.

## Installation und erste praktische Prüfung

1. Studio One schließen. Den bisherigen `Stromscore.vst3`-Ordner sichern. Den Ordner aus dem ZIP an dessen Stelle nach `C:\Program Files\Common Files\VST3\` kopieren; bei Bedarf neu scannen. Das Paket ersetzt denselben Plugin-Typ und installiert keine parallele unabhängige Plugin-ID.
2. **X-MAS** wählen. 4/4 bei etwa 100 BPM, AUTO für Fläche/Bass/AR, Folgt Akkorden EIN, DICHTE 100 %, WECHSEL nächster Schlag. Aufbau, Fahrt und Harmonie halten zunächst aus. Instrumente, Register und Kanäle bleiben frei wählbar.
3. Zuerst **UNRUHE 0**, ohne Hauptmelodie/Gegenstimme. Winterstille: X/Y **6/3 → 11/9 → 17/6**. Magie: **44/5 → 50/12 → 58/7 → 62/17**. Geborgenheit: **74/7 → 84/4 → 92/9**. Langsam bewegen, umkehren, schnell springen und an Positionen länger verweilen.
4. Abenteuer/Festlichkeit: **42/74 → 68/66 → 86/92 → 96/94**. Anschließend optionale melodische Rollen einschalten. Bei **58/7** oder **84/4** UNRUHE separat von 0 bis 100 % und zurück prüfen; vorberechnete Trübungen und vorhandenen RISS getrennt beurteilen.
5. DRUMS nur bei Bedarf aktivieren und passende eigene MIDI-Noten konfigurieren. Die X-MAS-Quellpatterns sind im vorhandenen Presetfeld ausdrücklich auf die gewählte Spur ladbar; keine automatische Glocken-/GM-Belegung. Einzelheiten und weitere Wege stehen in der [Höranleitung](listening/HOERANLEITUNG.txt).

## Grenzen und Entwicklungsstopp

Alle 50 Harmonien sind vollständig angebunden; neun längere Motivformen bleiben ungekürzt zurückgestellt. 23 untersuchte Beziehungen nutzen gemeinsame räumliche Texturfamilien, nicht 26 neu implementierte vollständige harmonische Pivotketten. Nicht sämtliche eingebundenen Motive wurden in der begrenzten natürlichen Produktionsstichprobe tatsächlich ausgeführt. Lokale Daten-, Prozessor-, MIDI-/CC-Neutralitäts- und gezielte ASan/UBSan-Kernnachweise sind separat dokumentiert; keine erneut vollständige Linux-/JUCE-Sanitizer-Gesamtabnahme wird behauptet.

Die [Performance-Messungen](performance/PERFORMANCE.md) bewahren auch seltene CPU-/Wall-Ausreißer und gelegentliche 64-Sample-Budgetüberschreitungen. Deren Ursache bleibt offen; keine Behauptung garantierter Aussetzerfreiheit auf beliebiger Hardware. Musikalische Qualität, Klangbalance und Spielbarkeit in Studio One bleiben der Anwender-Hörabnahme vorbehalten. **Nach Bereitstellung Entwicklungsstopp; keine weitere Erweiterung begonnen.**
