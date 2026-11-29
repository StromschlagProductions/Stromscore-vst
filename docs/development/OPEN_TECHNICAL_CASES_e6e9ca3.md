# Offene technische Anwenderfälle – e6e9ca3

## Status und Abgrenzung

Anwenderbericht vom 29.11.2026 während der Goldsmith-P1-Implementierung. Ursache ungeklärt, noch keine gesicherte Reproduktion und keine Reparatur. Goldsmith P1 wird regulär abgeschlossen. Anschließend vor dem stabilen Produktionsstand gezielt untersuchen. Die frühere positive Drum-Abnahme bleibt als damaliges Testergebnis dokumentiert; sie schließt diese später beobachteten Fehler ausdrücklich nicht aus.

## Beobachtungen im aktuellen Studio-One-Testbuild

- Nach längerer Dark-Synth-Verwendung und Rückkehr zur orchestralen SCORE-Instrumentierung sind LB/KB auf MIDI-Kanal 3/4 nicht hörbar.
- Mehrere Profile betroffen, einschließlich Neutral, Barry und Herrmann.
- Dieselben Rollen sind nach Umstellung auf Kanal 1, 2 oder 5 hörbar.
- Tonumfangsbegrenzungen waren unerwartet bei sämtlichen Rollen deaktiviert.
- Studio One meldete erstmals einen STROMSCORE-VST3-Fehler mit notwendigem Plugin-Neustart.

Dies sind Anwenderbeobachtungen, keine bereits nachgewiesenen Engine-Ursachen. Insbesondere ist noch offen, ob auf Kanal 3/4 keine MIDI-Noten ausgegeben werden, ob Controller-/Instrumentenzustände die Hörbarkeit verhindern und ob die Zustandsauffälligkeit und die Fehlermeldung zusammenhängen.

## Verbindliche anschließende Untersuchung

Vergleichsstände **79149df**, **f57c62a**, **e6e9ca3**. Den Goldsmith-Abschluss zusätzlich als aktuellen Stand prüfen.

1. Tatsächliche Note-ons, Note-offs und Controller auf **allen 16 Kanälen** im Plugin-Produktionspfad aufnehmen; externe Instrumentierung und internes MIDI getrennt beobachten.
2. Kanalabhängige Regressionen seit Drum-Sequencer-Einführung isolieren, auch bei deaktiviertem Drum-Modul.
3. Gemeinsame MIDI-Notenverwaltung, Note-Ownership und gemeinsame Kanal-/Notenadressen untersuchen.
4. Mute/Solo, einzelne und gemeinsame Soli sowie Drum-Abhörsteuerung prüfen.
5. MIDI-CC-Ausgabe, Abschaltreset und mögliche persistierende Controllerzustände insbesondere auf Kanal 3/4 untersuchen.
6. Parameterinitialisierung, sämtliche Range-Schalter und Zustandsspeicherung prüfen.
7. Preset-/Projektwiederherstellung, unabhängige Instanzen und Plugin-Neustart vergleichen.
8. Wechsel zwischen elektronischer und orchestraler Instrumentierung reproduzieren; Plugin-Parameter und externe Patchzustände getrennt protokollieren.
9. Speicher-, Threading- und Lebensdauerprobleme anhand von reproduzierbaren Fällen, Sanitizern und vorhandenen Host-Fehlerprotokollen isolieren.

Keine spekulativen Reparaturen und keine ungezielten Architekturänderungen. Zunächst reproduzieren, Ursache isolieren, erst danach gezielt korrigieren. Ein bestandener pluginval-Lauf ersetzt keine Reproduktion dieses längeren Studio-One-Ablaufs.

## Anwendernachtrag nach Goldsmith-P1-Hörabnahme (29.11.2026)

Nach vollständigem Studio-One-Neustart sind die zuvor mehrfach beobachteten Plugin-Fehlermeldungen bislang nicht erneut aufgetreten. Die frühere kanalabhängige Bass-Stille könnte nach Anwenderprüfung zumindest teilweise durch eine versehentlich auf +2 statt −2 gesetzte Oktavverschiebung erklärt werden. Beides ist **kein abschließender Ursachennachweis**; die Fälle werden nicht als gelöst geschlossen. Die unerwartet deaktivierten Tonumfangsschalter bleiben ebenfalls ungeklärt.

Der bei Goldsmith P1 nachgewiesene und korrigierte negative Arpeggio-Arrayindex bleibt ein möglicher Zusammenhang für die spätere Stabilitätsuntersuchung. Ohne passende Reproduktion, Hostprotokoll oder vergleichbaren Stacktrace wird er nicht als Ursache der Studio-One-Fehlermeldungen deklariert. Die gezielte Goldsmith-Bass-/Tupferkorrektur beginnt keine allgemeine Stabilitäts- oder Performance-Refaktorierung. Automatische orchestrale CC-Phrasierung ist nicht Bestandteil dieses Pakets.

## Abschließende Untersuchung für 3.0 RC

Dieser ursprüngliche Anwenderbericht bleibt als historische Beobachtung erhalten. Die technische Aufarbeitung mit getrennten Ursachen-/Reproduktionsstatus, gezielten Korrekturen und aktuellen Prüfbelegen wird zentral unter [TECHNICAL_REVIEW.md](../production/3.0/TECHNICAL_REVIEW.md) geführt. Die historische Studio-One-Meldung ist ohne Original-Absturzbericht nicht abschließend kausal zugeordnet; ein inzwischen reproduzierter eigenständiger Lebensdauerfehler darf damit nicht gleichgesetzt werden.
