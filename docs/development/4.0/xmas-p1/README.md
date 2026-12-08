# X-MAS P1 – erster spielbarer Hörstand

Eigenständiger Entwicklungszweig `develop/xmas-p1`, Version **4.0 DEV**. Die musikalische Hörabnahme in Studio One steht aus. Das offizielle Release 4.0 und die bisherigen Referenzstände bleiben unverändert.

## Einstieg

- [Windows-Download und Prüfnachweis](WINDOWS.md)
- [Kurze Höranleitung mit konkreten Feldwegen](listening/HOERANLEITUNG.txt)
- [MIDI-Hörpaket: tatsächliche Engine-Ausgabe](listening/XMAS_P1_LISTENING.zip)
- [Konkrete Noten- und Harmoniebeispiele](listening/MIDI_EXAMPLES.md)

X-MAS im vorhandenen Stilselektor wählen. Zunächst 4/4 bei etwa 100 BPM, AUTO für Fläche/Bass/Arpeggio, Folgt Akkorden EIN, DICHTE 100 %, WECHSEL nächster Schlag und UNRUHE 0. Ohne Fahrt/Aufbau und zunächst ohne Hauptmelodie/Gegenstimme hören. Instrumentierung, Kanalzuweisung und Tonumfänge bleiben beim Anwender. Optionale Quell-Drumfiguren werden ausdrücklich auf eine selbst gewählte vorhandene Spur geladen; keine automatische GM-Belegung.

## Umfang und Grenzen

50 vollständige Harmonien mit 243 Feldern, 32 vorberechnete bedrohte Farbframes, 31 vollständige Rhythmusspuren, 20 HM-/GS-Motivformen und drei native TU-/AR-Zellkandidaten sind angebunden. 23 untersuchte Beziehungen nutzen die vorhandenen räumlichen Textur-Morphing-Familien bereits bei UNRUHE 0; drei weitere bleiben reguläre Übergänge. Das bedeutet keine Umsetzung aller 26 recherchierten Einzel-Pivotketten als neue harmonische Morphing-Performer. Elf vollständige Quell-Drumspuren sind optional manuell ladbar.

Neun längere Motive und musikalisch noch nicht ausreichend qualifizierte NX-/Nachbar-, GS-/ST- und lange/ternäre Drumverträge bleiben vollständig archiviert. Nicht jede importierte Quelle wurde in der begrenzten natürlichen Produktionsstichprobe tatsächlich gehört; beobachtete IDs stehen in den Rohprotokollen. Seltene Linux-Lastspitzen und die Eignung auf dem späteren Live-Laptop bleiben offene Prüfpunkte. Technische Abnahmen ersetzen keine musikalische Hörabnahme.

## Nachvollziehbare Unterlagen

- [Implementierung, gemeinsame Architektur und begründete Grenzen](IMPLEMENTATION.md)
- [Lokale Prüfungen und tatsächlicher Prüfumfang](VALIDATION.md)
- [Feldabdeckung mit tatsächlichem Auswahlalgorithmus](validation/COVERAGE.md)
- [Performance, exakte MIDI-/CC-Neutralität und verbleibende Ausreißer](performance/PERFORMANCE.md)
- [Vollständiges Originalarchiv und unabhängige Bestandsaufnahme](../../../research/xmas/README.md)
- [Maschinenlesbare endgültige Quellenzuordnung](../../../research/xmas/RUNTIME_ID_MAP.json)

Nach Bereitstellung des geprüften Windows-Hörpakets Entwicklungsstopp zur praktischen Anwenderabnahme. Keine Americana-, Tremolo-, Glissando- oder zusätzliche MIDI-Rollen-Implementierung.
