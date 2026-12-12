# STROMSCORE 4.2 – Prüfung und Grenzen

Praktisch vom Anwender abgenommen: Produktcode **38851cb**. Die Veröffentlichung verändert diesen Code nicht. Die Entfernung des DEV-Suffixes erfolgt über die bereits vorhandene Build-Konfiguration.

## Wiederverwendete gültige Nachweise

- 157 geordnete tatsächliche Prozessor-MIDI-/CC-Vergleiche zu 68df0d9 sowie 36 Exportvergleiche bytegleich, 15 gezielte Windows-Tests und echter LIVE-Test; [RADIO-Bericht](development/4.2/radio/ABSCHLUSS.md).
- Abschließender RADIO-Build mit 48-Minuten-Läufen für X-MAS/Morricone/Rotation, allen elf Stilen, Paketprüfung und pluginval Strictness 8.
- [Stilwechselhäufigkeit](development/4.2/radio-frequency/BERICHT.md): sieben Frequenzen über je 10000 Takte, ASan/UBSan, drei achtstündige exakte XYZ-Vergleiche ohne Rotation, Projektzustand, GUI und 6/6 gezielte Windows-Tests. Windows-Lauf 49023601265, Produktstand 38851cb, erfolgreich.

## Vollständige Release-Abnahme

Die regulären Windows-Regressionen, Linux-Prozessortests in Release und ASan/UBSan sowie alle Kern-/Regressionstests in acht disjunkten Sanitizer-Shards werden ohne Auslassungen ausgeführt. Die Prüfläufe [Windows49025869412](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49025869412) und [Linux49025869414](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49025869414) prüfen511255b8f mit exakt identischem Produktcode zu38851cb. Die Ergebnisse werden vor Veröffentlichung verifiziert und anschließend dauerhaft dokumentiert. Keine Abschwächung oder Deaktivierung von Tests.

## Bekannte Grenzen

Bestehende seltene Kaltstartspitzen sind nicht beseitigt oder verdeckt worden. RADIO plant außerhalb des Audiothreads und benötigt Host-Verarbeitung sowie einen arbeitenden Nachrichten-Thread. Kein allgemeiner Hardware-Echtzeitnachweis. [Messwerte und Grenzen](development/4.2/radio/ABSCHLUSS.md).

Mitschnitt im RAM, begrenzte Kapazität; rechtzeitig exportieren. Keine Audioaufnahme. MIDI-Dateien bilden Samplezeit über Ticks/Tempo ab. Take-Wiedergabe im Stillstand bleibt hinsichtlich der MIDI-Weitergabe hostabhängig.

Keine Homepage-/Bundle-Arbeit. Vorherige Releases bleiben erhalten.

## Testpflege während der Freigabe

Der erste ASan/UBSan-Prozessorlauf hatte54/55Erfolge und eine fehlgeschlagene Tooltip-Rückkehrprüfung. Produktcode unverändert; die Testvoraussetzung Vordergrund/Fokus nach dem Persistenz-Hilfsprozess wird nun ausdrücklich hergestellt und zusätzlich geprüft. Originale Funktionsbedingungen und Zeitgrenzen bleiben erhalten. [Details](releases/4.2-validation/TOOLTIP_TEST.md).

Die abschließenden vollständigen Läufe sind [Linux49028910566](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49028910566) und [Windows49028910569](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49028910569), Stand8fa85a51f mit identischem Produktcode zu38851cb. Der erste Windows-Vollumfang160/160und pluginval Strictness8 ist bereits erfolgreich. Die erneute gesamte Freigabe bleibt bis zum Abschluss aller erforderlichen Gruppen offen.
