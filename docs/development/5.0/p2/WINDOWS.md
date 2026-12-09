# Windows-Hörbuild – STROMSCORE 5.0 DEV P2

9. Dezember 2026. Runtime **97f5f0f**, Branch `develop/orchestral-colours-p2`. Technische Abnahme erfolgreich; akustische Abnahme durch den Anwender ausstehend. Kein offizielles Release und kein Tag.

[Windows-x64-VST3-ZIP herunterladen](windows/Stromscore-v5.0-DEV-97f5f0f-Windows-VST3.zip?raw=true)

3.676.676 Bytes · SHA-256: `046af52cbcdd92d811cd1cc5ed0fe0d80d6d4a9a1b7e66c51ac0aaf1b05bf6ef`.

Studio One schließen und den vollständigen Ordner `Stromscore.vst3` aus dem ZIP im bisherigen VST3-Ordner installieren, üblicherweise `C:\Program Files\Common Files\VST3`. Die VST3-Identität bleibt gleich; P1 und P2 nicht durch bloßes Umbenennen parallel installieren. Vorherigen DEV-Ordner und Projekte gegebenenfalls separat sichern. Die unabhängige 4.x-Produktlinie und das offizielle Release wurden nicht verändert.

## Kurz starten

1. Auf ORCHESTRAL COLOURS die Palette und gewünschte Blechgruppen aktivieren. Tatsächliche Foundations-Instrumente auf den passenden Kanälen laden: standardmäßig Horns 12, Trumpets 13, Low Brass 14.
2. Im jeweiligen Kasten ARTIKULATIONEN öffnen. Die bestätigten Tasten erscheinen als C-2, C♯-2, D-2, D♯-2, E-2, F-2 und F♯-2. MIDI 0/C-2 ist gültig. Auto ist zunächst AUS; einschalten und mit 0 ms Vorlauf hören.
3. Getragene und abgesetzte Stellen, überlappende Noten, schnelle XY-Fahrten und STOP/PLAY testen. Einstellungen und Zuordnungen sind editierbar, lernbar und als eigenes Instrumentenprofil speicherbar. Beide GUI-Themes zeigen korrekte Umlaute.

Die [vollständige kurze Studio-One-Anleitung](HOERTEST.md) erläutert Patchbelegung, manuelle Verwendung, Vorlauf, Konflikte und Transport. Die [acht tatsächlichen A/B-MIDI-Dateien](P2_MIDI_AB.zip?raw=true) sind eine zusätzliche Vergleichsmöglichkeit; [Ereigniszahlen und Routing](listening/README.md).

Die Annahme, dass gehaltene Noten ihre Technik behalten, ist noch kein akustisch bestätigter Patchvertrag. Vorlauf und Sampleausklänge praktisch prüfen. Ein kalter erster Einsatz kann keinen noch nicht möglichen positiven Vorlauf nachholen; der dokumentierte feste Fallback verzögert die Musik nicht. Swells sind zuweisbar, ohne bestätigte Dauern jedoch noch nicht automatisch aktiv. Die Thematic-Horns-Legato-Gegenstimme bleibt unverändert.

## Tatsächlich bestanden

- [Finaler Windows-Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48309526461): **91/91 Funktionstests**, **9/9 LIVE-Gruppen**, **pluginval Strictness 8 SUCCESS**, sieben Paketprüfer-Tests und vollständige ZIP-/CRC-/AMD64-/Versionsprüfung.
- Je **192 exakte P1-MIDI/CC-Kontrollen** bei Auto AUS auf Windows und Linux, mit/ohne Palette; elf Stile und CUSTOM.
- Neue Kernprüfung in zwölf Tonarten; tatsächliche Live-/Exportpaare mit Drums, Swing und technischen Tasten; sichere On/Off-Bilanz, Lernen von MIDI 0, Projekt-/Profilspeicherung und unabhängige Instanzen. ASan/UBSan des neuen Kerns und des tatsächlichen neuen Prozessor-/Export-/GUI-Tests mit Leakerkennung bestanden.
- 64/128 Samples bei 44,1/48 kHz: auf Windows ausschließlich 13 Startüberschreitungen pro Auto-Modus, dieselbe Anzahl bereits bei P1; keine nachfolgenden in dieser Messreihe. Seltene Linux-Spitzen bleiben offen. Keine harte Garantie für jeden Audio-Block. [Vollständiger Performance-Bericht](PERFORMANCE.md).

[Maschinenlesbarer Paketnachweis](windows/VERIFICATION.json), [Windows-Protokolle](windows/), [Implementierungsbericht](RUNTIME.md). Nach dieser Bereitstellung Entwicklungsstopp zur praktischen Hörabnahme.
