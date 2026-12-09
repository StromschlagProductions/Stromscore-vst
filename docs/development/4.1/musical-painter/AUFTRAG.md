# STROMSCORE 4.1 – The Musical Painter
## Rückkehr zur musikalisch bewährten Grundlage

### 1. Verbindliche Produktentscheidung

Die weitere Entwicklung von STROMSCORE 5.0 – Orchestral Colours wird eingestellt.

Die praktische musikalische Abnahme der zusätzlichen Instrumentierung hat nicht überzeugt. Der vollständige 5.0-Entwicklungsstand einschließlich aller Materialien, technischen Entwicklungen und Erkenntnisse bleibt separat archiviert.

Die zukünftige Hauptentwicklung ist:

**STROMSCORE 4.1 – The Musical Painter**

Das Ziel ist ein kompaktes, intuitives, musikalisch möglichst hochwertiges Instrument für Filmmusik und Hörspiel-Underscoring.

### 2. Unveränderliche musikalische Goldreferenz

Verbindlicher Ausgangspunkt ist ausschließlich der musikalisch positiv bewertete 4.0-DEV-Stand:

`600748dc9e5523583a2e1b0a39c8902a7665eb14`

Erstelle einen neuen eigenständigen Entwicklungsbranch `develop/musical-painter-4.1` unmittelbar auf Basis dieses Commits.

**Nicht die Fünfer-Version zurückbauen. Nicht deren Entwicklungsbranch als Grundlage verwenden. Keine vollständigen 5.0-Commits ungeprüft übernehmen.**

Die ursprüngliche Vierer-Version bleibt dauerhaft als musikalische Referenz erhalten.

### 3. Musikalischen Bestand vollständig schützen

Unverändert erhalten:

- Sämtliche elf Stilprofile und CUSTOM.
- Harmoniemodelle und Akkordverbindungen.
- Rhythmische und melodische Materialien.
- Materialauswahl und Gewichtungen.
- Verteilung der Materialien im XY-Feld.
- Intensitätsentwicklung.
- UNRUHE.
- Musical Morphing.
- Motivgedächtnis.
- Bestehende Spielweisen.
- Instrumentierung und MIDI-Routing.
- Dynamik- und Expression-Modelle.
- MERKEN, ALTERNATIVE und ZURÜCK.
- Transportverhalten, LIVE und MIDI-Export.

Besonders die bereits musikalisch überzeugenden Profile wie Morricone, Barry und Williams dürfen nicht durch neue Auswahlregeln oder vermeintliche allgemeine musikalische Verbesserungen verändert werden.

Keine neuen musikalischen Materialien, Wahrscheinlichkeiten, Aktivitätsschwellen oder Kompositionsregeln.

### 4. Erkenntnisse aus Musical Refinement I gezielt übernehmen

Arbeitsgrundlagen:

- Quality Audit `525a8d2`.
- Musical Refinement I `58791c6`.
- Direkter Bestandssicherungsbericht `327921a07a8934339df8e5b53b531519d819b794`.
- Sämtliche zugehörigen Ursachenanalysen und reproduzierbaren MIDI-Nachweise.

#### A01 und A02 – RISS

Die beiden nachgewiesenen RISS-Fehler gezielt auf die ursprüngliche Vierer-Architektur übertragen.

RISS darf keine gültige lange Fläche unbeabsichtigt beenden. Frisch erzeugte RISS-Töne dürfen nicht durch eine nachfolgende reguläre Akkordbereinigung sofort gelöscht werden.

Tonwahl, Velocity, Häufigkeit, Doppelstöße, vorgesehene Notendauern und musikalische Funktion erhalten.

Die daraus resultierenden hörbaren Änderungen ausdrücklich dokumentieren.

#### A03 – unbeabsichtigte Notenabbrüche

Jede bisherige Korrektur einzeln daraufhin untersuchen, ob der betreffende Fehler bereits in der ursprünglichen Vierer-Version existiert.

Ausschließlich nachweislich relevante Korrekturen übernehmen.

Keine Piano-/Blechübergaben oder anderen Orchestral-Colours-spezifischen Ausführungspfade übernehmen.

Die im Bestandssicherungsbericht dokumentierten 15 verbliebenen Null-Gates berücksichtigen und ihre Ursachen gezielt untersuchen. Nur eindeutig nachgewiesene Fehler lokal korrigieren.

Keine allgemeine Mindestnotendauer, keine pauschale Umordnung der musikalischen Ausführung.

#### U01 – ungeklärte Goldsmith-Abweichung

Die zusätzliche kurze LF-Artikulation aus dem aktuellen Vergleichsbericht darf nicht in 4.1 übernommen werden.

Untersuche insbesondere mögliche Wechselwirkungen mit den zu übertragenden A03-Korrekturen.

Falls eine Korrektur nicht ohne ungeklärte musikalische Nebenwirkungen übertragbar ist, diese vorerst zurückstellen und dokumentieren.

Im Zweifel hat der unveränderte musikalische Bestand Vorrang.

### 5. Kompakte GUI

Die ursprüngliche Vierer-Oberfläche als Grundlage verwenden.

Folgende bewährte gestalterische Verbesserungen aus 5.0 übernehmen:

- SZENE / FAHRT vollständig einklappbar.
- Eingeklappter Zustand als persönliche Einstellung persistent.
- Standardmäßig eingeklappt.
- Kompakter, weiterhin erreichbarer Schnellzugriff auf „Szene beenden“.
- Tatsächliche Reduzierung der Fensterhöhe.
- Einheitliche Instrumentenkastenhöhen.
- Kompakte, konsistente vertikale Abstände zwischen den Bedienelementen.

Das XY-Feld und die übrigen Hauptbedienelemente nicht verkleinern.

Mute/Solo und Aktivitätsanzeigen übersichtlich in die bestehende Oberfläche integrieren. Keine redundanten Bedienelemente.

Keine Orchestral-Colours-Tabs, keine zusätzliche Instrumentenseite, keine Palettensteuerung und keine Artikulationsverwaltung.

Beide Themes und kleinere Fenstergrößen tatsächlich visuell prüfen.

### 6. Kein technischer Ballast aus 5.0

Nicht übernehmen:

- Piano, Horns, Trumpets und Low Brass als zusätzliche Rollen.
- Orchestral-Colours-Materialien und Auswahlpfade.
- Zusätzliche MIDI-Ausgänge.
- Keyswitch- und Artikulationsarchitektur.
- Instrumentenprofilverwaltung.
- Zugehörige technische Zustände, Parameter und GUI-Komponenten.

Die ursprüngliche Vierer-Architektur bleibt maßgeblich.

### 7. Verbindliche musikalische Regressionsabsicherung

Intern getrennte, nachvollziehbare Entwicklungsschritte und Commits verwenden.

Zunächst nachweisen, dass die reine GUI- und Versionsanpassung gegenüber `600748d` keinerlei musikalische Abweichungen erzeugt.

Anschließend die einzelnen Fehlerkorrekturen separat prüfen.

Für den abschließenden Vergleich die bereits erstellte umfangreiche Bestandssicherung mit ihren 1.649 Prozessorfällen und dem dichten Materialauswahlraster wiederverwenden, soweit auf 4.x anwendbar.

Verbindlich:

- Identische harmonische Materialverteilung.
- Identische beobachtete Harmonieentwicklung.
- Keine veränderten musikalischen Auswahlgewichte.
- Keine verschlechterte XY-Reaktionsfähigkeit.
- Vollständige MIDI-/CC-Identität außerhalb der konkret nachgewiesenen Folgen der beauftragten Fehlerkorrekturen.

Jede Abweichung einzeln kausal erklären.

Keine ungeklärten musikalischen Abweichungen als bestanden deklarieren.

Insbesondere die bereits geschätzten musikalischen Eigenschaften von Morricone, Barry, Williams und den übrigen Profilen schützen.

Bestehende 4.x-Projektzustände und CUSTOM-Materialien weiterhin korrekt laden. Die gemeinsame VST3-Identität bewusst erhalten. Eine vollständige Übernahme neuer 5.0-spezifischer Projektinhalte ist nicht Bestandteil dieses Auftrags.

### 8. Technische Abnahme

Die relevanten vorhandenen Funktions-, Transport-, Ownership-, LIVE-, Export- und Performanceprüfungen durchführen.

64 und 128 Samples bei 44,1 und 48 kHz berücksichtigen.

Keine spekulativen Performanceoptimierungen oder zusätzlichen Architekturumbauten.

Die tatsächliche GUI in beiden Themes überprüfen.

Windows-Build, pluginval Strictness 8 und Paketprüfung durchführen.

### 9. Abschluss

Einen einzigen integrierten Windows-x64-VST3-DEV-Build von **STROMSCORE 4.1 – The Musical Painter** bereitstellen.

Keine Zwischenbuilds zur Einzelabnahme durch den Anwender.

Vollständigen Entwicklungsbericht, musikalische Vergleichsnachweise, Screenshots und dauerhaft erreichbaren Downloadlink auf GitHub bereitstellen.

Die unveränderte ursprüngliche Vierer-Referenz und die archivierte Fünfer-Version bleiben jederzeit verfügbar.

Kein offizielles Release, keine Homepage-Änderung und kein neues Feature-Projekt beginnen.

Nach Bereitstellung Entwicklungsstopp zur praktischen Hörabnahme.

**Oberstes Ziel: Das musikalisch geliebte STROMSCORE der Vierer-Version bewahren und ausschließlich eindeutig begründete Verbesserungen übernehmen.**