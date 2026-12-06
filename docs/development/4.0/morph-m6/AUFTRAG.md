# STROMSCORE – Profilübergreifende Übergabeprüfung und Musical Morphing M6

## 1. Ausgangspunkt

Der technisch geprüfte M5-Build `c716dd9` wird als vorläufige Entwicklungsgrundlage akzeptiert.

Eine separate vollständige musikalische Hörabnahme von M5 wird zunächst zurückgestellt. Die bisherigen musikalisch abgenommenen Referenzstände bleiben vollständig erhalten.

Die Entwicklung soll mit einer gezielten profilübergreifenden Übergabeprüfung und anschließend mit M6 fortgesetzt werden.

## 2. Systematische Untersuchung unbeabsichtigter Instrumentenaussetzer

Die bisherigen Bass- und Flächenkorrekturen werden akzeptiert.

Untersuche darüber hinaus sämtliche neun musikalischen MIDI-Ausgänge auf unbeabsichtigte Aussetzer bei aktiver Steuerung.

Berücksichtige alle acht Stilprofile sowie das bisherige CUSTOM-Verhalten.

Prüfe insbesondere:

- Langsame und schnelle horizontale Feldfahrten in beiden Richtungen.
- Langsame und schnelle vertikale Feldfahrten in beiden Richtungen.
- Diagonale Bewegungen.
- Abrupte Positionssprünge.
- Wiederholte Richtungswechsel.
- Eintritt in und Austritt aus Morphing-Bereichen.
- Übergaben zwischen langen und kurzen Flächen.
- Übergaben zwischen langen und kurzen Bässen.
- Wechsel von Arpeggios, Sequenzen und rhythmischen Figuren.
- Gegenstimmen, Melodie, Tupfer und Stich.
- Wechsel zwischen vorhandenen Schicht- und Stock-Performern.
- Unterschiedliche Wechselraster.
- UNRUHE 0, mittlere Werte und extreme Unruhe.

Untersuche tatsächliche MIDI-Ereignisse, klingende Noten, letzte und nächste Artikulation sowie die Wiedereinstiegszeit der jeweiligen Rolle.

Unterscheide ausdrücklich zwischen:

- Musikalisch beabsichtigten Pausen.
- Gewolltem Zurücktreten einzelner Rollen.
- Instrumentenbedingten Einschränkungen.
- Unbeabsichtigten Aussetzern durch fehlerhafte Material- oder Rollenübergaben.

Nicht jede Pause ist ein Fehler. Eine ausgeglichene Notenbilanz allein ist jedoch auch kein Nachweis einer musikalisch korrekten Übergabe.

Nachgewiesene Fehler gezielt korrigieren und separat dokumentieren.

Keine pauschale Tonverlängerung, keine neuen Haltesperren und keine künstliche Daueraktivität sämtlicher Instrumente.

## 3. Musical Morphing M6 – persönliche CUSTOM-Felder

Übertrage die bestehende gemeinsame Morphing-Architektur auf individuell zusammengestellte CUSTOM-Felder.

Anders als bei fest definierten Komponistenprofilen sind die enthaltenen Spielarten und deren Positionen vorher nicht bekannt.

Der Anwender kann:

- Neue Spielarten merken.
- Bereits gespeicherte Spielarten hinzufügen.
- Spielarten entfernen.
- Ihre Positionen jederzeit verändern.
- Unterschiedliche Komponistenprofile miteinander kombinieren.
- Perspektivisch eigenes importiertes Kompositionsmaterial verwenden.

Das Verfahren muss deshalb unabhängig von fest programmierten Wendungs-ID-Kombinationen funktionieren.

## 4. Tatsächliches gespeichertes Material analysieren

Verwende die tatsächlich gespeicherte musikalische Identität der jeweiligen CUSTOM-Spielart.

Nicht lediglich die ursprüngliche Katalog-ID erneut auflösen.

Berücksichtige insbesondere:

- Gespeicherte Akkordfolgen und Akkordfarben.
- Harmonische Funktionen und Bassbezüge.
- Akkorddauern und harmonische Perioden.
- Stimmführung und tatsächliche Quelllagen.
- Gemeinsame und veränderbare Töne.
- Rhythmische Figuren und vollständige Sequenzen.
- Motive und melodische Eigenschaften.
- Musikalische Schichten und Rollen.
- Die individuellen Positionen im CUSTOM-Feld.

Prüfe, welche der vorhandenen Morphing-Familien automatisch und musikalisch sinnvoll auf diese Materialien angewendet werden können.

Fehlende oder mehrdeutige musikalische Informationen dürfen nicht zu erfundenen harmonischen Zusammenhängen führen.

## 5. Vorberechnung ausdrücklich zulässig

Der Anwender akzeptiert ausdrücklich, dass CUSTOM-Morphing nicht permanent während jeder Feldbearbeitung neu berechnet werden muss.

Untersuche folgende Möglichkeiten:

- Automatische Vorbereitung beim Speichern.
- Manueller Berechnungsauftrag im CUSTOM Field Builder.
- Gezielte Aktualisierung bereits vorberechneter Beziehungen nach Änderungen.

Ein zusätzlicher Button wie „MORPHING BERECHNEN“ ist für diesen Anwendungsfall ausdrücklich zulässig.

Entscheide anhand der tatsächlichen vorhandenen Architektur, welche Lösung die beste Kombination aus musikalischer Qualität, einfacher Bedienung und technischer Zuverlässigkeit bietet.

Die aufwendige Analyse erfolgt außerhalb des Audiothreads.

Nach erfolgter Vorbereitung soll die musikalische Ausführung ohne zusätzliche Latenz innerhalb des vorhandenen Wechselrasters erfolgen.

## 6. Änderungen und Speicherung

Vorbereitete Morphing-Beziehungen sollen möglichst gemeinsam mit dem jeweiligen CUSTOM-Feld gespeichert werden.

Bei Änderungen des Feldes muss nachvollziehbar sein, welche vorberechneten Informationen weiterhin gültig sind und welche aktualisiert werden müssen.

Keine veralteten Übergangsbeziehungen unbemerkt auf verändertes Material anwenden.

Auch ein noch nicht vorberechnetes oder gerade verändertes CUSTOM-Feld muss mit seinen regulären musikalischen Übergängen spielbar bleiben.

Keine Audioaussetzer durch Berechnung oder Übernahme eines aktualisierten Feldes.

## 7. Skalierbarkeit

Untersuche ausdrücklich unterschiedlich große CUSTOM-Felder:

- 3–5 Spielarten.
- 10 Spielarten.
- 20 Spielarten.
- 30 Spielarten.
- 50 Spielarten und gegebenenfalls darüber hinaus.

Prüfe vorhandene technische Größenbeschränkungen und dokumentiere diese.

Nicht sämtliche theoretisch möglichen Materialpaare zwanghaft mit eigenständigen Morphing-Übergängen versehen.

Geeignete musikalische Nachbarschaften erkennen und vorhandene Übergangsfamilien wiederverwenden.

Auch bei größeren Feldern müssen schnelle Positionssprünge und reguläre Übergänge zuverlässig möglich bleiben.

## 8. Musikalische Grundsätze

Die bisherigen Grundsätze bleiben verbindlich:

- Organische musikalische Entwicklung.
- Morphing bereits bei UNRUHE 0.
- Eigenständige musikalische Wirkung von UNRUHE.
- Keine zusätzliche Latenz beim Spielen.
- Keine neuen musikalischen Sperren.
- Keine unbeabsichtigten Instrumentenaussetzer.
- Keine Überlagerung unabhängiger Kompositionen.
- Keine erzwungenen Zwischenharmonien.
- Keine unnötigen Motiv- oder Sequenzneustarts.
- Vorrang bewusster Benutzerentscheidungen.

Nicht jeder Übergang benötigt Morphing. Ein überzeugender regulärer Übergang bleibt eine gleichwertige Möglichkeit.

## 9. Vorgehen und Abschluss

Zunächst die profilübergreifende Übergabeprüfung durchführen und nachgewiesene Fehler korrigieren.

Anschließend die vorhandene CUSTOM-Architektur hinsichtlich der M6-Anforderungen untersuchen.

Erarbeite eine möglichst einfache, datenbasierte Lösung und setze einen begrenzten, praktisch spielbaren M6-Entwicklungsstand um, sofern keine grundlegenden ungelösten Architekturprobleme dagegen sprechen.

Verwende für die ersten Prüfungen tatsächlich gemerkte, gemischte CUSTOM-Spielarten aus verschiedenen vorhandenen Stilprofilen.

Keine vollständige Importarchitektur für GARWINDEL und CALVARIA vorwegnehmen.

Interne Entwicklungsschritte getrennt sichern und prüfen. Erst bei einem substanziellen gemeinsamen Entwicklungsstand erneut einen Windows-x64-VST3-DEV-Testbuild bereitstellen.

Das offizielle Release 4.0 bleibt unverändert.