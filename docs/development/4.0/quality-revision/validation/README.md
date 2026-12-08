# Prüfungen und Provenienz

Der geprüfte Runtime-Stand ist **600748d**. SOURCE-/Datenbäume und Vergleichsbinaries sind in PROVENANCE.json dokumentiert. Die spätere Dokumentation und Prüfwerkzeuge erzeugen keine neue Plugin-Runtime.

- local-final.xml/log: 19/19 gezielte lokale CTest-Gruppen bestanden. Die system-out-Abschnitte enthalten die tatsächlichen Produktions- und Prozessorergebnisse einschließlich Live-/Exportvergleichen, nicht nur den äußeren CTest-Status.
- asan-final.log: gemeinsamer Regressionsgegenversuch unter AddressSanitizer und UndefinedBehaviorSanitizer, mit Leakprüfung und Abbruch beim ersten Befund. Keine Befunde.
- authorized-pedal.log: read-only Diagnose des weiterklingenden A in HS-H09; layerAnchor mit explizitem highPedal 43 + Transposition 2. Kein pauschales Ignorieren fremder Tonklassen.
- context-regression.txt eine Ebene höher: ursprünglicher falscher Zielkontext rot, korrigierter Vertrag grün.
- processor-first/core-first und INTERMEDIATE.md: historische Fehlläufe mit konkreter Ursache und nachfolgender Korrektur. Keine nachträgliche Umdeutung zu erfolgreichen Prüfläufen.

Die Diagnosematrix verwendet einen Allokationswächter um jeden Generator-Prozessaufruf. Die physische MIDI-Bilanz wird zusätzlich geprüft. Das ersetzt keine akustische Hörabnahme und keine Garantie für jede denkbare Drittanbieter-Instrumentenkonfiguration.

Eine frühere Diagnose verwendete locate ohne gültigen Settings-Kontext. Ihre Harmoniesnapshots sind kein gültiger Nachweis für Produktfehler. Neu berechnete before/final-Daten und die expliziten Pedallizenzen sind maßgeblich; die tatsächlichen alten MIDI-Ereignisse wurden durch die Diagnosekorrektur nicht verändert.

Abschließende Testhärtung: Der Variationsindex im 3/8-ARP-Test wird aus step/240 gebildet. Bei bloßem step%2 wäre wegen des geraden Schrittzuwachses die Parität konstant geblieben. Der korrigierte Test durchläuft tatsächlich wechselnde Y-/Z-Werte innerhalb jeder Figur und besteht erneut unter ASan/UBSan (asan-final-gesture.log). Das ist eine Testkorrektur nach dem eingefrorenen Windows-Build-Commit, keine Runtime-Änderung.
