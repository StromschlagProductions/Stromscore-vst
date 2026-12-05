# Read-only-Prüfung zur gemeinsamen Morphingarchitektur

```sh
python docs/development/4.0/morph-generalization/analyze.py
python docs/development/4.0/morph-generalization/analyze.py --check
```

Python-Standardbibliothek; kein Plugin-/Compileraufruf. Quelldaten werden ausschließlich gelesen. Das Skript bildet die tatsächlichen Profilpools und Overrides ab, berechnet beschnittene gewichtete XY-Voronoi-Nachbarschaften und vergleicht **Grundakkord-/Bassfelder bei Z=0** auf identischen musikalischen Zeitintervallen. Ungleiche Perioden werden nicht auf acht Takte gestaucht. Echte geometrische Nachbarschaft benötigt ein gemeinsames Segment positiver Länge, keine bloße Ecke. Koordinatengleiche Materialien bleiben als unterschiedliche Quellen erhalten.

`STRUCTURAL_AUDIT.zip` enthält die vollständige maschinenlesbare JSON-Auswertung aller untersuchten Nachbar-Materialpaare. `STRUCTURAL_SUMMARY.json` enthält dieselben Summen, ausgewählten Barry-Fälle und expliziten Komponenten-/Register-Gegenbeispiele ohne die langen Paarlisten. Beide sind Analyseartefakte, **keine von der Engine geladenen Übergangsvorlagen**. Ihre Erzeugung und Prüfung ist deterministisch; das ZIP benutzt einen festen Zeitstempel.

Die Z0-Prüfung erlaubt keine musikalische Gleichsetzung ohne oberen Komponenten-, Figuren-, Quellenfunktions- und Registerkontext. Jede Paarhypothese ist als nicht musikalisch freigegeben markiert. Geometrisch verbunden bedeutet nicht hörbar oder sicher morphbar. Die aus der bestehenden Prototypkarte übernommenen Zugangszahlen sind keine MIDI-Aktivitätsmessungen. Es werden keine neuen Renderings oder technischen Engine-Tests behauptet.

Eingabe-Fingerabdrücke stehen in den JSON-Daten. Für den akzeptierten musikalischen Referenzstand gelten separat `../ACCEPTED_REFERENCE_3c1ced0.md` und das Archivmanifest. Im aktuellen Auftrag bleiben `Source/`, Produktdaten, Tests, Workflows und Version unverändert.
