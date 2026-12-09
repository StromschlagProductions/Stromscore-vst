# Windows-Hörbuild – STROMSCORE 5.0 DEV P1

Stand: 9. Dezember 2026. Runtime **852703c**, Branch `develop/orchestral-colours-p1`. Kein offizielles Release, kein Tag. Die unabhängige 4.x-Linie wurde nicht verändert.

## Download und Installation

[Windows-x64-VST3-ZIP herunterladen](windows/Stromscore-v5.0-DEV-852703c-Windows-VST3.zip?raw=true)

SHA-256: `a4e9a9cf15c47ca3b2f001d0420f9a74df54edc5ca1c889eb7f054e087e758ea` · 3.646.731 Bytes.

Studio One schließen, bisherige Plugin-Datei und wichtige Projekte sichern. Das ZIP entpacken und den enthaltenen vollständigen Ordner `Stromscore.vst3` in den bisherigen VST3-Installationsordner übernehmen, üblicherweise `C:\Program Files\Common Files\VST3`. Danach Studio One neu starten bzw. Plugins neu einlesen.

**Die VST3-Identität bleibt gleich:** Dieser DEV-Build ersetzt die installierte STROMSCORE-Datei. Ein anderer Dateiname ermöglicht keine zuverlässige parallele Installation. Das bisherige [4.0-DEV-Paket 600748d](../../4.0/quality-revision/windows/Stromscore-v4.0-DEV-600748d-Windows-VST3.zip?raw=true) bleibt separat erhalten; das offizielle Release wird nicht geändert.

## Kurzer Hörtest

1. Zunächst mit ausgeschalteter ORCHESTRAL-COLOURS-Palette die bekannte Begleitung prüfen. Neue Instanzen starten mit Palette und allen vier neuen Gruppen AUS.
2. Auf ORCHESTRAL COLOURS wechseln und Palette sowie gewünschte Einzelgruppen aktivieren. Piano, Horns, Trumpets und Low Brass senden standardmäßig auf MIDI 11–14. Passende Instrumente in der DAW zuweisen; Kanäle, Benutzeroktave und tatsächlichen Patch-Tonumfang pro Gruppe einstellen. Trumpets verwendet in P1 kurze Artikulationen.
3. Einmal nur Piano, einmal nur Blech und anschließend gemeinsam hören. AUTO nutzt geeignete vorhandene Quellen; nicht jede Feldposition erhält eine Zusatzstimme. Ein geeigneter neuer Satz kann Aufgaben der bisherigen Fläche, des Basses oder AR übernehmen. Das sind keine obligatorischen zusätzlichen Dauerschichten.
4. Ruhige statische Positionen und langsame/schnelle XYZ-Fahrten vergleichen. Auch UNRUHE 0, hohe Werte, Mute/Solo, nicht passende Register und anschließende Rückkehr prüfen. Eine Zusatzgruppe darf die übrige Begleitung nicht allein durch erfolglose Auswahl unterdrücken.
5. Für reproduzierbare Vergleiche die [56 tatsächlichen Engine-MIDI-Dateien als ZIP](listening/P1_ENGINE_AB.zip?raw=true) verwenden. Die [Anleitung mit konkreten Einstellungen und Ereigniszahlen](listening/README.md) beschreibt 28 AUS/EIN-Paare. Die Dateien in der DAW mit identischer Instrumentierung vergleichen; keine akustische Orchesterabnahme wurde vorweggenommen.

Die GUI-Seiten ändern ausschließlich die Ansicht. Der gemeinsame M/S-/Aktivitätsstreifen bleibt sichtbar. Alle sechs BASISORCHESTER-Kästchen haben identische Ober-/Unterkanten, einschließlich Gegenstimme und Melodie. SZENE/FAHRT lässt sich persönlich persistent einklappen; „Szene beenden“ bleibt erreichbar. Screenshots: [Basis dunkel, kompakt](screenshots/compact/dark-basis-collapsed-1200.png), [Farben hell, kompakt](screenshots/compact/light-colours-collapsed-1200.png), [alle 16 Kombinationen](screenshots/compact/README.md).

## Prüfung und Herkunft

- [Finaler Windows-Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48251746575): erfolgreich; **23/23 gezielte Prüfgruppen**, **9/9 LIVE-Gruppen**, **pluginval Strictness 8 SUCCESS**, Paketprüfung einschließlich AMD64/Version 5.0 und sieben Paketprüfer-Tests.
- [Vorgelagerter Engine-/Performance-Lauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48245365427): 87/89 Gruppen bestanden. Zwei veraltete Testannahmen zu deaktivierten Farb-Solos und früheren GUI-Koordinaten wurden korrigiert; beide Gruppen bestanden anschließend im finalen Lauf. Kein verschwiegenes einzelnes „89/89“-Ergebnis. Zwischen beiden Ständen änderten sich GUI und Tests, nicht die musikalischen Generatorquellen.
- Lokal: 88/89 im vollständigen Lauf; die korrigierte Drum-Solo-Prüfung anschließend bestanden. Somit alle 89 vorgesehenen Prüfgruppen über die dokumentierten Läufe abgedeckt. Gezielter musikalischer Kern mit ASan/UBSan ohne Befund; keine vollständige GUI-Sanitizer-Abnahme behauptet.
- Palette AUS: 72 ungefilterte exakte MIDI-/CC-Vergleiche mit Runtime 600748d auf Windows und erneut lokal. Aktivierte Farben: zwölf Transpositionen, 3/8–5/8–7/8-Fallbacks, Note-Ownership, eingeschränkte Register, Mute/Rückkehr, CUSTOM und 22 tatsächliche Live-/SMF-Vergleiche.
- [Maschinenlesbarer Paketnachweis](windows/VERIFICATION.json), [Windows-Protokolle](windows/), [Implementierungsbericht](P1.md), [Performance einschließlich verbleibender Spitzen](PERFORMANCE.md).

OC-P06 bleibt wegen der noch fehlenden sicheren Antwort-Ownership zurückgestellt. Vorbereitete Blechpartituren sind 4/4-Quellen; andere Taktarten behalten ihre reguläre Begleitung. Nicht alle denkbaren Blech-/Harmoniekombinationen sind importiert. Grand-Brass-Doppelungen sind über Einzelaktivierung/Mute vom Anwender zu vermeiden. Keine automatische Patchanalyse, keine Keyswitch-Umschaltung, kein Tremolo oder Glissando.

Nach dieser Bereitstellung Entwicklungsstopp zur musikalischen Hörabnahme in Studio One.
