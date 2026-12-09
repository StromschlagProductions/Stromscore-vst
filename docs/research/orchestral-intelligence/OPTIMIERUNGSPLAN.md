# Priorisierter Qualitätsplan – bestehendes System verfeinern

Dieser Plan ist eine Entscheidungsvorlage, **keine Implementierungsfreigabe durch den Analyseauftrag**. Keine Runtime wurde verändert. Maßstab ist die musikalische Spielbarkeit unter Sprache. Die Kategorien A–F samt konkreten Fällen und Nebenwirkungen stehen in [FINDINGS.json](FINDINGS.json).

## Paket 1: unabhängige Geste und Akkordträger sauber ausführen

**A01 und A02 zuerst, intern getrennt.** Dieselben nativen Einstellungen wiederverwenden, jeweils nur eine Ursache ändern. Bestehende Event-/Anspruchsidentität und Reihenfolge verwenden, keine neue Planungsarchitektur.

1. RISS darf im Barry-Auto-Pfad nicht die alte gültige LF wie eine neue normale KF-Artikulation ablösen.
2. Harmonie-Bereinigung darf frisch erzeugte unabhängige RISS-Ansprüche nicht als obsolete Akkordtöne entfernen.

Abnahme: RISS-Tonhöhen, definierte240-Tick-Gates, Häufigkeit, Doppelstöße, Zusatzreibung und relative Velocity vollständig erhalten. Gültige LF bleibt beim unabhängigen Einwurf bestehen; echte normale Lang/Kurz-Ablösung funktioniert weiterhin. Gleichzeitige Akkord-/RISS-Ereignisse, gleiche Taste, KF-Grenze9, AUTO/manuell, Mute/Solo, CUSTOM-Barry, Transport und Export prüfen. Keine globale Lockerung der Harmonik-/Ownership-Prüfung.

Die Vorher-Rohdaten sind gesichert; nachher exakt nur die fachlich begründeten Off-/Gate-Änderungen zuordnen. Bytegleichheit außerhalb der betroffenen Ansprüche verlangen, nicht im absichtlich korrigierten Fehler. Nativer Prozessorbeleg ist Pflicht; ein im Fixture ausgeschaltetes RISS/Morphing wäre keine Korrektur.

**A03:** je einen LB-/AR-/GS-/HM-Dispatch aus der Liste isolieren. Bei einer legitimen Übergabe entscheiden, ob ein verworfener neuer Angriff gar nicht gesendet werden sollte; andernfalls die gültige Lebensdauer erhalten. Keine globale Mindestnotendauer, kein nachträgliches Verlängern aller Null-Gates. Ein verbleibender legitimer gleichzeitiger Neuanschlag muss als solcher begründet werden.

## Paket 2: vorhandene lange Blechgedanken ausdrucksvoll interpretieren

**B02**, keine neue Ausdrucksengine. Long-/Short-Absicht, tatsächliche Dauer, physische Verbindung und bestehende Phrase verwenden. Die pauschale Behandlung sämtlicher neuer Farben als Kurzrolle ablösen, ohne kurze Hornrufe oder Piano in eine obligatorische CC-Welle zu zwingen.

Erste Vergleiche: Neutral generischer B01, Barry JB-H03/H04, Williams B05/JW-H56, Herrmann B06/HE-H51, Americana B02/AM-H60. Einen kurzen Marcato-/Staccatissimo-Teil als Negativkontrolle behalten.

Abnahme: identische Note-ons/off, Tonhöhen, Velocities, Quellen und XY-Reaktionszeit. Vollständige CC-Verläufe einschließlich Pausen/Bindungen und Kanalbereichen vergleichen. Gemeinsame Kanäle besitzen nur einen CC-Zustand; nicht scheinbar unabhängige Automation versprechen. Kein An-/Abschwellen je Akkord erzwingen. Akustischer A/B-Test in den tatsächlichen Foundations-Patches. Automatische Sample-Swells bleiben aus.

## Paket 3: vorhandene Piano- und Atemverträge prüfen

**B01/D01** zusammenhängend an bestehenden Sätzen, ohne neue Vokabeln.

Piano: Griffdaten nach konkreter Voicing-Auflösung berechnen. Dokumentierte reine Handumverteilung nutzen, wo sie ohne Pitch-/Zeitänderung möglich ist. Den Beleg D1/D2/D3/A3/E♭4/F♯4/C5 nicht einfach als „passt in den globalen MIDI-Bereich“ abnehmen. Falls ein virtueller weiter Effekt bewusst gewünscht ist, das als solchen entscheiden. Keine automatische Wegnahme charakteristischer b9/7/3 und kein pauschales Brechen aller Akkorde.

Blech: generischen sechs Takte gehaltenen Hornpart gegen Einzelspieler-/Ensembleabsicht bewerten. Vorhandene Schluss-/Teilphrasen als Atemstellen nutzen; bei absichtlichem Ensembleliegen dokumentieren, wie der Gesamtklang und die andere Stimme tragen. Keine globale Atemsperre nach genau vier Takten.

Abnahme: alle bisherigen harmonischen Charaktertöne, Bindungen und Zyklusphasen bleiben sinnvoll. Einzelne Hand-/Atemstellen mit vollständigem Gesamtsatz hören. Weite oder lange Klänge sind keine automatischen Fehler. Keine neuen Rollen, CC64-Pedalpflicht oder Artikulationen.

## Paket 4: etablierte Identität und vorhandene Materialauswahl bewerten

**C03/E02** erst nach den realen Ausgabefehlern. Den Williams-Beleg mit freier Viernotenkontur und vorhandenen kanonischen Motiven gegenüberstellen. Die vorhandene frühe vollständige Reprise schützen. Ein gehörter Präfix darf nicht plötzlich die Quelle wechseln. Nur an einem bereits vorhandenen echten Neugedanken-/Ersetzungspunkt die Auswahlpräferenz beurteilen.

Barry74-Takt-HM- und Shore138,5-Takt-GS-Pause unter Sprache anhören; eine fehlende Gegenstimme bei gültiger Hauptmelodie kann musikalisch richtig sein. Dark-Synth-Sequencer nicht wie eine zweite Leadstimme behandeln. Keine feste Noten-/Wiederkehrquote und keine Erhöhung aller Einsatzwahrscheinlichkeiten.

Abnahme: benannte Originalkontur, tatsächlicher Reprisezeitpunkt, harmonisch notwendige Abweichung und musikalisch eigenständige Variante nachvollziehbar. Feldfahrten dürfen nicht durch neue Haltesperren langsamer reagieren. A/B mit identischem Seed/Steuerverlauf, keine neuen zufälligen Kompositionen als vermeintlicher Verbesserungsbeleg.

## Paket 5: schmale vorhandene Satzzuordnung erst gezielt öffnen

**C01/C02**, niedriger priorisiert. Die fehlenden Piano-Routen von Goldsmith/Shore sind nicht durch Schwellwertoptimierung zu reparieren. Vor zusätzlichen Bindungen eine konkrete bestehende Quelle, Aufgabe, Register, harmonische Funktion, Artikulation und Übergabe benennen. Der Claude-Auftrag ergänzt nur solche Satzinformationen und korrigiert bekannte Hand-/Atemdaten; keine neue große Bibliothek.

P06 bleibt zurückgestellt, bis die vorhandene Antwortidentität und V-Auflösung tatsächlich wiederverwendet werden können. B07/XMAS und B08 reduziert sind in der Stichprobe nicht beobachtet, aber ohne ausgeschöpfte Form-/Leadkontexte nicht als kaputt zu deklarieren.

Abnahme einer späteren gezielten Bindung: normale natürliche Auswahl, nicht erzwungene Quelle als alleiniger Nachweis. Keine Pflichtaktivität pro Rolle/XY-Feld. Charakter und akzeptierte Pausen der übrigen Stile erhalten.

## Querschnitt F: Performance nicht durch den Qualitätsauftrag verschlechtern

Die bisher belegten Startlasten und seltenen Linux-CPU-Spitzen bleiben offen. Vor jeder tatsächlichen Optimierung Spitzenkontext messen; keine bloß längere Memo-Lebensdauer aufgrund unveränderter XY-Koordinate. Musikalische Entscheidungen, Vorlauf, Keyswitch-/Notenbesitz und vollständige MIDI-/CC-Ausgabe müssen erhalten bleiben. Kein allgemeiner Performanceumbau als Voraussetzung der lokalen RISS-/Ausdruckskorrekturen.

Umfassende Plattform-/Sanitizer-/Paketprüfung später an einem beauftragten gemeinsamen Meilenstein bündeln. Dieser reine Analyseauftrag baut nichts. Der aktuelle P2-Windowsnachweis bleibt unverändert und ist keine akustische Freigabe.

## Nicht Bestandteil

Tremolo, Glissando, automatische Sample-Swells, neue Instrumentengruppen/-ausgänge, neue Kreativregler, eigenständige Orchestrierungsengine, umfangreiche neue Harmonie-/Motivimporte und eine neue globale Transport-/Morphingarchitektur. Keine Änderung der unabhängigen4.x-Linie.
