# X-MAS P1 – abgegrenzte gemeinsame Umsetzung

Ausgang 4cd8ff4; eigenständiger Branch develop/xmas-p1. Originalarchiv b57365d; vollständige unabhängige Einzelzuordnung unter docs/research/xmas/TECHNICAL_INVENTORY.json. Keine gelieferten Python-Module ausgeführt. Tatsächlich 197 MIDI-Dateien mit 11890 Note-ons; 230 überlappende gleichkanalige Anschläge, keine Laufzeitvorgabe.

## Notwendige, begrenzte Kernergänzungen

1. 19/50 Modelle enthalten halbtaktige Harmoniezeiten; ohne sie fehlen Scherzo, Heimkehr und Festlichkeit. Chord erhält eine validierte rationale Taktspanne (bestehender Zähler bars, neuer Divisor 1/2); Ausführung ausschließlich über die vorhandene 960-PPQ-Timeline. Keine Floats, neue Uhr, Scheduler-/Swing-Umstellung oder zeitliche Streckung. Katalogkapazität bereits aus Daten abgeleitet (H46 neun Slots). H46 verwendet den bestehenden generativen Performer mit vollständiger Quellharmonik/Voicings; keine Nutzung des achtstelligen Layer-Bassvertrags außerhalb seiner Kapazität.
2. AuthoredMotifSource erhält eine explizite Tick-Einheit für die Eingangsnotation (Default240 unverändert, Triolen320/160). Vollständige Motive über acht Noten bleiben zurückgestellt. Rollen werden nicht beliebig umgedeutet; kleine TU/AR-Zellen können vollständig als harmonisch geprüfte Layerfiguren eingebunden werden.
3. 16 Modelle × zwei vorberechnete bedrohte Farbframes: gleiche ID, Grundtöne, Bässe, Dauern und rhythmische Quellen. Neue exakte Tonmengen im vorhandenen Akkordregister, keine Ersatzakkorde. Unveränderliche gemeinsame Datenprojektionen; keine zweite Komposition, Echtzeitanalyse oder Velocity-Überblendung. Konkrete Variantframes dürfen ihre absichtlich dissonanten Tonmengen lokal schützen; RISS bleibt unverändert. Tatsächlicher Kontext und Quellvoicings müssen dieselbe Farbe verwenden, einschließlich Lock/CUSTOM/Export.
4. Kleine gemeinsame Tonfunktionen für explizite Teilvoicings und bassbezogene Terzlagen. Diatonische Oberstimmennachbarn nur mit vorberechnetem Zielereignis, tatsächlicher schrittweiser Auflösung und quellenbezogenem Tonvorrat. NX/chromatische Bassnachbarn ohne vollständigen Auflösungsvertrag zunächst zurückstellen.
5. DRUMS: Quellenmuster über vorhandenes Preset-Feld auf ausdrücklich gewählte bestehende Spur; MIDI-Note, Kanal, Name und Mute des Anwenders bleiben maßgeblich. Keine Generator-GM-Zuordnung, keine automatische Aktivierung. Genaue Quell-Velocities brauchen optionale gemeinsame Step-Dynamikdaten (Default0 = bisherige Ausgabe); keine zusätzlichen Regler. Ganze 16/32-Schritt-Spuren sind geeignet; längere/ternäre Drumperioden werden nicht gekürzt.

## Gemeinsame musikalische Anbindung

- Möglichst alle50 vollständigen Harmonien mit wirklichen Bass-/Dauerdaten, offenen Quelllagen und physischen gemeinsamen Stimmen.
- Ganze ternäre/3er-/5er-Figuren im bestehenden Layer-Performer; kein DAW-Takt-/Tempowechsel. Swing bleibt bewusst die bestehende globale rhythmische Ausgestaltung.
- Vorhandene räumliche Texturfamilien für echte passende Nachbarschaften. Die 26 Forschungsfamilien verbinden teils einzelne Pivot-Slots unterschiedlicher Vollverläufe: keine falschen Ganzfolgen-Farbmorphs oder obligatorischen Ketten. Reguläre gebundene Moll-Dur-/Innenstimmenwechsel bleiben gleichwertig. UNRUHE0 vollständig nutzbar.
- Keine AMERICANA-Auswahl, zusätzlichen Ausgänge, Tremolo-/Glissando-Rollen oder profilübergreifenden musikalischen Regeln.

## Absicherung

Vor X-MAS-Anbindung gemeinsame Dauer-/Notationserweiterungen isoliert prüfen. Dann natürliche Plugin-Produktion, zwölf Tonarten, 3/8/5/8/7/8, Halbgrenzen, Seek/Loop/Stop, Mute/Solo/Follow/Manual, Register, Motive, Zwillinge und tatsächliche Live-/Export-Gleichheit prüfen. Bestehende neun Profile plus CUSTOM mit gefrorenem Prozessor /tmp/xmas-reference-shore-ec88b9c vergleichen. Performance64 Samples44,1/48kHz, statisch und bewegtes Feld. Unverändert bleiben alle neun Profile, akzeptierte Referenzen und Release4.0. Ein finaler geprüfter Windows-Hörbuild, keine Zwischenpakete.

Musikalische Qualität erst nach Anwender-Hörabnahme; mangels Korpus keine Originalpartitur-Ähnlichkeitsprüfung behauptet.
