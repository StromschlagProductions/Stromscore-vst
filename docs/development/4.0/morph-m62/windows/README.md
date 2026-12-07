# Windows-Hörtest M6.2 und RISS

**Build `f8bb321`, Version 4.0 DEV.** Kein offizielles Release, kein Tag.

[Installations-ZIP](Stromscore-v4.0-DEV-f8bb321-Windows-VST3.zip) · [SHA256](Stromscore-v4.0-DEV-f8bb321-Windows-VST3.zip.sha256) · [Prüfnachweis](VERIFICATION.json) · [MIDI-Hörpaket](../listening/M62_LISTENING.zip)

## Geprüft

- 70/70 native Windows-Funktionstests, keine Fehler und keine ausgelassenen Tests.
- Neun echte bidirektionale LIVE-Testgruppen, sieben Paketprüfer-Tests.
- pluginval Strictness 8: SUCCESS.
- Das heruntergeladene Paket zusätzlich auf CRC, VST3-Verzeichnisstruktur, AMD64, Version und SHA256 geprüft.
- Native Performance-Belege des unmittelbar vorausgehenden Stands `b6accd5` gegen `121671b`: 84 MIDI-/CC-identische Kontrollpaare und 18 neue harmonische Langlaufpaare. Nachfolgende Änderung ausschließlich Korrektur des gespeicherten Quell-X/Y; endgültiger Runtime zusätzlich gezielt bei 64 Samples/44,1 und 48 kHz geprüft. Details unter [Performance](../PERFORMANCE.md).

SHA256: `f84ca488434640fd738884afa48f8de1e34eb00c8ea48ba39d49b616d588fc1b`

## Installation

Studio One beenden. Den bisherigen Ordner `Stromscore.vst3` sichern, dann den Ordner aus diesem ZIP an dessen Stelle kopieren, normalerweise nach `C:\Program Files\Common Files\VST3\`. Bei Bedarf den Plugin-Scan neu ausführen. Das Paket ersetzt denselben Plugin-Typ; es ist kein zusätzliches Künstlerprofil oder neuer MIDI-Ausgang.

## Kurzer Hörtest

1. CUSTOM wählen, Field Builder öffnen und `M62-vorbereitet.stromscore-field` aus dem separaten MIDI-Hörpaket laden.
2. DAW: 4/4, 100 BPM; STROMSCORE: D, AUTO, DICHTE 100 %, UNRUHE 0 %, WECHSEL NÄCHSTER SCHLAG. Aufbau/Fahrt/Harmonie halten zunächst aus.
3. Langsam von X/Y 10/10 nach 90/10, dann zurück; außerdem Richtungsumkehr und schnelle Sprünge prüfen. Die beiden tatsächlich gemerkten Barry-Klänge werden über Moll7 verbunden. Drei gemeinsame Flächentöne bleiben physisch gebunden, die Farbstimme bewegt sich chromatisch.
4. Bei eigenen bisherigen M6.1-Feldern erneut MORPHING BERECHNEN drücken. Nur passende vorhandene Farbstimmenfamilien bei deckungsgleichen Grundton-/Bassfolgen und Dauern werden vorbereitet; ungeeignete Nachbarn wechseln regulär.
5. Einen laufend aufgeführten Zwischenklang mit MERKEN oder HARMONIE HALTEN sichern und wieder aufrufen. Quellintensität und frei gewählte Feldadresse sind getrennt. Für den genauen gehaltenen Zwischenklang den Schalter vor STOP aktivieren; Projektrundlauf bei laufend gesetzter Halteabsicht ist geprüft.
6. RISS bei UNRUHE 80–100 % gegenhören: Basis-Velocity jetzt 67–105, übrige Funktion unverändert.

Ausführliche [Höranleitung und MIDI-A/B](../listening/HOERANLEITUNG.txt), [Umsetzungsbericht](../REPORT.md).

Die musikästhetische Abnahme erfolgt durch den Anwender. Startlast, seltene Linux-Ausreißer und späterer Laptop-Test bleiben offen. Nach diesem geprüften Paket Entwicklungsstopp zur Hörabnahme; kein Beginn von M6.3/M7/ORCHESTRAL COLOURS. Release 4.0 bleibt unverändert.
