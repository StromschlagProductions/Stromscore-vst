# Hand- und Atembewertung der vorhandenen Sätze

9. Dezember2026. Keine neuen Sätze importiert, keine Töne entfernt und kein automatisches Arpeggieren.

## B01 – tatsächlich aufgelöste Klavierhände

Der bestehende Pianoplan erhält jetzt eine begrenzte Handzuordnung nach der tatsächlichen harmonischen Tonauflösung. Jeder Einsatz wird zusammen mit seinen noch gehaltenen Noten betrachtet. Ist die rechte Hand über16Halbtöne weit, darf ihr tiefster **neu angeschlagener** Ton zur linken Hand wechseln, sofern deren gesamte gehaltene Lage dann höchstens16Halbtöne umfasst. Bereits gehaltene Tasten werden nicht rückwirkend umetikettiert. Tonhöhe, Beginn, Ende, Velocity und Reihenfolge ändern sich nicht.

Die aus der Quelle stammende Hand-/Bassaufgabe bleibt separat erhalten. Eine für die Greifbarkeit nach links verteilte rechte Hand erhält dadurch insbesondere **keine neue Bassübernahme** und schaltet LB/KB nicht zusätzlich ab. Im gemeinsamen MIDI-Ausgang sind Hände ohnehin keine getrennten Kanäle. Die abgeleitete Zuordnung ist eine Satzinformation des vorbereiteten Plans, kein neuer Parameter und keine musikalische Zulassungssperre.

Vier Zustände: innerhalb der vorhandenen Griffweitenrichtlinie; rein umverteilt; weiterhin weite virtuelle OC-P08-Geste; anderer noch zu beurteilender weiter Satz. „Innerhalb16“ ist keine Behauptung, jeder Pianist könne jede Dezime greifen. Die Bezeichnung einer weiten OC-P08-Geste benennt ihre dramatisch-orchestrale Funktion, keine akustische Qualitätsfreigabe.

Der tatsächliche natürliche Neutral-Fall bei XY/Z50/50/50, D, Seed23, q64 wird gezielt geprüft: OC-P08, D7♭9, D1/D2/D3/A3/E♭4/F♯4/C5. Größte rechte Hand22Halbtöne; eine reine Handumverteilung löst diesen Fall nicht. Er bleibt **unverändert hörbar**, wird aber nicht mehr als ungeprüft normaler Zweihandsatz behandelt. Die frühere Gesamtregisterprüfung alleine genügte dafür nicht.

### Konkrete Alternativen – nur zur späteren musikalischen Entscheidung

- **Original:** D1/D2 in der LH, D3/A3/E♭4/F♯4/C5 in der RH. Bewusst sehr weite virtuelle Orchesterklanggeste, heller oberer Abschluss und starker tiefer Grundton. Keine Änderung in diesem Meilenstein.
- **Engerer zweihändiger Vorschlag:** LH D2/A2/D3; RH C4/E♭4/F♯4/D5. Sieben verschiedene Tasten, identische Tonklassen und dieselben Verdopplungsanzahlen wie das Original; Handweiten12/14Halbtöne. Das ist jedoch eine **andere Oktavanordnung**, keine reine Handumverteilung. Der tiefe D1-Impuls entfällt zugunsten einer hohen D5-Spitze; deshalb nicht automatisch implementiert.
- **Trägerentscheidung:** die ursprüngliche breite Harmonie bleibt beim gehaltenen Orchesterträger und der Klavierakzent verwendet eine ausdrücklich neu zu beurteilende reduzierte Aufgabe. Diese Variante wäre eine kompositorische Entscheidung; keine versteckte automatische Farbtonlöschung.

Die charakteristische kleine NoneE♭, große TerzF♯ und kleine SeptimeC bleiben in der beschriebenen engeren Alternative enthalten. Eine automatische pauschale Wahl dieser Alternative wäre durch die gegenwärtige akustische Evidenz nicht begründet. Bereits kanonisch dokumentierte OC-P03/AM-H06-Fälle mit17/18Halbton-Handweiten bleiben ebenfalls Prüfstellen, keine neuen Materialimporte.

## D01 – Bindung, Einzelspieler und Ensemble

Die neuen Ausgabefelder beschreiben Instrumentengruppen. Ein Hornensemble kann einen Ton mit versetzter Atmung weitertragen; ein einzelner Solohornpart benötigt eine reale Atemstelle. Ein MIDI-Gate allein codiert diese interne Ensembleverteilung nicht.

Im vorhandenen generischen Neutral-Satz510017 klingt C3/60 bei q368,400 und432 jeweils24Viertel(6Takte,14,4Sekunden bei100BPM). Die kanonische P1-Ausgangsregel nennt spätestens4Takte mit mindestens240Ticks Lücke. Dieser generische Runtime-Satz ist jedoch eine zusätzliche gruppenbezogene Ableitung, keine direkt notierte Einzelstimme aus den16 konkreten Partituren. Die Differenz ist deshalb eine echte offene Satz-/Interpretationsfrage und kein Beweis eines technischen Hängers.

**Erhalten:** gültige physische Gemeinsamtöne, vollständige Quellperioden, notierte Atem-/Pausenstellen der konkreten Sätze und voneinander getrennte Herrmann-Komponenten. Keine pauschale Vier-Takt-Abschaltung und keine obligatorische Neuartikulation eines Gemeinsamttons. Die neue Blech-CC-Anbindung gestaltet einen gehaltenen Gedanken, erzeugt aber keine behauptete physische Atempause.

**Akustische Entscheidung:** generischen Hornsatz als Ensembleliegen mit geeignetem Patch abnehmen oder eine konkrete Einzelspielerfassung mit benannten Teilphrasenschlüssen beauftragen. Im Beispiel wäre die vorhandene Phrasengrenze q384 eine mögliche Stelle für eine zu prüfende Einzelstimmen-Lücke, während ein anderer gültiger Träger den Gesamtklang hält. Nicht als neue allgemeine4Takt-Regel oder als schon implementierter Eingriff ausgeben.

Die Untersuchung und ihre Grenzen sind damit vertieft dokumentiert. Es wurde keine eindeutige notierte Atemlücke nachweislich fehlerhaft entfernt, die ohne musikalische Grundsatzentscheidung automatisch neu eingefügt werden müsste. Wo ein konkreter Bass-/Instrumentenübergang dagegen einen unbeabsichtigten Null-Gate erzeugte, wurde die tatsächliche Ausführungsreihenfolge in A03 korrigiert.
