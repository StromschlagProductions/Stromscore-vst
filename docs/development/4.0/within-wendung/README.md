# Reproduktion: Cachefix und begrenzte Besetzungsversuche

Produktgrundlage 126155d (V9 + ausschließlich Cachefix). Kein V11, keine experimentelle Produkt-Policy.

```sh
python3 docs/development/4.0/grid-response-audit/build_probe.py /tmp/grid-response-cache-fixed
python3 docs/development/4.0/within-wendung/cache_compare.py /tmp/grid-response-cache-fixed/probe
python3 docs/development/4.0/within-wendung/build_experiment.py /tmp/within-wendung-experiment
python3 docs/development/4.0/within-wendung/study.py /tmp/within-wendung-experiment/probe
```

Python 3 und C++17 (`/usr/bin/c++`) genügen. Keine JUCE-/Plugin-/Windows-Kompilation. Die Programme kopieren Produktionsheader mittels `Tests/ExecutionFixtures.py`. Nur die experimentelle Kopie erhält `experiment_members.inc` und begrenzte Aufrufstellen. Der Produktionsgenerator wird nicht durch diese Skripte verändert. `provenance.json` protokolliert die Quell-/Datenbäume und den Hash des Versuchsbausteins. Der Builder lehnt eine V11-Version ab und verlangt den tatsächlich implementierten Cachefix.

Cache-Vorherdaten sind die gespeicherten echten V9-Ströme in `grid-response-audit/results/RAW.zip`; die isolierte Korrektur wird gegen alle 118 Fälle verglichen. Jede neue instrumentierte Ausführung muss zusätzlich mit der uninstrumentierten Ausgabe übereinstimmen. Änderungen werden ausschließlich in `CACHE_RAW.zip` gespeichert; `CACHE_RESULTS.json` enthält auch alle unveränderten Fälle.

Die Experimentprobe hat die zusätzliche rein diagnostische CLI:

`probe style seed scenario bars grid unrest block experiment [key] [protection]`

`experiment`: 0=Cachefix, 1=Besetzung/Lage, 2=zusätzlich Halbe-Bass. Dies ist **kein Pluginparameter**. `key`: 0–11, Standard D=2. `protection`: 1=manuelle Fläche, 2=manueller Bass, 3=Hold, 4=LF-Register 60–78, 5=Dichte 50 %. Explizite Einstellungen lassen den Versuch aussetzen; Schutz 4 prüft den bestehenden Instrumentenfallback.

Die Szenarien stammen aus `grid-response-audit/README.md`. Zusätzlich Szenario 13: Sprung auf 5/5 % bei Viertelnote 8,375. Das unterscheidet einen echten Schlagtermin von einem zufällig bereits taktsynchronen Eingriff. Parameterzeitpunkte bleiben auf 0,125 Viertel unabhängig von den Audioblockgrößen.

`E` sind tatsächliche MIDI-Ereignisse; `S` beobachtete Zustände; `X` die experimentelle Ausgestaltungsentscheidung am erlaubten Raster; `L` die tatsächlichen Layer-/Sequencerquellen nach der Verarbeitung. Gleiches `X`-Ziel erzeugt keinen weiteren Besetzungsanschlag. Ausgabe von X ohne neue Stufe ist noch kein hörbarer Erfolg.

`study.py` vergleicht jede bewegte Ausgabe mit dem statischen Nichtstun derselben Variante, prüft zusätzlich gegen die harmonische E0-Zeitlinie und testet MIDI-Ownership/Chord-Tonklassen. Die beiden experimentellen Modi beginnen absichtlich reduziert; dieser Ausgangsunterschied ist ausdrücklich kein Nachweis einer Eingriffsreaktion. Noten, physische Pitchdifferenzen, neue Artikulationen und bloße Quellenentscheidungen werden getrennt erfasst.

Höranleitung: `MIDI_README.txt`. Die Versuchsgewichte/Stufen sind konstruierte Modellannahmen, keine fertige kompositorische Stilgrammatik. Im Plugin ist allein der Cachefix aktiv.
