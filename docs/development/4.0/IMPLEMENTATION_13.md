# Auftrag 13 – CUSTOM JAM

Basis `f7ab04f` auf `develop/stromscore-4.0`, Version **4.0 DEV**. Die praktische Abnahme der Ausdrucksautomatik aus Auftrag 12 ist ausdrücklich positiv; deren Implementation und Gestendaten bleiben unverändert.

## Bedienung und gemeinsamer Produktionspfad

Der bestehende Custom Builder besitzt **EDIT / JAM**. EDIT behält die bisherige Punktbearbeitung. JAM wählt CUSTOM, aktiviert das ausgewählte Feld und verwendet dieselben automatisierbaren XY-Parameter und dieselbe musikalische Übergangsplanung wie die Hauptansicht. Ein Klick/Zug bewegt ausschließlich den orangefarbenen Spielpunkt. Die Materialpunkte einschließlich Namen, Positionen, Voronoi-Geometrie und Identitäten bleiben unverändert.

Bearbeitungsfunktionen sind in JAM gesperrt; Feldwahl und Speichern bleiben verfügbar. EDIT/JAM startet oder stoppt weder Hosttransport noch Vorhören. Laufende Figuren dürfen unter der bestehenden Custom-Übergangslogik ausspielen. EDIT organisiert das Feld nicht neu und beendet nicht die laufende Custom-Musik.

Orange eckige Markierung und hervorgehobene Region zeigen das angezielte Material, ein heller Ring das übernommene Material während Wiedergabe. Die kompakte vorhandene Statuszeile unterscheidet Ziel/Klingt beziehungsweise gestoppten Transport. Bei einem noch klingenden Material außerhalb des neu gewählten Feldes dient dessen Herkunftsname als Rückmeldung. Leere Felder und HARMONIE HALTEN behalten ihr bisheriges Verhalten.

## Zusätzliche Custom-Unruhe

Neuer eigenständiger Hostparameter **`customUnruhe`**, Werte 0–1, Default 0; Reglerdarstellung **AUS – MAX**. Wert und EDIT/JAM-Zustand werden im Projekt gespeichert. Der Performancewert gehört weder zur gespeicherten Spielart noch zur Feldgeometrie oder Materialidentität. Ältere Projekte ohne den Parameter laden ihn mit0.

Der Regler und das Mausrad im großen JAM-Feld wirken auf denselben Parameter. Die Hauptansicht verwendet im CUSTOM-Modus beim Mausrad/Unruhe-Balken ebenfalls diesen Wert. Beim Rückwechsel zu normalen Stilen erscheint und wirkt wieder der separat erhaltene normale Z-Wert. Bestehende normale MIDI-/LIVE-Z-Befehle werden nicht umgedeutet.

Die Zusatzspannung wird **nicht global auf Z=80–100% abgebildet**. Nur zwei bereits vorhandene Verbraucher erhalten die Zusatzabsicht:

- Der kurze hohe Riss auf KF verwendet sein bisheriges Einsatzraster, Halbtonzellen, optionale zweite Stöße und vorhandene oberste Reibungsnote. Die Stärke orientiert sich am bisherigen Riss-Extrembereich. Der bereits vorhandene normale Riss wird durch eine niedrigere Zusatzstellung nicht abgeschwächt.
- Der vorhandene kurze Reibungsakzent auf TU kann im bestehenden Akkordmitten-Fenster stärker ausgeprägt werden. Seine bisherigen Schutzbedingungen gelten weiter.

Bei geschützter Harmonik ist kein zusätzlicher Fremdton autorisiert: Die Riss-Halbtonzelle wird nur zugelassen, wenn ihre Töne bereits zum definierten Akkord gehören. Ein ungeeigneter Akkord, fehlende Rolle oder vorhandener Schicht-/Sequencerbesitz darf zur Auslassung führen. Der geschützte Fremdtonakzent bleibt gesperrt. Kein Tremolo, keine neuen Effektarten, keine allgemeine Nervositäts- oder Orchestrierungsengine.

DICHTE, Mute/Solo, bestehender Notenbesitz, Register und Rollenprüfungen bleiben zuständig. Nicht alle gespeicherten Spielarten reagieren gleich stark. Die Zusatzspannung wechselt weder das harmonische Material noch die gespeicherte Spielart und verändert nicht pauschal Bass, Arpeggio oder melodische Planung.

## LIVE

Additive Erweiterung innerhalb `stromscore.live/1`:

```json
{"op":"set","values":{"customUnrest":0.6}}
```

`state.parameters.customUnrest` enthält den eigenen Performancewert, `state.capabilities.customUnrest:true` zeigt die Unterstützung. Bereich 0–1; ungültige Werte werden mit dem gesamten Set-Befehl atomar abgelehnt. `z` bleibt der normale Z-Parameter. Der neue Wert ist ein gewünschter Parameterwert, keine Zusicherung eines tatsächlich spielbaren Riss-Ereignisses. Keine Änderung am Partnerrepository und kein stiller Bedeutungswechsel alter Nachrichten.

## Gezielte Nachweise

- **32/32** geordnete vollständige Engine-MIDI-Vergleiche zu `f7ab04f` bytegleich: acht normale Stile sowie acht daraus tatsächlich aufgenommene Custom-Quellen, jeweils zwei Transpositionen, 32 Takte inklusive Controller.
- **48/48** weitere bytegleiche Vergleiche an den bisherigen Riss-Grenzwerten Z=0,8/0,9/1,0: normale Stile und CUSTOM mit Zusatz AUS; keine Runtime-Korrektur dafür erforderlich. Reproduzierbarer Probequelltext und Ergebnisse unter `auftrag13/validation/BOUNDARY_*`.
- **16** zusätzliche Vergleiche mit Custom-Unruhe MAX bei normalen Stilen unverändert.
- Acht Custom-AUS/MAX-Paare, tatsächlicher automatischer Produktionspfad. IDs bleiben konstant; keine erzwungenen Katalogindizes. In vier der acht hier aufgenommenen Spielarten entstehen zusätzliche kurze Rissfiguren. Die übrigen Fälle bleiben durch musikalische Eignung oder Rollenbesitz begrenzt.
- Beispielaufnahmen über32 Takte: Neutral KF 0→84 Note-ons, Barry 640→904, Morricone 0→78, Pop/Rock 512→724. Dies sind konkrete Testfälle, keine Aktivitätsquote oder Qualitätsvorgabe. Die Noten anderer Rollen außerhalb KF/TU bleiben in allen acht Beispielen identisch.
- Gezielter Prozessortest: acht normale Stile ohne Änderung einschließlich CC, acht unveränderliche Custom-Quellen, unterschiedliche Blockgrößen, Note-on/off-Bilanz, Projektzustand, unabhängiger Z-Wert und tatsächlicher MIDI-Export.
- GUI: native EDIT/JAM-Klicks und XY-Züge, Mausrad-/Reglerkopplung, Feldwahl, geschützte Bearbeitung, Rückkehr zur Hauptansicht, beide Themes/Skalierungen und unveränderte gespeicherte Punkte.
- Bestehende Custom-, State-, Ausdrucks-, CC- und LIVE-Prüfungen gezielt wiederverwendet. Kein vollständiger wiederholter Linux-/Sanitizer-Zyklus.

Nachweise: [Regression](auftrag13/validation/REGRESSION.json), [Rollenwirkung](auftrag13/validation/TENSION_SCOPE.json), XML-/GUI-/LIVE-Protokolle unter `auftrag13/validation`.

## ZURÜCK und Grenzen

ZURÜCK behält Breite 140 und orange Schrift auf neutralem Hintergrund. Ober-/Unterkante und Höhe 26 stimmen nun mit SPEICHERN/LADEN/FELD ENTFERNEN überein.

Es gibt keine garantierte Zusatzfigur bei jeder Reglerstellung oder in jedem Material: Harmonischer Schutz, Mute/Solo, Dichte, Register und schon belegte Rollen haben Vorrang. Ein Custom-Punkt erhält keine neue harmonische Identität. Die bekannte fehlende Vorgeschichte bei kaltem Seek wird nicht neu rekonstruiert. Die CC-Ausdrucksautomatik bleibt unverändert; durch tatsächlich zusätzliche Noten dürfen bestehende Ausgaberegeln wie bisher reagieren.

## Windows-Abschluss

Build **f52f55f**, Runtime **0f2e78d**, Produkt-/Teststand **e068db0**: Lauf **47192820231** erfolgreich. **32/32** gezielte CTests (251,93s), **9/9** echte LIVE-Gruppen mit Zusatzparameter-/Instanz-/Ablehnungsprüfung, **pluginval Strictness8 SUCCESS**, **7/7** Paketprüfer-Tests sowie ZIP-Struktur/CRC/Windows-x64/Version bestanden. Neuer nativer JAM-Test 15,15s, bisheriger GUI-Test 94,13s. Originalprotokolle und maschinenlesbarer Abschluss unter `auftrag13/validation/WINDOWS_*`.

[Download und Installation](TESTBUILD_13.md). Upload/API bestätigt; der zusätzliche Cloud-Rückdownload wird vom Artefaktspeicher blockiert. Keine lokale Zweitprüfung behauptet. Alle Produkt-/Testdateien entsprechen dem Windows-Build. Kein vollständiger wiederholter Linux-/Sanitizer-Zyklus. Technische Funktionsprüfung ersetzt die praktische musikalische Anwenderabnahme nicht. Kein Release, kein Tag. Anschließend Entwicklungsstopp.
