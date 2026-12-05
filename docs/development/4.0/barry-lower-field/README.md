# Enger Barry-Vergleich, 5.12.2026

[Ergebnisbericht](../BARRY_LOWER_FIELD_VARIANTS.md). Reine Offline-Versuche; keine Änderungen an `Source/` oder produktiven Daten. Keine zusätzlichen Profile, GUI-Funktionen, Plugin-Builds oder Veröffentlichungen.

## Reproduktion

Ab Repositorywurzel, Python-Standardbibliothek und C++17-Compiler:

```sh
python3 docs/development/4.0/barry-lower-field/build.py /tmp/stromscore-barry-lower
python3 docs/development/4.0/barry-lower-field/run.py /tmp/stromscore-barry-lower/probe
python3 docs/development/4.0/barry-lower-field/run.py /tmp/stromscore-barry-lower/probe --balanced
python3 docs/development/4.0/barry-lower-field/run.py /tmp/stromscore-barry-lower/probe --weighted
python3 docs/development/4.0/barry-lower-field/run.py /tmp/stromscore-barry-lower/probe --pool
python3 docs/development/4.0/barry-lower-field/run.py /tmp/stromscore-barry-lower/probe --stationary
python3 docs/development/4.0/barry-lower-field/candidate.py /tmp/stromscore-barry-candidate
python3 docs/development/4.0/barry-lower-field/analyse.py
python3 docs/development/4.0/barry-lower-field/verify.py /tmp/stromscore-barry-lower/probe /tmp/stromscore-barry-lower/reference /tmp/stromscore-barry-candidate/candidate
```

Bauen und Rendern strikt nacheinander durchführen. Der Renderer prüft zusätzlich, dass sich sein Executable während eines Versuchs nicht ändert. Reproduktion im gespeicherten Referenzcommit `4505009` beziehungsweise mit identischem Source-/data-Baum; spätere Produktänderungen sind keine unveränderte Referenz. Die C++-Buildskripte verwenden `/usr/bin/c++`.

## Aufbau

`build.py` nutzt die vorhandene Friend-Fixture aus `Tests/ExecutionFixtures.py`. Ausschließlich in temporären Kopien werden Barrys Profilansicht und Präferenzen veränderbar gemacht. Eine einzige bestehende Beibehaltungsfunktion erhält für ausdrücklich beschriftete Versuche einen Offline-Eingriff. Der Originalalgorithmus für Katalogzulassung, Materialwahl, harmonischen Eintritt, Rhythmik, Motive, Transport und MIDI wird nicht kopiert oder ersetzt. Die alte Diagnose-Spalte `still` enthält im heutigen Schema konstant 0: Dieser Zustand existiert seit der akzeptierten Öffnung nicht mehr.

Eine separat kompilierte Referenz behält die ursprünglichen Produktionsheader. `candidate.py` erzeugt einen realen, validierten `score_overrides`-/Präferenzvorschlag mit unveränderlichen generierten Daten außerhalb des Produkts. Dessen tatsächliche Ausgabe wird gegen Versuch V9 verglichen. V11 ist die davon getrennte, nicht produktiv aktivierte lokale Bewegungsprobe für gerade einteilige Wendungen.

`variants.json` beschreibt alle redaktionellen Versuchswerte; die zusätzlichen ungeschützten musikalischen Forschungsoriginale werden nicht verändert. H36/H22 erscheinen in der vollständigen Präferenzliste mit ihren unveränderten 1,3; **nur vier Faktoren ändern sich** in V9.

Roharchive enthalten die vollständigen tatsächlich ausgegebenen Noten-/CC-Ereignisse `E` und beobachteten musikalischen Zustände `S`. `renders*.json.gz` enthält pro Fall alle ausgewerteten Kennzahlen und den Ereignisfingerprint. `SUMMARY.csv` fasst Mediane getrennt nach Szenario/Z zusammen. Initiale Verteilungsraster sind getrennt von laufenden Renderings: Initiale Vielfalt beweist keine Live-Reaktion.

Die einteilige Eigenschaft im V11-Versuch ist exakt `W().n == 1`. Eine mehrslotige Bassfigur unter gleichbleibenden Akkordtonklassen wird deshalb nicht fälschlich als reaktionsloser Einzelklang umbehandelt. Nur echte XY-Änderung aktiviert den Eingriff; innerhalb 0–35 % gilt .8, zwischen 35 und 50 % wird zur bisherigen .5 interpoliert. Kein Eingriff bei Z-Bewegung allein, bei anderen Profilen oder im Standlauf. Dies ist ein zu beurteilender Versuch, keine neue allgemeine Engine-Regel.

Die höchste Bewegungsvariante V8 (.9 für alle Wendungen im lokalen Bereich) ist ein negativer Gegenversuch. Keine Versuchskonstante ist als wissenschaftlich optimale Einstellung oder als starre Noten-/Wechselquote zu interpretieren.
