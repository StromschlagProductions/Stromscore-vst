# STROMSCORE 4.0 – Auftrag 12
## Instrumentale Ausdrucksgestaltung anhand realer Aufführungsdaten

### 1. Ausgangslage

Ausgangsstand: Abschlusscommit `49cb06e`, Windows-Testbuild `f981bfa`.

Die praktische musikalische Abnahme der CC-Ausdrucksautomatik aus Auftrag 11 ist erneut negativ ausgefallen.

Konkrete Anwenderbeobachtungen:

- Bei unveränderter Position im Stimmungsfeld bewegen sich beide Controller während der Wiedergabe kaum.
- Neu einsetzende und ausklingende Streicher besitzen keine ausreichend wahrnehmbare natürliche Ausdrucksbewegung.
- Die deutlichsten Controlleränderungen entstehen beim Verschieben der Y-Achse.
- Damit verhält sich die Automatik wieder überwiegend wie eine intensitätsabhängige Dynamik- und Lautstärkesteuerung.

Das entspricht ausdrücklich nicht dem gewünschten Verhalten.

### 2. Verbindliches musikalisches Ziel

STROMSCORE soll die instrumentale Ausdrucksgestaltung eines erfahrenen Orchesterprogrammierers nachbilden, der CC1 und CC11 während der Wiedergabe mit physischen Fadern einspielt oder sorgfältig von Hand automatisiert.

Die musikalische Interpretation muss auch bei vollständig unverändertem XYZ-Feld stattfinden.

Die dramaturgische Intensität wird bereits durch die Komposition, Harmonik, Rhythmik und Spielweisen gestaltet.

**Die direkte kontinuierliche Kopplung der CC-Grundwerte an die Y-Achse vollständig entfernen.**

Keine erneute indirekte Einführung desselben Verhaltens über einen umbenannten Energieparameter.

### 3. Bereits abgeschlossene Forschung verwenden

Maßgeblich sind die vorhandenen Untersuchungen:

- `docs/development/4.0/auftrag11/CC_EXPRESSION_RESEARCH.md`
- `auftrag11/research/MEASURED_EXAMPLES.json`
- `auftrag11/research/SELECTED_TRACKS.json`
- `auftrag11/research/SELECTED_CC.csv.gz`
- `auftrag11/research/MONOTONE_RUNS.csv`
- `auftrag11/research/GATE_GROUPS.csv`
- `auftrag11/research/NOTE_LENGTH_BINS.json`
- `auftrag11/research/REFERENCE_CC_CURVES.pdf`

Keine erneute allgemeine Recherche.

Die Forschung zeigt unter anderem folgende tatsächliche CC1-Bewegungen bei professionell programmierten Violinen:

- 0 → 47 innerhalb von 10,693 Sekunden.
- 47 → 17 innerhalb von 8,482 Sekunden.
- 55 → 96 innerhalb von 2,580 Sekunden.

Die gemessene mediane CC1-Spannweite innerhalb einzelner Noten beträgt im untersuchten gemischten Korpus:

- Unter 0,5 Viertelnoten: 0.
- 0,5–2 Viertelnoten: 1.
- 2–8 Viertelnoten: 12.
- Ab 8 Viertelnoten: 39.

Diese Zahlen sind beschreibende Referenzdaten, keine obligatorischen Zielwerte oder Mindestbewegungen.

### 4. Ursachen der bisherigen Fehlfunktion

Die aktuelle Implementierung in `MusicalExpression.h` und ihre Verwendung in `ScoreEngine.h` gezielt untersuchen.

Insbesondere:

- Direkte Abhängigkeit der Grunddynamik von `energy` beziehungsweise Y.
- Vollständige Unterdrückung der Ausdrucksgestaltung durch `staticTone`.
- Behandlung von Flächenankern und Pedalnoten.
- Abschwächung vorhandener Ausdrucksgesten bei wiederholter Phrasenverlängerung.
- Tatsächlicher Zeitpunkt der Vorbereitung, Ausführung und Beendigung einer Ausdrucksgeste.

Nachweisen, welche dieser Mechanismen bei real erzeugten langen Streicherflächen tatsächlich wirksam werden.

Nicht ausschließlich isolierte Tests der mathematischen Kurvenklasse verwenden. Entscheidend ist die tatsächlich ausgegebene MIDI-Controllerautomation der vollständigen Engine.

### 5. Reale Ausdrucksgesten als Grundlage

Aus den vorhandenen professionellen MIDI-Messdaten geeignete instrumentale Ausdrucksbewegungen extrahieren.

Zunächst insbesondere lange Violinen-, Viola- und Cellospuren berücksichtigen.

Die Gesten anhand ihres tatsächlichen Noten- und Phrasenzusammenhangs beurteilen:

- Weicher Neuansatz.
- Getragener Ton.
- Anschwellen.
- Rücknahme.
- Crescendo.
- Diminuendo.
- Legato-Fortführung.
- Betonter Einsatz.
- Musikalischer Abschluss.

Die gemessenen Kurven hinsichtlich Dauer, Amplitude, Verlauf und Verhältnis von CC1 zu CC11 analysieren.

Geeignete Bewegungsformen zeitlich normalisieren und abstrahieren, ohne fremdes Notenmaterial, Kompositionen oder komplette Aufführungen zu übernehmen.

Die gewonnenen Bewegungsformen sollen eine unmittelbare Grundlage der neuen Ausdrucksgestaltung sein.

Nicht erneut hauptsächlich frei erfundene mathematische Konstanten verwenden, die sämtliche Ausdrucksbewegungen auf wenige Controllerstufen reduzieren.

### 6. Instrumentale Artikulation und musikalische Phrase unterscheiden

Eine neu einsetzende, lang gestrichene Note besitzt eine andere Ausdrucksanforderung als eine bereits klingende, durchgebundene Note.

Eine mehrtaktige musikalische Phrase besitzt wiederum eine andere Ausdrucksanforderung als der einzelne Ton.

Beide Ebenen getrennt behandeln und sinnvoll koordinieren.

Bei tatsächlich neu angesetzten langen Tönen eine natürlich wirkende Ansatzgestaltung ermöglichen.

Während gehaltener Töne musikalisch sinnvolle Entwicklung zulassen.

Vor einem bekannten Ende eine angemessene Rücknahme ermöglichen.

Bei Legato und durchgebundenen Noten den vorhandenen Ausdruck fortführen, ohne künstliche Lautstärkeeinbrüche oder erzwungene Neustarts.

Phrasenverlängerungen dürfen nicht dazu führen, dass die Ausdrucksbewegung dauerhaft gegen einen konstanten Neutralwert konvergiert.

Nicht jeden Akkord und nicht jede Note zwangsläufig mit einer vollständigen Anschwell-/Abschwellbewegung versehen.

Die natürlichen Ansätze und Ausklänge der Sample-Libraries berücksichtigen.

### 7. Rollenbezogene Gestaltung

Zunächst die lange Fläche als wichtigsten Anwendungsfall überzeugend umsetzen und überprüfen.

Anschließend das Prinzip angemessen übertragen:

- **Fläche lang:** natürliche Entwicklung gehaltener orchestraler Klänge.
- **Melodie und Gegenstimme:** individuelle, zusammenhängende Legato- und Ausdrucksphrasierung.
- **Bass lang:** abhängig von der tatsächlichen Spielweise; echte Pedale dürfen stabil bleiben, entwickelte Basslinien dürfen Ausdruck besitzen.
- **Kurze Flächen, kurzer Bass, Arpeggio, Tupfer und Stich:** keine künstlichen Anschwellbewegungen bei jedem einzelnen Anschlag. Bestehende Anschlagsdynamik respektieren.

Keine identischen synchronen Kurven über sämtliche Instrumentenrollen.

### 8. CC1 und CC11 musikalisch koordinieren

CC1 gestaltet primär dynamische Klangfarbe und Dynamikschichten.

CC11 gestaltet primär den Lautstärkeausdruck.

Beide Controller dürfen sich unterschiedlich entwickeln. Einer darf zeitweise stabil bleiben, während der andere die musikalische Bewegung trägt.

Keine obligatorische Spiegelung der Controller.

Die bestehenden individuell einstellbaren Minimal- und Maximalwerte weiterhin respektieren.

Innerhalb dieser Bereiche müssen tatsächliche musikalische Bewegungen möglich sein.

Keine künstliche Verpflichtung zur vollständigen Ausnutzung des Wertebereichs pro Phrase.

Keine zusätzlichen Einstellregler oder Betriebsarten.

### 9. Verbindlicher musikalischer Funktionsnachweis

Vor einem erneuten Windows-Build die vollständige Engine unter folgenden Bedingungen untersuchen:

- XYZ während der gesamten Wiedergabe unverändert.
- Unbegrenzte Wiedergabe.
- Kein Szenenaufbau.
- Keine Fahrt.
- Keine Szenenabschlussblende.
- Lange Streicherfläche.
- Mindestens 32 Takte.
- Unterschiedliche Stile, insbesondere Neutral und John Williams.
- Mehrere unterschiedliche stationäre XYZ-Positionen.

Tatsächlich ausgegebene CC1-/CC11-Verläufe zusammen mit den Note-ons und Note-offs darstellen.

Insbesondere nachweisen:

- Welche Ausdrucksgeste tatsächlich ausgewählt wurde.
- Warum sie ausgewählt wurde.
- Wann sie beginnt und endet.
- Welche tatsächliche Controllerbewegung daraus entsteht.
- Wie sich gebundene Noten und Phrasenverlängerungen auswirken.
- Ob und warum einzelne Abschnitte weitgehend statisch bleiben.

Die Kurven mit geeigneten professionellen Referenzgesten vergleichen.

Nicht lediglich globale Minimal-/Maximalwerte, Ereigniszahlen oder Unterschiede zwischen niedriger und hoher Y-Position als Erfolgsnachweis verwenden.

Keine künstliche Mindestschwankung erzwingen, nur um einen Test zu bestehen.

Wenn die Engine bei tatsächlich neu angesetzten und ausklingenden langen Tönen weiterhin nahezu konstante Controllerwerte erzeugt, ist das musikalische Ziel nicht erreicht.

### 10. Custom Builder – ZURÜCK-Button korrigieren

Der aktuelle ZURÜCK-Button ist optisch schlecht ausgerichtet.

Anwenderwunsch:

- Ganz rechts in derselben horizontalen Zeile wie FELD ENTFERNEN, SPEICHERN und LADEN.
- Oberkante exakt bündig mit diesen Buttons.
- Etwas schmaler als aktuell.
- Die größere Höhe beibehalten, sodass der Button ausschließlich nach unten übersteht.
- Beschriftung ZURÜCK in der vorhandenen orangefarbenen Akzentfarbe.
- Neutraler Buttonhintergrund.
- Saubere Abstände und Kontrolle beider Themes.

Keine weiteren Änderungen am Custom Builder, sofern nicht zur korrekten Ausrichtung erforderlich.

### 11. Unveränderte Funktionen

Keine Änderungen an:

- Harmonik und stilistischem Vokabular.
- Notenmaterial, Velocity und Notendauern.
- Kompositionskern und Materialentwicklung.
- DICHTE.
- Custom-Identitäten und Feldgeometrie.
- ALTERNATIVE und ZURÜCK im musikalischen Kontext.
- HARMONIE HALTEN.
- STROMSCHLAG-LIVE-Schnittstelle.

Die bestehende Controllerzuordnung, Kanalbereiche und das Rücksetzverhalten beim Abschalten der CC-Automatik erhalten.

### 12. Abschluss

Gezielte Implementierung und lokale Funktionsprüfung.

Keine erneute Grundlagenforschung, keine allgemeine Architekturüberarbeitung und keine vollständigen Linux-/Sanitizer-Testzyklen.

Nach erfolgreichem musikalischem Funktionsnachweis einen gemeinsamen Windows-x64-VST3-Testbuild bereitstellen.

Commit, Push, Downloadlink und kompakter deutschsprachiger Bericht einschließlich der tatsächlich erzeugten CC-Kurven.

Technische Tests und musikalische Hörabnahme ausdrücklich unterscheiden.

Version weiterhin 4.0 DEV. Kein Release, kein Tag.

Anschließend Entwicklungsstopp für die praktische Hörabnahme.