# Musikalisch abgenommene Referenz: Musical Morphing `3c1ced0`

5. Dezember 2026. **Ausdrückliche positive Anwender-Hörabnahme in Studio One.** Diese Abnahme ist die musikalische Referenz für die anschließende Verallgemeinerung.

Der Anwender bestätigt organische Übergänge, nachvollziehbare Steigerung bei langsamer XY-Bewegung, den Übergang von gehaltenem zu rhythmischem Bass, natürlich hinzukommende Arpeggiofiguren und musikalischen Zusammenhang bei wahrnehmbarer Veränderung. Das Spielgefühl im unteren John-Barry-Feld ist deutlich verbessert. Die zuvor problematische untere linke Ecke wird beim praktischen Spielen dieses Prototyps nicht mehr als störend empfunden. Dieses Ergebnis entspricht ausdrücklich der gewünschten Entwicklungsrichtung.

Das subjektive positive Gesamturteil ist maßgeblich; die Referenz wird nicht nachträglich wegen einzelner unveränderter Pixelpositionen oder geringer Anschlagszahlen abgewertet. Es ist keine Aussage, dass bereits alle Stile, sämtliche UNRUHE-Werte, Taktarten und CUSTOM-Felder als allgemeines Morphingsystem abgenommen wären.

## Unveränderlich zugeordneter Stand

- Buildcommit: **`3c1ced0e8a792945cccf853e3fc8cb40e67c6468`**.
- Source-Baum: `db3574518686a313206eeba320ab3398cdf67f5b`.
- Harmonie-/Vorlagendatenbaum: `afaf8d9efcf6e83b33326c1ed2be837bef2e82be`.
- V9 und Rhythmuscache-Korrektur `126155d` enthalten. **V11 ausgeschlossen.**
- [Bisheriger Implementierungs- und Prüfbericht](BARRY_MORPH_P1.md), [22 A/B-MIDI-Dateien](barry-morph-p1/results/MIDI_AB.zip), [Rohereignisse](barry-morph-p1/results/RAW.zip), [Messdaten](barry-morph-p1/results/RESULTS.json), [Windows-Nachweise](barry-morph-p1/windows/VERIFICATION.json).
- Originale Prüfung: 48/48 Windows-DEV-Tests, 9/9 LIVE-Prüfgruppen, pluginval Strictness 8, 7/7 Paketprüfer-Tests. Diese bestandenen Prüfungen werden hier dokumentiert, nicht erneut als frisch ausgeführte Tests ausgegeben.

Das bereits geprüfte Windows-Installations-ZIP ist zusätzlich [dauerhaft im Referenzverzeichnis archiviert](accepted/musical-morphing-3c1ced0/Stromscore-v4.0-DEV-3c1ced0-Windows-VST3.zip), damit der spätere A/B-Hörvergleich nicht vom Ablauf des Actions-Artefakts abhängt. **Kein neuer Build.** [Manifest und Prüfsummen](accepted/musical-morphing-3c1ced0/REFERENCE.json) binden Binärpaket, Quellbäume und musikalische Belege zusammen. Die Quellhistorie ist vollständig über den oben genannten Gitcommit erhalten; eine weitere Kopie der gesamten Engine ist dafür nicht nötig.

## Verbindlicher Vergleich bei späteren Änderungen

1. Zunächst die Datenumstellung ohne beabsichtigte Musikänderung: dieselben Eingaben müssen dieselben Note-ons, Note-offs, CC-Verläufe und Zeitpunkte erzeugen.
2. Danach ausdrücklich geänderte Erreichbarkeit, insbesondere UNRUHE 0: die freigegebenen Farbstimmen, gemeinsamen Töne, Bass-Eintrittsartikulationen und organischen Hin-/Rückwege als musikalische Zielverläufe erhalten. Die Erweiterung darf außerhalb des bislang abgedeckten Gebiets neue sinnvolle Ergebnisse liefern.
3. Langsam, Umkehr, schnelle Sprünge, statisches XY und identische Abläufe ohne Handbewegung getrennt vergleichen. Autonome Wechsel sind kein Eingriffsbeweis.
4. Ausgewogene Notenbilanz und hohe Testzahlen ersetzen die praktische Hörabnahme nicht. Keine Optimierung auf möglichst viele Anschläge oder möglichst wenige gemeinsame Anschläge.

Keine allgemeine Morphingimplementierung, neuen Bedienparameter oder Änderungen am offiziellen Release sind mit diesem Referenzdokument verbunden. Nächste Schritte: [Architektur und Entwicklungsplan](MUSICAL_MORPHING_GENERALIZATION.md).
