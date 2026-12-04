# Gesicherter Zwischenstand Auftrag15

Basis c59ccbd, Aufgabe vollständig in REQUEST.md. Stand der Arbeit: Umsetzung und gezielte Prüfung laufen; noch keine technische oder musikalische Schlussabnahme behauptet.

- CUSTOM erhält einen unverrückbaren metrischen Termin aus WECHSEL statt Maximum beliebig langer Figurenenden. Bestehende Rücknahme-/Latest-target-Logik bleibt.
- Tatsächliche LF/LB-Claims können am Übergabetermin vom normalen geprüften Ziel-Performer übernommen werden. Nicht übernommene Claims werden noch im gleichen Ereignis freigegeben; Releases vor neuen Angriffen schützen endliche Patchpolyphonie. Kein zusätzlicher Notenbesitzer oder separater Performer.
- Bisherige Eintrittsstimmführung bekommt die tatsächlich zuvor gehörte Lage. Verfasste Zielvoicings bleiben geschützt. Vorherige Sequencer-Ursprünge dienen nur als begrenzter Eintrittsvorschlag für die vorhandene Auswahl/Validierung.
- Dark-Synth-Vier-Takt-Konflikt: unabhängige Harmoniequellen dürfen am nominellen Phrasenanfang auf den gewählten Wechselpunkt reagieren; normale Auto-Bass-Präferenzübergabe erhält dasselbe Rasterbudget. Tatsächlicher harmonischer Konflikt bleibt sofort freigabepflichtig.
- Custom-Unruhe intern weiterhin0–1; Anzeige80–100 und verkürzter/vereinheitlichter Mausradweg im Feld/Builder/Drehregler. Kein Remapping des musikalischen Zusatzmodells oder normaler Z-Werte.

Erste Vorab-Produktionsrender: CUSTOM-Fälle06–09 jetzt bei q18 beziehungsweise q32 für Schlag/vierTakte statt immerq24/32. Barry/Herrmann LF A4 ohne Neuanschlag. Dark Synth Vier-Takt-Bass/Harmonie gemeinsamq32 stattq18/q48. Diese Messungen waren vor dem finalen Teststand; abschließende Vergleichsdaten folgen.

Offen: gezielte neue Übergabetests, bestehende Custom-/Bass-/Ausdrucks-/Ownership-/Hosttests, ungerade Takte und12Tonarten, echter Export-/Live-Vergleich, UI beider Themes; reproduzierbare MIDI-A/B-Daten; kritisches Abschlussreview; Windows-DEV-Workflow33 gezielte Gruppen, Paketprüfung/pluginval8 und Download. Keine vollständige Linux-/Sanitizer-Abnahme vorgesehen. Keine Partneränderung.

Lokale Buildumgebung: vorhandenes CMake unter `/workspace/work/build-tools/cmake/data/bin`, Testbuild `/workspace/work/stromscore-4-build`. Vorhandene Bibliotheksheader unter `/workspace/work/juce-sysroot/usr/include` und `/workspace/work/juce-sysroot/usr/include/freetype2` benötigen beide lokale CXX-Includepfade. Dies ist Buildcache-Konfiguration, keine Repository- oder Produktänderung.

Weitere gesicherte Befunde: Der neue Übergabetest besteht (zwölf Tonarten, alle Wechselraster, 3/8/5/8/7/8, Swing, Blockpartitionen, Benutzerprioritäten und sichere Notenbilanz). Eine bestehende Rundungsgrenze von maximal einem Sample bei Swing wird getrennt von musikalischer Payload geprüft; keine Noten-/Controllerabweichung zugelassen. Bestehende Custom-Regression war in5/8 bei97BPM nicht blockgleich: Ursache war ein auf das exakte Blockende gerundeter Übergabetermin, dessen alter Grenzaufruf auf den früheren letzten Sample geklemmt wurde; im nächsten Block entfiel dadurch der erste neue Einsatz. Begrenzte Korrektur ausschließlich am Custom-Dispatcher: altes Segment vor der Grenze beenden und nominale Übernahme am zugehörigen gerundeten Sample ausführen. Die vollständige bestehende Custom-Regression besteht damit im diagnostisch aus dem aktuellen Quelltext gebauten Helfer einschließlich97/120/143,5BPM. Regulär benannte finale Testprogramme werden abschließend erneut gebaut.

Die Korrektur des Dark-Synth-Phrasenkonflikts ist an eine tatsächlich beobachtete XYZ-Bewegung gebunden. Ohne neuen Wunsch bleiben die autorisierte lange Harmoniedauer und die stationäre Materialauswahl unverändert. Kein neuer globaler Auswahlmechanismus.
