# Gezielte musikalische Restfehleranalyse – 4.1

Ausgangspunkt: unveränderter Build a235868, Source identisch zum gesicherten 4.1-Stand e23ce2fb. Goldreferenz 600748dc9e5523583a2e1b0a39c8902a7665eb14.

Auftrag: Ursachen und musikalische Auswirkungen der verbliebenen 271 physischen Null-Gates (bisher nach MIDI-Kanal 260 GS/11 HM gezählt) und veraltete Testerwartungen untersuchen. Lokale Lösungsvorschläge mit Nutzen, Risiken und U01-Ausschlusskriterien. Keine Implementierung einer Korrektur, kein Plugin-Build, keine Source-/GUI-/Katalog-/Teständerung.

Wiederverwendete Grundlage: `docs/development/4.1/musical-painter/REMAINING_NULL_GATES.json`, die 202 betroffenen tatsächlichen Prozessoraufnahmen aus 1.649 Fällen, private Ursachenproben und ursprüngliche Tests. Neue Instrumentierung findet ausschließlich in privaten eingefrorenen Headerkopien eines eigenständigen Offline-Diagnoseprogramms statt. Dessen Noten werden gegen die bereits vorhandenen tatsächlichen Prozessoraufnahmen geprüft. Kein geändertes Plugin wird gebaut.

Branch: `research/musical-painter-4.1-null-gates`. Produkt-/Referenzbranches bleiben unverändert. Untersuchung abgeschlossen. Keine Produktkorrektur implementiert.


- [Vollständiger Ergebnisbericht](REPORT.md).
- [Veraltete Testerwartungen: Begründung und Kontrollfälle](TEST_EXPECTATIONS.md).
- [Alle271 Ereignisse als CSV](FINDINGS.csv), [vollständige Einzelbefunde](FINDINGS.json), [Zusammenfassung](SUMMARY.json).
- [Konkrete Lösungsvorschläge mit Nutzen und Risiko](SOLUTION_OPTIONS.json).
- [Reproduktion, Werkzeuge und Beweisgrenzen](REPRODUCE.md).

**202/202 geordnete Notenströme entsprechen den vorhandenen tatsächlichen Prozessoraufnahmen.** 248 GS-Ersatzartikulationen enden durch die bestehende Dialogentscheidung;23 weitere (12 GS/11 HM) durch abschaltende Rollenaktivierung. Die271 Vorkommen sind vollständig kausal zugeordnet. Eine sichere pauschale Reparatur wird daraus nicht behauptet.

Die fünf untersuchten alten Oracle-Probleme verwechseln neue Aufführung und bekannte absolute Zielposition.272 zusätzliche bekannte Seek-Kontrollen je Referenz stimmen exakt; Beobachtungen von600748d und a235868 sind identisch. Ursprüngliche Tests unverändert, keine künstliche grüne Gesamtsuite.

U01 bleibt Ausschlusskriterium. Produktbranches, Source/Data/GUI/Tests, Version und vorhandener Windows-Build bleiben unangetastet. Kein Plugin-Build, Release oder neues Feature.


## Anschluss: begrenzter N02-Versuch

[Abschluss des separaten Experiments](followup/N02_EXPERIMENT.md): Der lokale Kandidat wurde wegen veränderter späterer Barry-CC-Kurven und zusätzlicher Reihenfolgeabweichungen **verworfen**. Nur der abgelehnte Patch und seine Nachweise sind archiviert; Produkt-Source und bestehender4.1-Build bleiben unverändert. Die freigegebene reine Testpflege liegt auf dem separaten Maintenance-Branch, nicht in diesem Laufzeitexperiment.
