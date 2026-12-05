# Reproduktion des spielbaren Prototyps

Kein Forced-ID-/Offline-Patch. `Tests/BarryMorphTests.cpp` verwendet den unveränderten Produkt-Generator mit normalen Barry-XY-Eingaben. EIN/AUS unterscheidet nur den internen, nicht gespeicherten Testschalter. Produktdefault dieses Experimentalbranches: EIN.

```sh
python Tests/ExecutionFixtures.py /tmp/barry-morph-headers
c++ -std=c++17 -O2 -I/tmp/barry-morph-headers Tests/BarryMorphTests.cpp -o /tmp/barry-morph-tests
/tmp/barry-morph-tests
/tmp/barry-morph-tests map > docs/development/4.0/barry-morph-p1/results/FIELD_MAP.csv
python docs/development/4.0/barry-morph-p1/analyze.py /tmp/barry-morph-tests
```

Das Testfixture öffnet ausschließlich Lesezugriff für Messzustände; keine Laufzeitpfade werden ersetzt. `dump 0|1 <route> 96 <csv>` rendert Begleit-MIDI; alle verwendeten Routen stehen in `LISTENING.txt`. Vorhör-/Export-/APVTS-Beweis: CMake-Test `ProcessorBarryMorph` mit dem tatsächlichen Plugin-Prozessor. Kein C++-Testschalter in der GUI, keine neue Benutzereinstellung.

`ctest -R '^(BarryMorph|BarryRhythmCache|BarryLowerField|TransportSemantics|HarmonicResponsiveness|HarmonyLock|ProcessorBarryMorph)$' --output-on-failure` nach Bau derselben Quellen. Der Windows-Workflow verwendet zusätzlich die bestehenden DEV-Regressionen (48 CTests insgesamt), LIVE-Integration und pluginval Strictness 8, danach die vorhandene ZIP-/AMD64-Paketprüfung. Keine Änderung des Releasepfads.
