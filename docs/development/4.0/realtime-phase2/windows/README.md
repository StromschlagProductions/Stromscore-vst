# Windows-DEV-Testbuild – Performance Phase 2

**Build121671b**, Version4.0DEV. Vergleichsbasis: praktisch abgenommenes71d9673. Keine musikalischen Änderungen.

- [Direktes dauerhaft gesichertes Installations-ZIP](https://raw.githubusercontent.com/StromschlagProductions/Stromscore-vst/fix/realtime-performance-phase2/docs/development/4.0/realtime-phase2/windows/Stromscore-v4.0-DEV-121671b-Windows-VST3.zip)
- [Originales GitHub-Actions-Artefakt](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47881336983/artifacts/16089951958)
- [Erfolgreicher Prüflauf](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47881336983)
- [Vollständiger Bericht](../PERFORMANCE_REPORT.md), [Messergebnisse](../MEASUREMENTS.md), [Prüfnachweis](VERIFICATION.json).

SHA-256:

```text
a5d0a681e0ce8cc720272364e7525757d7ce14ad45dcaec4bfcbe932b9c19bdb
```

## Installation und praktischer Vergleich

Studio One schließen. Das ZIP entpacken und den vollständigen enthaltenen Ordner `Stromscore.vst3` am bisherigen DEV-Pluginort einsetzen, üblicherweise `C:\Program Files\Common Files\VST3\`. Es gibt keinen zusätzlichen Installer und keine neue Bedienung. Dies ist ein DEV-Ersatz derselben Pluginidentität, keine parallele neue Pluginversion.

Für den Vergleich dieselben Einstellungen wie beim positiven Test von71d9673 verwenden:64Samples, Dropout-SchutzNiedrig, gleiches Projekt, Instrumentarium und CC. Williams und Herrmann mehrere Minuten an unveränderter Position laufen lassen, anschließend dieselben ruhigen und schnellen Feldfahrten wiederholen. Wiedergabestart getrennt von laufender autonomer Entwicklung beurteilen. Erwartet wird dieselbe Musik mit weiteren CPU-Reserven. Prozentangaben des Cloud-Runners sind keine Vorhersage für einen anderen Laptop.

## Nachgewiesenes Ergebnis und Grenzen

Windows-Vergleichsmatrix: typischerweise50,1% weniger Verarbeitungszeit bei Herrmann,37,3% bei Williams. Thread-Zyklen bestätigen die Entlastung. Nachher keine Budgetüberschreitung während der laufenden Musik; die verbleibenden18 Fälle betreffen ausschließlich den ersten Callback bei64Samples. Gezielte Matrix, keine Garantie für beliebige Projekte/HW. Seltene Linux-Spitzen bleiben offen und sind im Bericht ohne Wegfiltern enthalten.

1.620 vollständige exakte Noten-/CC-Vergleiche;412 gepaarte Standard-/Langlauf-Pluginfälle (194Linux,194Windows,24Langläufe) ohne MIDI-/CC-Abweichung; zusätzliche vollständige Byte-Vergleiche tatsächlicher Plugintraces.68/68 native Windows-Tests ohne Fehler/Skip, neun echte LIVE-Prüfgruppen, sieben Paketprüfer-Tests, pluginval Strictness8, heruntergeladenes ZIP/CRC/AMD64/Version/Prüfsumme bestanden. Geprüfte und ausgelieferte Quellbäume stimmen überein; spätere Dokumentationscommits ändern die getesteten Quellen nicht.

Release4.0, Musikvokabular, Bedienung und Referenzstände bleiben unverändert. Kein Release, kein Tag. Keine weitere Runtime-Mikrooptimierung in diesem Paket. M6.2/M7 wurden nicht begonnen; nach diesem Meilenstein Entwicklungsstopp.
