# Echtzeit-Regressionsuntersuchung – Arbeitsstand

Die musikalische Entwicklung und das organische Spielgefühl von ebc9dac werden gemäß Anwenderbericht positiv bewertet. Wegen schwerer CPU-Spitzen in Studio One Pro8 ist dieser Stand **nicht performance-abgenommen**. M6.2/M7 und andere musikalische Erweiterungen sind gestoppt. Sämtliche Referenzen und Release4.0 bleiben unverändert.

Untersuchung auf `fix/morphing-realtime-regression`, zunächst ohne Produktänderung. Auftrag vollständig unter AUFTRAG.md. Neue öffentliche APVTS-/Host-Steuerung und tatsächliche processBlock-Aufrufe; optimierte historische Builds, gleiche JUCE-/Assetbasis. Die zeitnehmende Messung enthält weder Dateiausgabe noch GUI-Arbeit; Diagnose und MIDI-Hash danach. CPU-Uhr des ausführenden Threads und monotone Wandzeit werden getrennt erfasst. Quantile/Maxima/Budgetüberschreitungen und langsamste musikalische Zustände werden aufbewahrt.

Erste Vergleichsstände M4/03d62ff, M5/c716dd9 und M6/ebc9dac. Unterer Herrmann-/Williams-Bereich, insbesondere X17/Y30–37, hat Vorrang. Noch keine Ursache bestätigt und noch keine Runtime-Korrektur in diesem Zwischenstand.
