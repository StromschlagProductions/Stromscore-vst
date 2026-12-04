# Windows-Hörtest: harmonische Reaktion und Rollenübergaben

Buildstand **9c4022c**, Version **4.0 DEV**, Branch `develop/stromscore-4.0`.
Enthält die harmonischen Korrekturen ba1a059/e407a07 und die rollenübergreifenden Wiedereinstiegskorrekturen 770b274. Die anschließende Änderung betrifft ausschließlich den Windows-DEV-Prüfumfang. Keine weiteren Änderungen an CUSTOM-Motivik, Tonbindungen, Sequencern oder Komponistenprofilen.

Windows-Lauf: https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47412995646

Status bei Vorbereitung dieses Dokuments: Prüfung läuft. Ein Download wird erst nach abgeschlossener Validierung als geprüft bezeichnet.

## Installation in Studio One Pro 8

1. Studio One schließen und den bisherigen vollständigen Ordner `Stromscore.vst3` sichern.
2. GitHub-Artefakt herunterladen und entpacken. Das darin enthaltene `Stromscore-v4.0-DEV-9c4022c-Windows-VST3.zip` ebenfalls entpacken.
3. Den vollständigen Ordner `Stromscore.vst3` nach `C:\Program Files\Common Files\VST3\` kopieren. Keine einzelne Binärdatei aus dem Bundle herauslösen und keine zweite Plugin-Kopie unter anderem Namen daneben installieren.
4. Studio One starten, gegebenenfalls Plugins neu einlesen. Die Oberfläche soll **4.0 DEV** anzeigen. Routing und externe Instrumente wie bisher verwenden. Die Plugin-Identität bleibt dieselbe, damit die bisherigen Projekte weiterverwendet werden können.

Das offizielle Release wird nicht geändert. Die lokale DEV-Installation kann durch Wiederherstellen der gesicherten Plugin-Kopie zurückgenommen werden.

## Praktische Hörabnahme

- Zunächst mit der vorhandenen Anwenderpalette arbeiten: JG-H-065 → JW-H14 sowie JG-H-018, JG-H-074 und JW-H10. Diese gespeicherten Interpretationen sind für den tatsächlichen Hörvergleich aussagekräftiger als eine nachgebaute Palette nur mit gleichen Harmonienamen.
- D, 4/4, 100 BPM, Dichte 100 %, unbegrenzt ohne Fahrt/Aufbau, HARMONIE HALTEN AUS. Melodie, Legato und Motiv wie bisher aktiv. CC1/CC11 zunächst wie im Anwenderfall 60–127.
- Fläche/Bass/AR Auto und Follow EIN. Erst Wechsel zum nächsten Schlag, danach Takt und vier Takte prüfen. Langsame Fahrten, schnelle Fahrten, große Sprünge sowie einige Takte unveränderte Position kombinieren.
- Besonders auf Fläche/Bass bei der tatsächlichen Materialübernahme achten. Beim rekonstruierten JG-H-065 → JW-H14 fehlte zuvor der gehaltene Flächeneinsatz für 3,6 Sekunden; dieser konkrete technische Aussetzer ist korrigiert.
- Anschließend Neutral, Barry und Williams im normalen Feld mit denselben Bedienbewegungen vergleichen. Mute/Solo-Rückkehr, Kanalwechsel und manuell rhythmisch → gehalten ebenfalls kurz ausprobieren.
- Mindestens 64 Takte (bei 100 BPM: 2:33,6 Minuten) pro längerer Fahrt. Auch bei unverändertem XYZ weiterlaufen lassen, damit autonome Entwicklung hörbar wird.

Bewusste Pausen von Melodie/Gegenstimme und ein Wechsel von gehaltenem Bass zu kurzen Bassimpulsen bleiben möglich. Gegenstand der Abnahme sind verschwundene unbeabsichtigte Lücken, organische Übergaben und praktische Spielbarkeit. Die verbleibende musikalische Bewertung des CUSTOM-Motivneustarts wurde nicht durch neue Auffülllogik vorweggenommen.

Weitere Messungen und reale MIDI-A/B-Beispiele: [ROLE_DROPOUT_AUDIT.md](ROLE_DROPOUT_AUDIT.md) und [MIDI_LISTENING.zip](role-activity-audit/results/MIDI_LISTENING.zip).
