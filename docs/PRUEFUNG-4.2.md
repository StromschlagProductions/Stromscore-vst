# STROMSCORE 4.2 – Prüfung und Grenzen

Praktisch vom Anwender abgenommen: Produktcode **38851cb**. Die Veröffentlichung verändert diesen Code nicht. Die Entfernung des DEV-Suffixes erfolgt über die bereits vorhandene Build-Konfiguration.

## Wiederverwendete gültige Nachweise

- 157 geordnete tatsächliche Prozessor-MIDI-/CC-Vergleiche zu68df0d9 sowie36Exportvergleiche bytegleich,15gezielte Windows-Tests und echter LIVE-Test; [RADIO-Bericht](development/4.2/radio/ABSCHLUSS.md).
- Abschließender RADIO-Build mit48-Minuten-Läufen für X-MAS/Morricone/Rotation, allen elf Stilen, Paketprüfung und pluginval Strictness8.
- [Stilwechselhäufigkeit](development/4.2/radio-frequency/BERICHT.md): sieben Frequenzen über je10000Takte, ASan/UBSan, drei achtstündige exakte XYZ-Vergleiche ohne Rotation, Projektzustand, GUI und6/6gezielte Windows-Tests. Windows-Lauf49023601265, Produktstand38851cb, erfolgreich.

## Vollständige Release-Abnahme

Die regulären Windows-Regressionen, Linux-Prozessortests in Release und ASan/UBSan sowie alle Kern-/Regressionstests in acht disjunkten Sanitizer-Shards werden ohne Auslassungen ausgeführt. Die Prüfläufe und Ergebnisse werden vor Veröffentlichung verifiziert und anschließend dauerhaft dokumentiert. Keine Abschwächung oder Deaktivierung von Tests.

## Bekannte Grenzen

Bestehende seltene Kaltstartspitzen sind nicht beseitigt oder verdeckt worden. RADIO plant außerhalb des Audiothreads und benötigt Host-Verarbeitung sowie einen arbeitenden Nachrichten-Thread. Kein allgemeiner Hardware-Echtzeitnachweis. [Messwerte und Grenzen](development/4.2/radio/ABSCHLUSS.md).

Mitschnitt im RAM, begrenzte Kapazität; rechtzeitig exportieren. Keine Audioaufnahme. MIDI-Dateien bilden Samplezeit über Ticks/Tempo ab. Take-Wiedergabe im Stillstand bleibt hinsichtlich der MIDI-Weitergabe hostabhängig.

Keine Homepage-/Bundle-Arbeit. Vorherige Releases bleiben erhalten.
