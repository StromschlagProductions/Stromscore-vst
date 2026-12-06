# Windows-DEV-Testbuild zur Performance-Abnahme

**Build71d9673**, Version4.0DEV, 6. Dezember2026. Nur die nachgewiesene redundante Planungsarbeit wurde optimiert. Musikalische M6-Referenzebc9dac bleibt unverändert. Kein Release, kein Tag; M6.2/M7 bleiben gestoppt.

- [Direktes dauerhaft gesichertes Installations-ZIP](https://github.com/StromschlagProductions/Stromscore-vst/raw/refs/heads/fix/morphing-realtime-regression/docs/development/4.0/realtime-regression/windows/Stromscore-v4.0-DEV-71d9673-Windows-VST3.zip)
- [Originales GitHub-Actions-Artefakt](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47697338414/artifacts/16009355514)
- [Erfolgreicher Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47697338414)
- [Prüfnachweis](VERIFICATION.json), [vollständiger Bericht](../PERFORMANCE_REPORT.md), [Messdatenübersicht](../MEASUREMENTS.md).

SHA-256 des eigentlichen Installations-ZIPs:

```text
e697844888dc5664a9899457904fb6070fe15875256f1be24c57d0b259d67709
```

## Installation und gezielter Hör-/Performancevergleich

Studio One schließen. ZIP entpacken und den enthaltenen vollständigen Ordner `Stromscore.vst3` am bisherigen DEV-Pluginort einsetzen, üblicherweise `C:\Program Files\Common Files\VST3\`. Es gibt keinen zusätzlichen Installer und keine neue Bedienung. Dies ist ein DEV-Ersatz desselben Plugins, keine parallele neue Pluginidentität. Das offizielle GitHub-Release4.0 wurde nicht verändert.

Dasselbe DAW-Projekt mit denselben Instrumenten, CC-, Routing- und Puffereinstellungen verwenden. Insbesondere Herrmann X17/Y30–37, UNRUHE0, AUTO, unbegrenzt ohne Fahrt/Aufbau: erst starten und verweilen, dann langsam kreisen, hektisch bewegen und Materialgrenzen mehrfach überschreiten. Williams und das eigene CUSTOM-Feld entsprechend prüfen, zusätzlich UNRUHE50/100. Wiedergabestart von Spitzen während der laufenden Musik unterscheiden. Puffer, Samplerate und Zeitpunkt erneuter Aussetzer festhalten.

## Abnahmestand und Grenzen

68/68 native Funktionstests, neun echte LIVE-Prüfgruppen, sieben Paketprüfer-Tests, pluginval Strictness8 sowie heruntergeladenes ZIP/CRC/AMD64/Version/Prüfsumme bestanden. Zusätzlich170 gepaarte tatsächliche Windows-Prozessormessungen gegenebc9dac ohne MIDI-/CC-Abweichung. Identität von geprüftem und ausgeliefertem Produktbaum nachgewiesen; spätere Dokumentationscommits verändern die getesteten Quellen nicht.

Windows-Hauptbefund: Herrmann9.323→10 und Williams9.114→16 gemessene Budgetüberschreitungen in der dokumentierten Matrix. Sämtliche26 verbleibenden Fälle bei64Samples, überwiegend beim Start. Bei128–1024Samples blieb diese Matrix nach Korrektur innerhalb des Budgets. Keine Garantie für beliebige Projekte/CPUs; lokale Linux-Läufe enthalten außerdem verbleibende, teilweise nicht ortsfest reproduzierbare Spitzen. Der Bericht weist diese ausdrücklich aus. **Praktische Performance-Abnahme in Studio One steht aus.** Keine pauschale musikalische oder technische Produktionsfreigabe.
