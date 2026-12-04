# Laufende Untersuchung der Rollenübergaben

Basis: e407a07 (Dokumentationsstand da11be8). Offizielles Release 4.0 bleibt unverändert.

## Auftragserweiterung

Der Anwender hat die systematische Suche nach gleichartigen Fehlern und deren gezielte Behebung ausdrücklich beauftragt. Keine spekulativen musikalischen Änderungen, keine neue Kompensationsarchitektur.

## Gesicherter Zwischenstand

- Der normale gehaltene LF-/LB-Verbraucher wird bei einem Materialneustart mitten im Akkord nicht aufgerufen. `restart` wird zwar ermittelt, ist aber keine Auslösebedingung in `render`. Im tatsächlich automatisch aufgenommenen CUSTOM-Paar JG-H-065 → JW-H14 entsteht dadurch eine 3,6 Sekunden lange LF-Lücke (100 BPM, Wechsel zum nächsten Schlag). Eine isolierte Änderung der Auslösebedingung beseitigt diese Lücke.
- Der LF/LB-Einsatz bei Mute/Solo und Aktivierung wird zusätzlich geprüft: `enterNow` wird bisher an Szenen-/Trägheitsfunktionen gebunden.
- Die vorgezogene CUSTOM-Retirement-Sperre kann gültige Begleitung während des Wartens auf das Wechselraster verhindern. Die pauschale diagnostische Abschaltung ist kein Produktvorschlag; musikalische Zellen und Vordergrundgedanken müssen geschützt bleiben.
- Frühere CUSTOM-Stände klingen in einigen Messungen kontinuierlicher, führen aber wesentlich weniger angeforderte Materialwechsel aus. Hohe Gate-Werte allein belegen keine korrekte Übergabe.
- Die automatische Goldsmith-Auswahl verändert sich schon in Auftrag 15. Dies wird von tatsächlich verlorenen Einsätzen getrennt untersucht.

## Reproduktion des Anwenderfalls

CC aktiv, CC1/CC11 jeweils 60–127, D, 4/4, 100 BPM, Dichte 100 %, unbegrenzte Wiedergabe. Tatsächlich gespielte und anschließend aufgenommene Vorlagen 90065/40014/90018/90074/40010. Keine erzwungenen Katalogindizes. Die exakte gespeicherte Palette des Anwenders liegt nicht vor; ihre zusätzlichen Rhythmus-/Motiv-/Ausführungsreferenzen lassen sich aus den Harmonienamen allein nicht rekonstruieren.

## Abgeschlossener Korrekturstand

Die nachgewiesenen gehaltenen Wiedereinstiegsfehler, einschließlich Kontroll-/Profilwechseln und gleicher CUSTOM-Harmonik mit geändertem Träger, wurden korrigiert. Die Standard-Sperre für noch gültige wartende Begleitung wurde eingegrenzt. Keine zusätzlichen Auffüllereignisse. 8/8 gezielte Tests bestanden, einschließlich realem Prozessor, CC und Live-/SMF-Vergleich. Finale Renderings: 56 normale 64-Takt-Fälle, 19 rekonstruierte 32-Takt-CUSTOM-Fälle; acht statische MIDI-Kontrollen exakt gleich. Bericht: ../ROLE_DROPOUT_AUDIT.md.

## Ursprünglich offene Punkte (historischer Zwischenstand)

Systematische Wiedereinstiegsprüfung, gezielte Produktkorrekturen samt Regressionstests, kontrollierte Vergleichsmatrix, abschließender deutschsprachiger Ursachenbericht und MIDI-Hörbeispiele. Bisher keine Produktänderungen, kein Push, kein Build. Historische und diagnostische Laufzeitkopien liegen ausschließlich im temporären Verzeichnis; Rohdaten und Messwerkzeuge sind hier gesichert.

## Verbleibend

Praktische musikalische Hörabnahme der Korrekturen und gegebenenfalls exakte Anwenderpalette. Weitergehende CUSTOM-Motivkontinuität bleibt ein ausdrücklich dokumentierter Entscheidungspunkt, keine stillschweigend implementierte neue Funktion. Kein Push, kein neues Installationspaket, offizielles Release unverändert.
