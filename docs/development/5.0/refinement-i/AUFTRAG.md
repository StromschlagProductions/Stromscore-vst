# STROMSCORE 5.0 – Musical Refinement I

## Ausgangspunkt

Die Untersuchung auf `research/musical-refinement-5.0`, Commit `525a8d2`, liefert die Grundlage für die erste konkrete musikalische Qualitätsüberarbeitung.

Verbindliche Arbeitsgrundlagen:

- QUALITY_AUDIT.md
- OPTIMIERUNGSPLAN.md
- FINDINGS.json
- Sämtliche zugehörigen reproduzierbaren Messdaten und Ursachenanalysen.

Ausgangsruntime: `97f5f0f`.

Die nachfolgenden Arbeiten sollen in einem zusammenhängenden Entwicklungsmeilenstein umgesetzt werden.

## 1. RISS – beide nachgewiesenen Fehlfunktionen beseitigen

A01 und A02 vollständig korrigieren.

RISS ist eine eigenständige dramaturgische Geste und darf weder unbeabsichtigt gültige lange Flächen ablösen noch durch eine nachfolgende harmonische Bereinigung unmittelbar nach dem Anschlag gelöscht werden.

Unverändert erhalten:

- Musikalische Funktion.
- Tonhöhen und beabsichtigte Dissonanzen.
- Häufigkeit.
- Doppelstöße.
- Bestehende Velocity-Abstufungen.
- Vorgesehene Notendauern.
- Reaktion auf UNRUHE.
- Normale Lang-/Kurzflächenübergänge.

Keine pauschalen Ausnahmen von der harmonischen Prüfung und keine allgemeine Verlängerung von Noten.

Die beiden Ursachen intern getrennt beheben und anschließend gemeinsam prüfen.

## 2. Weitere unmittelbar beendete Noten untersuchen und korrigieren

A03 vollständig weiterverfolgen.

Insbesondere die dokumentierten Ereignisse bei:

- Langem Bass.
- Arpeggio.
- Gegenstimme.
- Hauptmelodie.

Die tatsächlichen Ursachen der verbliebenen Null-Gates klären.

Unterscheiden zwischen einem irrtümlich erzeugten Anschlag, einer fehlerhaften Beendigung einer gültigen Note und einer technisch beziehungsweise musikalisch begründeten Übergabe.

Nachgewiesene Fehler direkt korrigieren.

Keine globale Mindestnotendauer, keine künstliche Verlängerung und keine zusätzlichen musikalischen Haltesperren.

## 3. Ausdrucksgestaltung der Blechbläser

B02 umsetzen.

Die vorhandene musikalische Dynamik- und Expression-Planung auf tatsächlich lang gehaltene Blechbläserstimmen übertragen.

Die bereits vorhandenen Ausdrucksmodelle verwenden.

Berücksichtigen:

- Musikalische Phrasenrichtung.
- Artikulation.
- Tatsächliche Notendauer.
- Harmonische Bindungen.
- Musikalische Ziel- und Ruhepunkte.
- Übergänge zwischen getragenen und kurzen Figuren.
- Bereits klingende Stimmen.

Ein Hornchoral soll musikalisch atmen und sich entwickeln können, ohne dass seine Tonhöhen oder rhythmische Struktur verändert werden.

Keine obligatorischen Dynamikwellen pro Akkord.

Kurze Einwürfe und Klavierfiguren nicht pauschal derselben Ausdruckslogik unterwerfen.

Automatische Sample-Swells bleiben zurückgestellt.

Vollständige CC-Vorher-/Nachher-Vergleiche dokumentieren.

## 4. Piano – musikalische Griffqualität

B01 vertieft bearbeiten.

Die konkreten Handweiten nach der harmonischen Voicing-Auflösung tatsächlich prüfen.

Dabei unterscheiden zwischen:

- Natürlich spielbaren Klavierfiguren.
- Sinnvoll umverteilbaren Handzuordnungen.
- Bewusst weit gespreizten virtuellen Orchesterklängen.
- Musikalisch ungünstigen Übernahmen von Flächenvoicings.

Eine reine Handumverteilung ohne Veränderung der Noten oder Zeitpunkte ist zulässig.

Keine charakteristischen harmonischen Farbtöne automatisch entfernen.

Keine pauschale Arpeggierung breiter Akkorde und keine starre Handweitensperre für sämtliche Piano-Gesten.

Wo eine musikalische Entscheidung über eine alternative Tonanordnung notwendig ist, konkrete Fälle und Alternativen für die spätere Beurteilung dokumentieren.

## 5. Blechbläser – Atem und Phrasierung

D01 vertieft untersuchen.

Vorhandene lange Blechstimmen hinsichtlich ihrer musikalischen Bindungen, Atemmöglichkeiten und Ensemblefunktion bewerten.

Ein Ensemble mit versetzter Atmung ist anders zu behandeln als eine einzelne Solostimme.

Keine pauschale Vier-Takt-Atemregel.

Eindeutige Inkonsistenzen bestehender Satzverträge korrigieren. Akustisch oder musikalisch mehrdeutige Fälle dokumentieren.

## 6. Kleine technische Inkonsistenzen

Den dokumentierten veralteten LIVE-Produktversionshinweis F02 korrigieren.

Die eigentliche LIVE-Protokollversion und Kompatibilität unverändert erhalten.

Weitere kleine, eindeutig nachgewiesene Inkonsistenzen dürfen im Rahmen dieses Auftrags korrigiert werden, sofern keine musikalischen oder funktionalen Nebenwirkungen entstehen.

## 7. Qualitäts- und Regressionsprüfung

Die vorhandenen 393 Prozessorverläufe als Referenzbestand verwenden.

Gezielt relevante Vorher-/Nachher-Vergleiche durchführen.

Jede beabsichtigte Änderung an der musikalischen Ausgabe nachvollziehbar zuordnen.

Nicht betroffene musikalische Verläufe müssen unverändert bleiben.

Insbesondere schützen:

- Individuelle Stilcharakteristik aller elf Profile.
- CUSTOM und MERKEN.
- Musical Morphing.
- Unmittelbare XY-Reaktionsfähigkeit.
- UNRUHE.
- Automatische Artikulationssteuerung.
- Transportverhalten.
- MIDI-Export und LIVE.
- Echtzeitperformance bei 64 und 128 Samples.

Keine weiteren spekulativen Performance-Umbauten.

## 8. Bewusst zurückgestellte Arbeiten

Noch nicht implementieren:

- Tremolo.
- Glissando.
- Automatische Sample-Swells.
- Weitere Instrumentengruppen.
- Neue Harmonie-, Rhythmus- oder Motivsammlungen.
- Allgemeine Erweiterung der Piano- und Blechaktivität.
- Größere Änderungen der Motividentität oder Materialauswahl.

Die vorhandenen Befunde C01–C03 sowie die weiteren musikalischen Feinoptimierungen bleiben Grundlage für den nächsten Qualitätsmeilenstein.

## 9. Abschluss

Einen vollständigen integrierten Windows-x64-VST3-DEV-Build bereitstellen.

Keine Zwischenbuilds zur Einzelabnahme durch den Anwender.

Sämtliche Änderungen, Prüfungen, Vorher-/Nachher-Nachweise und verbleibenden Befunde auf einem separaten 5.0-Entwicklungsbranch nach GitHub pushen.

Direkten dauerhaften Downloadlink bereitstellen.

Die unabhängige 4.x-Produktlinie und das offizielle Release bleiben unverändert.

Der Maßstab ist ausschließlich die Verbesserung der bestehenden musikalischen und technischen Qualität, nicht die Erweiterung des Funktionsumfangs.