# Verbindliche Bestandssicherung – Methode und gesicherte Ausgangslage

9. Dezember 2026. **Die Orchestral-Colours-Hörabnahme ist negativ ausgefallen. Weitere musikalische Orchestral-Colours-Entwicklung ist bis auf Weiteres eingestellt. Das Basisorchester hat absolute Priorität.** Diese Untersuchung ändert weder Runtime noch GUI, Datenkataloge oder das offizielle Release.

## Sicherung

Der vollständige vorherige Entwicklungsstand 056b185, einschließlich Source, Korrekturen, Dokumentation, MIDI-Referenzen, Prüfprotokollen und den dauerhaft archivierten Windows-Paketen, ist unverändert erhalten. Zusätzlicher dauerhafter Referenzbranch: `archive/oc-paused-20261209-056b185`. Die Untersuchung erfolgt getrennt auf `research/base-orchestra-preservation-5.0`.

Verglichen werden **neue direkte Aufnahmen**:

- musikalisch akzeptierte 4.x-Runtime `600748dc9e5523583a2e1b0a39c8902a7665eb14`;
- aktueller 5.0-Source-Stand `056b185` (musikalische Runtime/GUI-Source 21b7f82, Folgecommits nur Nachweise);
- für jeden Unterschied zusätzlich neu gerenderter kausaler Zwischenstand `97f5f0f`, also Orchestral Colours P1/P2 vor Musical Refinement I.

Die dritte Version dient nur zur Ursachentrennung. Sie ersetzt nicht den direkten 600748d/aktueller-5.0-Vergleich. Bisherige indirekte Vergleichsnachweise sind keine Messgrundlage dieser Aufnahme.

## Provenienz

Unveränderte Source-Verzeichnisse werden direkt aus Git exportiert und byteweise gegen Git überprüft. Derselbe Recorder wird separat gegen jeden Source-Stand gebaut. Baseline und Zwischenstand verwenden ihre eigenen tatsächlichen Processor-, Editor-, Bridge- und Drum-Objekte; lediglich JUCE/Systembibliotheken und Assets stammen aus derselben Buildumgebung. Die Linkmaps belegen, dass die alten Proben keine aktuelle Processor-/Editor-Implementierung aus dem gemeinsamen Bibliotheksarchiv übernehmen. Compiler-/Linkerbefehle und Binary-/Source-Prüfsummen stehen in `validation/PROVENANCE.json`. Technische Produktversions-Builddefinitionen der gemeinsamen Diagnoseumgebung beeinflussen keine musikalischen Eingaben.

Keine erzwungenen Katalogindizes. Keine Änderungen oder Ablationen in Produktquellen. Diagnoserecorder und Daten liegen ausschließlich unter diesem Rechercheverzeichnis beziehungsweise in privaten Exportordnern.

## Tatsächlicher Prozessor: identische Eingaben

`CASES.json` und die einzelnen `inputs/*.json` enthalten die exakten Ausgangseinstellungen und Verläufe. 1.409 Hauptfälle sowie 228 ergänzende Fälle und zwölf zusätzliche Drums-/Verfügbarkeitsfälle umfassen:

- elf bestehende Stile plus CUSTOM mit drei tatsächlich gespeicherten Feldern, mit/ohne JAM;
- statische Punkte, langsame horizontale/vertikale/diagonale Fahrten, schnelle Fahrten, Positionssprünge und zusätzliche Eckbereiche;
- feinere UNRUHE-Stützstellen bis 100 %, einschließlich 79/80/85/90/95 %, zusätzlichen kontinuierlichen UNRUHE-Verlauf;
- mehrere Seeds, Dichte/Folgen/Motiv-/Melodieschalter, Mute, Drums, tonalen Stich, Kanal- und Instrumenteinstellungen;
- 44,1/48 kHz, verschiedene Blockgrößen, Swing, Tonarten und 3/8, 5/8, 7/8;
- Stop/Fortsetzen, Rückkehr zum Anfang, kalten und warmen Seek, wiederholte Looppositionen, HARMONIE HALTEN, Änderungen während Stop sowie CC-Ab-/Anschaltung.

Der aktuelle Prozessor erhält explizit **Palette AUS**. Zusätzliche Kontrollfälle konfigurieren die nicht verfügbaren Farben trotzdem mit Solo, kollidierenden MIDI-Kanälen, Oktavverschiebung und Artikulationsautomatik. Diese Einstellungen müssen bei Palette AUS wirkungslos bleiben. Zwölf diagnostisch manipulierte CUSTOM-Metadatenvarianten wurden wegen nicht passender Materialprüfsumme ausgeschlossen und als Negativfälle dokumentiert. Sie gelten nicht als musikalische Vergleichseingaben. Zusätzlich unterscheiden 144 neue tatsächliche Prozessoraufnahmen dynamisch wechselnde Artikulationseinstellungen von den übrigen inaktiven Zusatzeinstellungen.

Sämtliche ausgegebenen MIDI-Bytes auf allen 16 Kanälen werden mit Sampleposition gespeichert, einschließlich CC und Stop-/Sicherheitsmeldungen. **Keine Ausgabe wird herausgefiltert, um Gleichheit herzustellen.** Die öffentlichen LIVE-Snapshots erfassen Harmonie, wirksame Position und tatsächlich geplante/gehörte Rollenquellen. Neue, nicht verfügbare Rollen und reine Beobachtungsmetadaten werden separat von musikalischen Unterschieden ausgewiesen.

Die Diagnosen laufen parallel als unabhängige Prozesse, um die zahlreichen musikalischen Renderings zu beschleunigen. Es handelt sich nicht um Performance-Messungen; keine Aussage über maximale Blockzeit aus diesen parallelen Läufen.

## Dichtes Auswahlraster

Die unveränderte tatsächliche Generatorauswahl wird außerdem in einem Raster mit 15 X- und 15 Y-Stützstellen, 17 UNRUHE-Werten und zwei Seeds direkt pro Ausgangsstand ausgeführt: 84.150 frische Auswahlen je Version für die elf Stile. Dies misst das anfängliche Materialfeld, nicht das vollständige spätere autonome Spielverhalten. CUSTOM wird durch die tatsächlichen Prozessor-/Feldverläufe geprüft und nicht durch einen erfundenen generischen Katalog ersetzt.

## Auswertung

Bytegleichheit, vollständige Notenereignisse, CC-Verläufe und Harmonie-/Rollenquellen werden getrennt verglichen. Dazu tatsächliche Gates, Velocities, Tonfolgen und Textur. Eine ausgeglichene Notenbilanz allein ist kein musikalischer Gleichheitsnachweis.

Jede Abweichung wird einer beauftragten Refinement-I-Fehlerkorrektur, einer unbeabsichtigten Orchestral-Colours-Wirkung, einer sonstigen unbeabsichtigten Änderung oder einer noch nicht geklärten Ursache zugeordnet. Ein Unterschied allein innerhalb eines Refinement-Commits ist noch kein Beweis seiner musikalischen Berechtigung. Konkrete Ausgabefolgen und gegebenenfalls zusätzliche private Ursachenprüfungen sind entscheidend.

Die praktischen Klangqualitäten der neuen Instrumente werden nicht erneut verteidigt oder hiermit freigegeben. Die abschließende Aussage betrifft die nachweisbare Erhaltung des bewährten Basisorchesters innerhalb der konkret dokumentierten Prüfmatrix. Ein endliches Raster ist keine Vollprüfung sämtlicher denkbarer Einstellungen.

## Abschluss

Die direkte Auswertung ist abgeschlossen: [Vergleichsbericht](BASE_ORCHESTRA_COMPARISON.md). Keine uneingeschränkte Bestandsgarantie: Kategorie 2 ist reproduziert, ein Kategorie-4-Teilbefund bleibt offen. Alle Rohaufnahmen und Diagnosewerkzeuge sind dauerhaft gesichert. Die ausschließlich neu erstellten Diagnoseprogramme sind keine Runtime-Änderungen. Keine neue Windows-/Sanitizer-Prüfung und kein neuer Produktbuild als Abnahme dieser Untersuchung behauptet.
