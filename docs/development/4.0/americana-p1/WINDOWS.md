# Gemeinsamer Windows-Hörbuild – Americana P1

**Version 4.0 DEV, Build `c53d9ed`.** Alle elf Stilprofile einschließlich Cinematic Americana, Howard Shore und X-MAS. Eigenständiger Branch `develop/americana-p1`; kein offizielles Release, kein Tag. Release 4.0 und sämtliche musikalisch abgenommenen Referenzen bleiben unverändert.

[Installations-ZIP](windows/Stromscore-v4.0-DEV-c53d9ed-Windows-VST3.zip) · [SHA256](windows/Stromscore-v4.0-DEV-c53d9ed-Windows-VST3.zip.sha256) · [Prüfnachweis](windows/VERIFICATION.json) · [Höranleitung](listening/HOERANLEITUNG.txt) · [24 MIDI-Hörbeispiele](listening/AMERICANA_P1_LISTENING.zip)

[Direkter GitHub-Artefaktdownload](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48060072521/artifacts/16169272110) · [Erfolgreicher Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48060072521). Das innere Installations-ZIP ist zusätzlich dauerhaft im Repository gespeichert und unabhängig von der Actions-Aufbewahrungsfrist verfügbar.

## Tatsächliche Ergebnisse

- **82/82 native Windows-Funktionsgruppen bestanden**, null Fehler und null ausgelassene Tests. Tatsächliches Inventar, rohes CTest-XML und LastTest-Protokoll unter `windows/`. Gesamtdauer 838,89 Sekunden.
- **9/9 echte bidirektionale LIVE-Gruppen** mit zwei Plugininstanzen bestanden, einschließlich Americana 11, CUSTOM 10 und unabhängigen Instanzen.
- **pluginval Strictness 8: SUCCESS**. Der separate optionale Steinberg-Validator ist nicht eingerichtet und wird ausdrücklich übersprungen; dessen unabhängige Abnahme wird nicht behauptet.
- **Sieben Paketprüfer-Tests bestanden.** Das heruntergeladene Installations-ZIP wurde erneut auf CRC, Struktur, Windows AMD64, VST3-Version 4.0 und SHA256 geprüft.
- Build-Commit `c53d9ed71fb5abd269d9af723f534846b6a37f16`, Source-Tree `a0412eb2c34aa4bed1888dc214d942b45b014aff`, Data-Tree `a999afa2f7f2bf4374cd17ce7e7d6b225e50faab`. Source und data sind identisch zum abschließend lokal geprüften Runtime-Stand `b964945`. Spätere Änderungen betreffen ausschließlich Tests, Analysewerkzeuge, Dokumentation und Nachweise; kein musikalischer Patch nach diesem Build.

Installer-SHA256: `aacb74253e210b0b2260dab151d2875e4b5fd234aad56fdf6d614079c0ea7d5d`.

## Installation und erste Hörwege

1. Studio One schließen. Den bisherigen `Stromscore.vst3`-Ordner sichern. Den Ordner aus dem ZIP nach `C:\Program Files\Common Files\VST3\` an dessen Stelle kopieren, gegebenenfalls neu scannen. Das Paket ersetzt denselben Plugin-Typ und besitzt keine parallele unabhängige Plugin-ID. Zur Rückkehr den gesicherten Ordner wiederherstellen.
2. **Cinematic Americana** unter **MUSIKALISCHE STILE** wählen. Zunächst 4/4 bei etwa 76–100 BPM, AUTO für Fläche/Bass/AR, Folgt Akkorden EIN, DICHTE 100 %, WECHSEL nächster Schlag. Aufbau, Fahrt und Harmonie halten aus. Instrumente, Register und Kanäle bleiben frei wählbar.
3. Zuerst **UNRUHE 0**, ohne Hauptmelodie/Gegenstimme. Kleine untere Wege: X/Y **5/3 → 12/9 → 25/10 → 33/8** sowie **45/13 → 60/9 → 68/12 → 82/16**. Langsam bewegen, umkehren, schnell springen und länger verweilen.
4. Größere Entwicklung: **30/13 → 50/32 → 66/42 → 86/46** und **42/54 → 55/74 → 70/82**. Hymnische Heimkehr: **76/60 → 90/80 → 96/94**. Anschließend optionale melodische Rollen einschalten und UNRUHE getrennt von 0 bis 100 % und zurück prüfen.
5. DRUMS nur bei Bedarf aktivieren und passende eigene MIDI-Noten konfigurieren. Die Americana-Quellpatterns sind ausdrücklich auf eine ausgewählte vorhandene Spur ladbar; keine automatische GM-Belegung. Einzelheiten und weitere normale Feldwege stehen in der Höranleitung.
6. Howard Shore und X-MAS können im selben Paket musikalisch abgenommen werden. Die zehn bisherigen Profile lieferten lokal in 40 vollständigen Vorher-/Nachher-Läufen identische MIDI-/CC-Digests; vier zusätzliche CUSTOM/M6.2-Ereignisströme sind bytegleich.

## Umfang und Grenzen

Alle 71 vollständigen Americana-Harmonien mit 480 Feldern, 38 vorberechnete harmonische Farbframes, 39 automatische Rhythmusspuren, 26 vollständige HM-/GS-Motivformen, zwei native Tupferzellen und zwölf vorbereitete rhythmische Zwillingsspuren sind angebunden. 26 Beziehungen verwenden vorhandenes räumliches Texturmorphing bei UNRUHE 0; vier weitere behalten den regulären musikalischen Wechsel. Das sind keine 30 neu implementierten harmonischen Pivotketten. Nicht korrekt darstellbare Formen bleiben ungekürzt archiviert und einzeln dokumentiert. Tatsächliche Auswahl und Ausführung sind in IMPLEMENTATION.md und den Produktionsmessungen von der bloßen Registrierung getrennt.

Die Performance-Messungen bewahren auch seltene CPU-/Wall-Ausreißer und gelegentliche 64-Sample-Budgetüberschreitungen; keine Garantie aussetzerfreier Wiedergabe auf beliebiger Hardware. Gezielte ASan/UBSan-Kernnachweise sind gesichert; keine neue vollständige Linux-/JUCE-Sanitizer-Gesamtabnahme wird behauptet.

**Musikalische Qualität, Klangbalance und Spielbarkeit bleiben bis zur Studio-One-Hörabnahme vorläufig. Nach Bereitstellung Entwicklungsstopp. Keine Howard-Shore-P2-, weitere Profil- oder neuen kreativen Funktionen begonnen.**
