# Gemeinsamer Windows-Hörbuild – musikalische Qualitätsrevision

**4.0 DEV, Runtime-Commit `600748d`.** Alle elf Stilprofile, einschließlich Shore P2, X-MAS und Cinematic Americana. Entwicklungsbranch `develop/musical-quality-revision`. Kein offizielles Release, kein Tag. Release 4.0 und der frühere gemeinsame Hörstand bleiben unverändert gesichert.

[Installations-ZIP](windows/Stromscore-v4.0-DEV-600748d-Windows-VST3.zip) · [SHA256](windows/Stromscore-v4.0-DEV-600748d-Windows-VST3.zip.sha256) · [Prüfnachweis](windows/VERIFICATION.json) · [Höranleitung](listening/HOERANLEITUNG.md) · [18 tatsächliche Prozessor-MIDI-A/B-Beispiele](listening/QUALITY_REVISION_AB.zip) · [Bericht](REPORT.md)

[Direkter Actions-Artefaktdownload](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48097701315/artifacts/16186469786) · [Erfolgreicher Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48097701315). Das innere Installations-ZIP ist zusätzlich dauerhaft im Repository gespeichert und unabhängig von der Actions-Aufbewahrungsfrist verfügbar.

## Tatsächlich abgeschlossene Prüfungen

- **84/84 native Windows-Funktionsgruppen**, null Fehler und null übersprungene Tests. Erwartetes Inventar und tatsächlich ausgeführte Namen wurden einzeln abgeglichen. Rohes XML, Inventar und LastTest-Protokoll unter windows/. CTest-Gesamtdauer 675 Sekunden.
- **9/9 echte bidirektionale LIVE-Gruppen** mit zwei Plugininstanzen, unabhängigen Zuständen, Transport und Ownership bestanden.
- **pluginval Strictness 8: SUCCESS**. Originalprotokolle unter windows/pluginval/. Die separate optionale Steinberg-Validatorprüfung wird nicht als bestanden behauptet.
- **Sieben Paketprüfer-Tests bestanden.** Heruntergeladenes ZIP erneut unabhängig auf CRC, Struktur, Windows AMD64, VST3-Version 4.0 und SHA256 geprüft.
- **19/19 gezielte lokale CTest-Gruppen**, darunter je 16 tatsächliche Live-/Export-MIDI-und-CC-Vergleiche für alle drei neuen Profile. Gezielter ASan-/UBSan-Kernnachweis einschließlich tatsächlich wechselnder XYZ-Werte innerhalb kompletter AR-Zyklen bestanden. Keine neue vollständige Linux-/JUCE-Sanitizer-Gesamtabnahme behauptet.
- Die acht alten Profile bleiben in 32 MIDI-/CC-Kontrollpaaren unverändert; vier vollständige CUSTOM/M6.2-Ereignisströme sind bytegleich. 18 überarbeitete 128-Takt-Szenarien bei 44,1/48 kHz sind deterministisch. CPU-/Wall-Verteilungen und alle Ausreißer bleiben unter performance/ erhalten.

Build-Commit `600748dc9e5523583a2e1b0a39c8902a7665eb14`; Source-Tree `eea87a92a4342fce7e09f9bcbe97f75579d29670`; Data-Tree `6b82fea28c21f913ef27b4f8913b064efc9e0c93`. Diese Bäume entsprechen dem abschließend lokal geprüften Runtime-Stand. Spätere Nachweiscommits enthalten ausschließlich Tests, Werkzeuge, Dokumentation und Paketsicherung. Eine nachträgliche Testhärtung ist ausdrücklich unter validation/ dokumentiert; kein musikalischer Patch nach dem Build.

Installer-SHA256: `3e4baa0c269fdd8e064797d37921bbedc7c2caacea83970410df825ced4c1cd8`.

## Installation und erste Hörwege

1. Studio One schließen. Vorhandenen Ordner `Stromscore.vst3` sichern und den Ordner aus dem ZIP nach `C:\Program Files\Common Files\VST3\` kopieren. Gegebenenfalls neu scannen. Derselbe Plugin-Typ mit derselben Plugin-ID wird ersetzt; keine parallele unabhängige Installation. Zur Rückkehr den gesicherten Ordner wiederherstellen.
2. Zunächst 4/4 bei etwa 100 BPM, DICHTE 100 %, AUTO für Fläche/Bass/AR, Folgt Akkorden EIN, WECHSEL nächster Schlag. Aufbau, Fahrt und Harmonie halten aus. UNRUHE zunächst 0. Hauptmelodie/Gegenstimme zuerst aus und danach einzeln/gemeinsam zuschalten. Instrumentierung, Register und Kanäle bleiben frei.
3. **Americana:** X/Y 5/3 → 12/9 → 25/10 → 33/8; anschließend 45/13 → 60/9 → 68/12 → 82/16. Die gemeinsame Textur und den Übergang von Ruhe zu Bewegung beurteilen.
4. **X-MAS:** 6/3 → 11/9 → 17/6; danach 44/5 → 50/12 → 58/7 → 62/17 und 74/7 → 84/4 → 92/9. Gerade/ternäre Figuren und Spieluhrgesten auf Zusammenhang und Atempausen prüfen. Optionale Drumquellen bleiben erhalten.
5. **Shore P2:** 8/4 → 14/13 → 46/15; pastoral 35/12 → 60/22 → 90/5; dunkel 24/63 → 14/82 → 4/92. Längere Perioden vollständig anhören. UNRUHE anschließend getrennt bis 100 % erkunden; bei H08/H18/H22/H36 sind recherchierte U03-Terzfarben vorbereitet.
6. Langsam bewegen, umkehren, schnell springen und länger verweilen. Dieselben Instrumente für Vorher/Nachher verwenden und jeweils nur eine MIDI-Datei abspielen. Weitere Wege und Vergleichseinstellungen stehen in der Höranleitung.

## Grenzen und Hörentscheidung

Shore erschließt 78/80 Harmoniemodelle und 18 spezielle Übergangsbeziehungen. H64/H66 sowie nicht korrekt darstellbare lange/native Motive bleiben vollständig archiviert und begründet zurückgestellt. X-MAS und Americana behalten ihre 50 beziehungsweise 71 vollständigen Harmoniemodelle. Es wurde keine pauschale Aktivitätsquote oder zusätzliche Bedienebene eingeführt.

Die Motivvielfalt verbessert sich in den langen Vergleichsfahrten nicht bei allen Profilen. Die große Shore-Fahrt enthält mehr Materialeintritte als vorher. Seltene Linux-CPU-/Wall-Budgetüberschreitungen bleiben offen; keine Garantie aussetzerfreier Wiedergabe auf beliebiger Hardware. Diese Punkte sind bewusst mit Rohdaten dokumentiert.

**Keine akustische Orchester-Hörprüfung in der Cloud. Die musikalische Qualität und Spielbarkeit sind bis zur erneuten praktischen Studio-One-Abnahme vorläufig. Nach Bereitstellung Entwicklungsstopp.**
