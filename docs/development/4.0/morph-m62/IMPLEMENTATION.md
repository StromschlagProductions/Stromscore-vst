# M6.2 – vorbereitete harmonische Beziehungen persönlicher Spielarten

Basis: praktisch abgenommener Build121671b und vollständiger Sicherungsstand305b9ab. Referenz/Performance-Abnahme: [ACCEPTED_REFERENCE_121671b.md](../ACCEPTED_REFERENCE_121671b.md). RISS wurde getrennt in93ce564 ausschließlich in der Velocity angepasst. V9/Rhythmuscache bleiben Grundlage, V11 ausgeschlossen. Release4.0 bleibt unverändert.

## Musikalischer Umfang

MORPHING BERECHNEN untersucht jetzt zusätzlich die **vollständig gespeicherten Akkordfolgen** lokaler persönlicher Nachbarschaften. Die Herkunfts-ID wird nicht als musikalischer Beweis benutzt. Voraussetzung dieser begrenzten Familie sind gleiche geordnete Grundtöne, explizite Bassvorgaben und Akkorddauern sowie gleicher Slotumfang. Dies ergibt einen exakten gemeinsamen Phasenbezug auf der vorhandenen Zeitleiste. Abweichende Akkordfarben werden nur übernommen, wenn eine bereits validierte gemeinsame Farbstimmenfamilie sie tatsächlich beschreibt. Nicht nur der erste Akkord wird verglichen: Ein unpassender späterer Slot verwirft die harmonische Beziehung der gesamten Folge.

Damit sind unter anderem Moll-Major7/Moll7/Moll6, Dur/Moll-Terzumfärbung und bereits beschriebene Add-/Sept-/erweiterte Farben verwendbar. Zwischenklänge kommen ausschließlich aus der betreffenden vorhandenen Familie. Kein allgemeines Zusammenmischen von Tonklassen, keine zufälligen Zwischenakkorde, keine neue Kompositionsengine.

Herkunftsprofile dürfen verschieden sein. Unabhängige Schichten, Sequenzen, Quelllagen, gebundene Registergeometrie, eigenständige Pedale und explizit gespeicherte manuelle Flächen gelten nicht als Erlaubnis zur harmonischen Umdeutung. Dort bleibt der reguläre Übergang; geeignete bestehende Texturbeziehungen können unabhängig davon erhalten bleiben. Verschiedene Grundtonfolgen, Slash-Bass-Funktionen und nicht übereinstimmende Dauern werden in diesem Schritt ebenfalls regulär übergeben. Dies ist ein hörbarer, begrenzter M6.2-Schritt, keine allgemeine Harmonisierung beliebiger Paletten.

## Bestehender Performer und Sicherheit

`CustomMorphPlan.h` bereitet Beziehungen und Familienindizes ausschließlich beim expliziten Berechnungsauftrag bzw. der Dokumentvalidierung außerhalb des Audiothreads vor. Die immutable Bibliothek wird weiterhin durch den vorhandenen Store publiziert. Im Audiothread gibt es nur die vorhandene Nachbarschaftsabfrage und eine begrenzte Auswertung der vorbereiteten Slots. Kein Katalog-/Akkord-Suchverfahren je Block, kein persistenter musikalischer Ergebnis-Cache.

`MusicalMorphAdapter.h` setzt die Farbstufe am vorhandenen WECHSEL-Termin in der vorhandenen harmonischen Projektion um. Die gespeicherten Originale werden nicht überschrieben; Grundton, Bassanker, Dauern und Aufführungsphase bleiben erhalten. Bestehende Stimmführung, Harmonieplanung, Motivkontext und tatsächlicher MIDI-Notenbesitz bleiben gemeinsame Verbraucher. Klingende Gemeinsamtöne werden durch die vorhandene `VoiceBinding`-/Claim-Verwaltung gebunden; die Farbstimme wird möglichst nah geführt. Eine neue Farbe veranlasst den bestehenden Performer zum Eintritt, keine neue Szene und keinen neuen Wurf. Ungeeignete Instrumentenlagen werden nicht durch fremde oder geklemmte Tonhöhen ersetzt.

AUTO bleibt maßgeblich; manuelle Flächenspielweise und ausgeschaltetes Follow haben Vorrang. HARMONIE HALTEN friert die tatsächlich aufgeführte Zwischenfarbe ein. UNRUHE ist keine Zugangsvoraussetzung. Bestehende unabhängige Extremfunktionen werden nicht global umgestellt.

## MERKEN, Speichern und Laden

Zwischenfarben tragen bei Bedarf pro Akkord einen Nachweis der gemeinsamen, bereits validierten Farbstimmenfamilie. Der vorhandene Harmonie-Loader prüft diesen Nachweis gegen die vorhandenen zulässigen Quellfarben. Grundtöne, Bassvorgaben und Dauern kataloggebundener Quellen bleiben strikt geprüft. Es gibt keine pauschale Freigabe beliebiger Akkordtypen. Dadurch kann ein tatsächlich gehörter Zwischenklang auch ohne den ursprünglichen Nachbarpunkt als Favorit erhalten bleiben. Vorhandene Identitätshashes ohne Farbnachweis bleiben unverändert.

Der vorbereitete Cache enthält die konkreten Slotabsichten und ist mit dem gespeicherten Material/den Positionen verknüpft. Beim Laden wird er außerhalb des Audiothreads erneut berechnet und vollständig verglichen. Manipulierte oder veraltete Pläne werden nicht ausgeführt. Alte gültige M6.1-Pläne werden einmalig als reine Texturpläne in das aktuelle Laufzeitformat überführt; erst erneutes MORPHING BERECHNEN aktiviert die neue harmonische Analyse. Kein dauerhafter zweiter Laufzeitpfad.

## Prüfstand

Die neuen gezielten Tests prüfen tatsächlich gespielte und gemerkte Barry-Endpunkte, gleiche Ursprungs-ID mit anderer gehörter Farbe sowie vollständige Folgen aus zwei Akkorden mit unterschiedlichen Herkunftsprofilen. Zwölf Tonarten, alle Wechselraster, Swing, Richtungsumkehr, schnelle Sprünge, Hold, manuelle Eingriffe, Follow, eingeschränktes Register, geteilte MIDI-Kanäle, Seek, Blockgrößen, unveränderte Quellen und physische Note-on/off-Bilanz sind enthalten. Produktionspfad und Export werden gesondert geprüft; endgültige Belege und Performance-Messungen folgen im Abschlussbericht.

## Grenzen und Stopp

Noch keine Übergänge zwischen unterschiedlichen harmonischen Phasenmodellen, keine neu erfundenen Modulationen, keine übergreifende Quellen-/Figurenübertragung. Eine normale Übergabe bleibt eine gültige musikalische Entscheidung. Musikalische Überzeugung ist bis zur Studio-One-Hörabnahme vorläufig. M6.3, M7 und ORCHESTRAL COLOURS werden nicht begonnen.

### Gesicherter Zwischenklang bei HARMONIE HALTEN

Die reine laufende Projektion wäre beim Wiederherstellen eines gehaltenen CUSTOM-Projekts unzureichend: Der bisherige gehaltene Favorit enthielt noch die native Endpunktfarbe. Beim bewussten Aktivieren von HARMONIE HALTEN wird deshalb der tatsächlich gehörte Zwischenklang in den vorhandenen gehaltenen Favoriten übernommen, einschließlich validierter Farbfamilien-Provenienz. Die Feldpunkte bleiben unverändert. Kein zweiter Hold-Speicher, keine zusätzliche Zeitbasis, keine neue Szene, keine erzwungene Artikulation. Ein zusätzlicher echter Prozessor-Projektrundlauf prüft genau diesen Fall.

Die portable Farbfamilien-Provenienz wird im Dokument und im Identitätshash durch den bestehenden stabilen Familiennamen beschrieben. Ein kompakter Index ist ausschließlich die daraus abgeleitete Laufzeitdarstellung. Eine spätere Umordnung der Familientabelle ändert damit nicht die musikalische Identität gespeicherter Zwischenklänge. Unbekannte Familiennamen werden beim Laden abgewiesen; die Prüfung liegt außerhalb des Audiothreads. Der gezielte Prozessor-Test prüft dies einschließlich positiver Projektrundläufe.


### Tatsächlicher Quellkontext beim Merken

Ein gezielter Produktionspfad-Vergleich zeigte einen unmittelbar zugehörigen M6-Erfassungsfehler: Bei einer abgeleiteten Spielart wurden die frei gewählten CUSTOM-Punktkoordinaten als musikalischer Quellkontext gespeichert. Reproduktion: tatsächliche QuelleX/Y=30/20, Feldposition38/10, gemerkter BassHalbe; zuvor enthielt der Snapshot fälschlich38/10. Beim Wiederaufruf konnte damit eine andere Intensität bzw. Registerpräferenz entstehen. `captureCustomIdentity()` übernimmt bei aktiver gespeicherter Quelle jetzt deren tatsächlich verwendete musikalische Koordinaten, getrennt von der Feldadresse. Danach wird korrekt30/20 gespeichert. Normale Stilaufnahmen behalten weiterhin ihre tatsächliche laufende XYZ-Position. Bestehende gespeicherte Favoriten werden nicht nachträglich umgedeutet.

Dies verändert keine laufende Morphing-Tonfolge. Neu gemerkte Zwischenstände und der davon abhängige gehaltene Projektzustand behalten ihren wirklichen Quellkontext. Neue Assertions prüfen sowohl die tatsächlich gehörte rhythmische Zwischenstufe als auch HARMONIE HALTEN und Projektneuladung. Vorher-/Nachherbeleg und ausführbarer Diagnosequelltext sind erhalten.
