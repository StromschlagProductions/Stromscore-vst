# Windows-Hörtest – Howard Shore P1

**Build ec88b9c, Version 4.0 DEV.** Neuntes Stilprofil im bestehenden Selektor. Kein offizielles Release, kein Tag; bestehende Referenzen und Release 4.0 unverändert.

[Installations-ZIP](Stromscore-v4.0-DEV-ec88b9c-Windows-VST3.zip) · [SHA256](Stromscore-v4.0-DEV-ec88b9c-Windows-VST3.zip.sha256) · [Prüfnachweis](VERIFICATION.json) · [MIDI-Hörpaket](../listening/SHORE_P1_LISTENING.zip)

[Direkter GitHub-Artefaktdownload](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48016608852/artifacts/16149223688), [erfolgreicher Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48016608852). Das Installations-ZIP ist zusätzlich hier dauerhaft im Repository gesichert, unabhängig von der begrenzten Aufbewahrungszeit des Actions-Artefakts.

## Tatsächlich geprüft

- 72/72 native Windows-Funktionsgruppen bestanden, null Fehler, null ausgelassene Tests. Enthält Shore-Produktion, echte Live-/Export-Vergleiche, übrige Profile, Rollenübergaben, Transport, CUSTOM und GUI.
- Neun echte bidirektionale LIVE-Gruppen mit zwei Plugininstanzen bestanden.
- Sieben Paketprüfer-Tests; pluginval **Strictness 8: SUCCESS**.
- Heruntergeladenes Installations-ZIP zusätzlich auf CRC, Verzeichnisstruktur, AMD64, VST3-Version 4.0 und mitgelieferte SHA-256 geprüft.
- Source-/Data-Tree entsprechen exakt dem lokal geprüften Stand 1a5a358. Spätere Änderungen betrafen ausschließlich Tests und Dokumentation.
- 32 unveränderte Altprofil-MIDI-/CC-Digests und vier bytegleiche CUSTOM-Ereigniskontrollen; Shore-Langläufe, zwölf Transpositionen, eingeschränkte Register und gezielte ASan/UBSan-Nachweise lokal gesichert. Details unter [TESTS.md](../TESTS.md).

SHA256: `c70b5b63da32e7ec05fef0456fd946edbe6c4650f2f6aeebf6b1029f23971ff8`.

Der rote Vorläufer 5d9e716 wird nicht als bestandener Build ausgegeben: Er erkannte zwei veraltete Testannahmen zum erweiterten Datenumfang und zur verschobenen CUSTOM-ID. Die korrigierten Prüfungen bestehen im endgültigen ec88b9c vollständig; keine Runtime-Reparatur dafür erforderlich. Rohbefunde bleiben zur Nachvollziehbarkeit erhalten.

## Installation und kurzer Studio-One-Hörtest

1. Studio One beenden. Den bisherigen Ordner `Stromscore.vst3` sichern, dann den Ordner aus dem ZIP an dessen Stelle kopieren, normalerweise nach `C:\Program Files\Common Files\VST3\`. Bei Bedarf Plugin-Scan erneuern. Derselbe Plugin-Typ wird ersetzt; kein zusätzlicher MIDI-Ausgang.
2. **Howard Shore** wählen. 4/4, 72–100 BPM, AUTO für Fläche/Bass/AR, Folgt Akkorden EIN. DICHTE zunächst 100 %, WECHSEL NÄCHSTER SCHLAG, Aufbau/Fahrt/Harmonie halten zunächst aus. Instrumentierung, Oktaven und Tonumfänge bleiben frei wählbar.
3. UNRUHE 0: ruhige Mystik bei X/Y 8/4. Langsam zu 16/8 und 26/12, anschließend weiter in mittlere Bereiche. Reaktion bei kleinen Bewegungen und Entwicklung bei unverändertem Feldpunkt beurteilen.
4. Pastoraler Texturweg: 96/2 → 80/41; zweiter Weg 48/4 → 44/38. Langsam fahren, umkehren und schnell springen. Gemeinsame Stimmen und hinzukommende Bassbewegung hören; keine Pflichtkette.
5. Archaische/asymmetrische Bewegung um 24/63, dunkler intensiver Bereich um 4/92, Aufhellung bei 94/74 bis 96/96. Die Wahl kann mit dem musikalischen Wurf variieren; keine erzwungenen Katalogindizes verwenden.
6. Erst ohne, anschließend mit Gegenstimme und Hauptmelodie spielen. UNRUHE getrennt von 0 bis 100 % prüfen, auch in ruhigen Bereichen. RISS bleibt erhalten.

[Ausführliche Höranleitung](../listening/HOERANLEITUNG.txt), [Implementierungsbericht](../REPORT.md), [Feldabdeckung](../validation/COVERAGE.md), [Performance](../performance/PERFORMANCE.md).

## Grenzen

29 Harmoniemodelle und fünf Motivgrundformen zurückgestellt; keine entfernten Polychordkomponenten, gerundeten Untertakte oder abgeschnittenen Motive. 26 Motivgrundformen sind eingebunden, im natürlichen 126-Punkte-Raster bislang nur M09/M31 tatsächlich gespeichert/nachgewiesen. Die spezielle Quellprojektion verwendet den vorhandenen 4/4-Vertrag; andere Hostmeter nutzen den gemeinsamen regulären Pfad. Nicht alle Forschungsoperatoren/Morphfamilien aktiviert. Keine Originalpartitur-Ähnlichkeitsprüfung möglich. Musikalische Qualität und Shore-Nähe bleiben der Anwender-Hörabnahme vorbehalten.

Seltene Linux-Zeitmessungs-Ausreißer, Startlast und späterer Laptop-Test bleiben offen. Nach diesem Paket Entwicklungsstopp; keine nächste Erweiterung begonnen.
