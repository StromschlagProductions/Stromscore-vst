# Orchestral Colours P1 – Arbeitsstand

Ausgangspunkt: a3b7b2e (Studie), musikalische Referenz 600748d / Abschluss 4478f35. Eigener Branch develop/orchestral-colours-p1; keine Änderung der unabhängigen 4.x-Linie.

## Materialprüfung, 9. Dezember 2026

Originalpaket unverändert unter docs/research/orchestral-colours/p1/canonical archiviert. Exportprüfung mit tatsächlichem Repository: 52 Studien, 4.576 Notenereignisse, null Befunde. Mutationstest: 26/26 erkannt. Vier Griffweitenhinweise sind keine Freigabe zur Änderung der Quellvoicings. Protokolle unter validation/.

## Verbindliche Oberflächenergänzung

Oberer Arbeitsbereich bleibt erhalten. Unterer Bereich mit zwei reinen Ansichtsseiten BASISORCHESTER und ORCHESTRAL COLOURS. Vier vollwertige Felder für Piano, Horns, Trumpets, Low Brass: Aktivierung, M/S, Kanal, Intensität, Oktave, Tonumfang samt Lernen, Aktivität und feste geeignete Artikulation. Nur AUTO; keine unwirksamen manuellen Spielweisen. Kompakte dauerhaft sichtbare Übersicht aller Instrumentengruppen einschließlich Drums mit direktem M/S. Beide Themes und Skalierung erhalten. Seitenwechsel verändert keine musikalischen Parameter.

## Noch offen

Laufzeitintegration, Nachweis Palette AUS gegen 600748d, koordinierte Piano-/Blech-Verbraucher, Oberfläche/State/Export/LIVE, gezielte musikalische und technische Prüfungen, Performance und gemeinsamer Windows-Hörbuild. Noch keine Aussage über akustische Orchesterqualität.

## Ausgangsarchitektur – erster Kontrollnachweis

Vier zusätzliche physische Ausgänge (Standardkanäle 11–14) und vier separate Instrumentengruppen; die sechs bisherigen Textur-/Szenenindizes bleiben erhalten. Palette und Einzelaktivierungen sind standardmäßig AUS. Deaktivierte Farb-Solos nehmen nicht an der globalen Sologruppe teil. Die physische Beobachtung/Dichte-/Notenverwaltung berücksichtigt 13 Ausgänge; die vorhandenen neun Figuren-/Sequencer-Verbraucher behalten ihre Rollenidentitäten.

72 direkte Prozessorvergleiche gegen die unveränderten Quellen der Runtime 600748d sind exakt identisch einschließlich Note-on/off und CC: elf Stile plus CUSTOM, statisch und große XYZ-Fahrt, 16 Takte, Seed 23, UNRUHE 0, 64 Samples bei 44,1/48 kHz sowie 128 bei 48 kHz. Rohmessungen und Digests unter validation/off-layout/. Die initial gefundenen zusätzlichen Stop-CC123 auf unbenutzten Farbkanälen wurden beseitigt; keine Filterung der Vergleichsausgaben.

MusicalTime und PlanningTime bestanden (exakte PPQ-Grenzen, ungerade Takte, Dauern und gemeinsame MIDI-Claims). Noch kein Abschlussnachweis für aktivierte Farben.

## Erste begrenzte Verbraucher – Zwischenstand

Statische Notationsdaten: elf Piano-Zellvarianten (neun Grundzellen plus zwei originale UNRUHE-Zwillinge), 16 vollständige Blech-Harmonie-/Satzkontexte aus allen acht Blechverfahren. Keine zweite Harmonieauswahl; vorbereitete Blechstimmen werden gegen die tatsächlich gültige gemeinsame Harmonie geprüft. Gesamte Pianofiguren werden mit einer einzigen Registerverschiebung zugelassen; keine Einzeltonfaltung. Die linke Hand übernimmt einen automatischen Bass erst bei tatsächlich zugelassenem Anschlag; manuelle Basswahl und unabhängige Pedale bleiben geschützt.

Erste Kernprüfung: natürliche automatische Verläufe aller elf Stile, aktivierte Farben, zwölf Transpositionen, 64/511 Samples, Notenbilanz und Allokationswache bestanden. Fünf Piano-Zellvarianten und vier Blechkontexte wurden in diesem noch begrenzten Feldlauf erreicht. Dies ist keine Vollständigkeitsbehauptung: kontextbezogene Erreichbarkeit, Produkt-Prozessor, CUSTOM, GUI und Gesamtvalidierung stehen aus.

OC-P06 ist vorläufig zurückgestellt: Der vorhandene Antwortplan referenziert die etablierte Motividentität. Eine unabhängige neue Nachbarzelle darf dessen Fenster nicht ohne sichere gemeinsame Zuständigkeit übernehmen. Die Zelle bleibt unverändert archiviert und in den Notationsdaten enthalten, wird aber noch nicht gespielt. Generische Neutral-Hornfarben und Pop-Akkordprojektion sind noch offen.

Oberfläche wird als 1200×736-Entwurf mit zwei Instrumentenseiten und dauerhaftem Gruppenstreifen erprobt; noch keine abgeschlossene visuelle Abnahme.
