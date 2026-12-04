# Gesicherter Zwischenstand Auftrag15

Abschlussfortschritt 4.12.2026: endgültige gezielte lokale Prüfung nach letzter
Runtime-Änderung bestanden, 3/3 Kern- und 11/11 Prozessorgruppen. 79 endgültige
Produktionspaare und acht stationäre128-Takt-Streams erneut gegen gesicherte
Referenzen geprüft. Bericht IMPLEMENTATION_15.md, neun MIDI-A/B-Paare und PDF
erstellt. Die nachfolgenden historischen Notizen beschreiben Zwischenstände;
maßgeblich sind finale XML/COMPARISON/STATIONARY128 und der Abschlussbericht.
Produkt-/Nachweisstand2d03a89 gepusht; gemeinsamer Windows-Lauf47286385643
mit dev_targeted/publish=false erfolgreich:33/33 CTests,9/9LIVE,7/7Paketprüfer,
pluginvalStrictness8 SUCCESS. Artefakt15819150587 tatsächlich rückgeladen und
CRC/SHA/x64/Version erneut geprüft. Resultat/Originalnachweise unter validation/windows,
Download/Anleitung in TESTBUILD_15.md. Stopp zur akustischen Anwenderabnahme.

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

Musikalische Abschlussprüfung: Der Vier-Takt-Fall Drama→Ruhe zeigte im ersten Patch eine künstliche Warte-Stille von4,95s, weil die ersten Zellenenden statt der letzten vollständigen Grenzen innerhalb des Budgets verwendet wurden. Die gemeinsame Rollenentscheidung erlaubt nun normale vollständige Begleitzyklen bis zur letzten passenden Grenze. Im tatsächlichen Vergleich bleibt nur0,15s gemeinsame Gate-Pause; keine neue Aktivitätsquote oder neue Notenfigur. Ganze gestartete Motive können früher abschließen; neue alte Melodiefragmente werden nicht zum bloßen Auffüllen der Frist begonnen.

Unveränderte unabhängige Sequencer bei gleicher harmonischer Grundlage erhalten Ursprung, letztes Ereignis und Freeze-Fenster, sofern Zielreferenz und Benutzerkontrollen passen. Die normale bestehende Kontext-/Fähigkeitsprüfung bleibt danach zuständig. Keine pauschale globale Phasenrücksetzung.

Zwischenstand Nachweise:79×24-Takt-Renderings pro Seite (75 ursprüngliche Referenzen plus ein zusätzlicher echter Liegeflächenfall mit vier Rastern). Zusätzlicher Liegeflächenfall: Barry-Fläche klingt vor der Anfrage tatsächlich; Übergang zu Dark Synth bei vierTakten kann C4 ohne Neuanschlag übernehmen, bei kurzem inkompatiblem Budget darf ein klarer Schnitt bleiben. Acht stationäre128-Takt-Streams einschließlich CC bytegleich zur Referenz. GUI beider Themes bestanden über das bestehende Skript scripts/headless_realtime.py; die nackte Xvfb-Umgebung hatte ohne dessen Standard-Window-Atoms X11-Fehler. Temporäre entpackte Trace-Dubletten wurden nach Prüfung der gesicherten ZIPs entfernt, um den begrenzten lokalen Plattenplatz zu erhalten. Archivierte Originale und Repository-Dateien bleiben erhalten.
