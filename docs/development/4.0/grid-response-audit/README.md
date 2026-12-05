# Reproduktion: tatsächliche Feldreaktion auf V9

Produktquellstand f1c9ba6, ohne V11. Alle Änderungen dieses Verzeichnisses sind Diagnose/Dokumentation; keine Produktänderungen.

```sh
python3 docs/development/4.0/grid-response-audit/build_probe.py /tmp/grid-response-v9
python3 docs/development/4.0/barry-ab-builds/build_probe.py /tmp/grid-response-reference
python3 docs/development/4.0/grid-response-audit/analyze.py /tmp/grid-response-v9 /tmp/grid-response-reference/probe
```

Erfordert Python 3 und `/usr/bin/c++` mit C++17. Keine JUCE-/Plugin-/Windows-Kompilation. Beide Builds kopieren den aktuellen Produktionsheader in eine Testfixture; deshalb nur vom dokumentierten Source-/Datenbaum reproduzieren. `provenance.json` protokolliert dessen Git-Bäume. `build_probe.py` verlangt ausdrücklich die V9-Funktionssignatur und akzeptiert die V11-Version nicht. Referenzprobe enthält keine alten Katalog-/Retentionseingriffe. `analyze.py` verlangt Ereignisgleichheit jeder instrumentierten Ausführung zur uninstrumentierten sowie Gleichheit des alten 64-Takt-Diagonalfalls zur Referenzprobe.

CLI der neuen Probe: `probe style seed scenario bars grid unrest [block]`; Stile 0–7 laut `ProfileIdentity.generated.h`; Raster 0=Schlag, 1=Takt, 2=zwei Takte, 3=vier Takte. Parameter werden alle 0,125 Viertelnoten aus derselben Zeitfunktion aktualisiert, unabhängig von der Audioblockgröße.

| Szenario | Eingabe |
|---|---|
| 0 | Kein Eingriff, 0/0 |
| 1 | Ab Viertelnote 8 diagonal auf 20/20 bis Viertelnote 64 |
| 2 | Ab 8 im Abstand von acht Vierteln zwischen 0/0 und 20/20 wechseln |
| 3 | Ab 8 auf 20/20, halten |
| 4 | Ab 8 auf 10/10, halten |
| 5 | Ab 8 auf 5/5, halten |
| 6 | Ab 8 X=20 %, Y=0, halten |
| 7 | Ab 8 X=0, Y=20 %, halten |
| 8 | Langsame Dreiecksfahrt 0–20 %, in der Hauptmatrix nicht verwendet |
| 9 | Kontrollsprung auf 45/15 %, halten |
| 10 | Deutlicher Kontrollsprung auf 80/80 %, halten |
| 11 | Langsam 0/0→20/20 von 8 bis 128, dann halten |
| 12 | Exakte alte V9-Diagonale 0/0→35/35 von 8 bis 128, dann halten |

Rohformat:

- `E,sample,kind,channel,key,value,output`: tatsächliche Ereignisse, kind 0=Note/1=CC.
- `S`: beobachteter Zustand alle 0,25 Viertel; Schema in `analyze.py`, Zeiten sind Beobachtungsobergrenzen.
- `G,tick,x,y,z,id,slot,relative_fit,retention,live_movement,decision,chosen`: tatsächliche reguläre Schlag-/Rasterprüfung; `keep` liegt vor der eigentlichen Auswahl, `select` protokolliert die wirklich gewählte ID.
- `P,tick,previous,chosen`: tatsächliche normale Phrasenwahl; Sonderzyklen können stattdessen ihren eigenen Pfad verwenden.
- `Q`: tatsächliche kalte Kandidatenwolke. Je Option `ID:relativeFit:profilePreference:slots:coldChosenID`; letzter Wert gehört zur gesamten Auswahl und ist je Option wiederholt.

`grid`-Modus: `probe grid style`. 441 Punkte je Stil: X/Y=0..20 in 1-%-Schritten, Z=0, Seed 23, frische Wahl bei Position 0 ohne Hörerfahrung. Kaltstart, laufende Beibehaltung und autonome Wahl nicht verwechseln.

`RESULTS.json` enthält 118 Fallauswertungen und 126 Neutralitätsprüfungen; gleiche unveränderte Basisläufe werden wiederverwendet. `RAW.zip` enthält alle Hauptfälle und deren genaue Gate-/Phrasenspuren, `GRIDS.zip` alle acht 1-%-Raster. `SUMMARY.csv` ist ein Index, kein musikalisches Ranking. `NOTE_EXAMPLES.json` rekonstruiert ausschließlich physisch offene LF/KF/LB/KB-Noten aus E-Ereignissen. `BARRY_TARGET_MAP.json` evaluiert ergänzend die unveränderte Passungsformel mit den tatsächlich exportierten Float-Ankern. Reproduktion dieser beiden Zusatzdateien: `python3 docs/development/4.0/grid-response-audit/derive_examples.py`.

A/B-MIDI-Paare vergleichen Benutzereingriff mit Nichtstun bei gleichem Zeitverlauf, nicht neue Musik mit anders langem Vorlauf. Vollständige Erläuterung in `MIDI_README.txt` und im ZIP. Alle SMF-Ereignisse werden beim Erzeugen vollständig zurückgelesen.
