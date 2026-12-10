# Gezielte musikalische Restfehleranalyse – 4.1

Ausgangspunkt: unveränderter Build a235868, Source identisch zum gesicherten 4.1-Stand e23ce2fb. Goldreferenz 600748dc9e5523583a2e1b0a39c8902a7665eb14.

Auftrag: Ursachen und musikalische Auswirkungen der verbliebenen 271 physischen Null-Gates (bisher nach MIDI-Kanal 260 GS/11 HM gezählt) und veraltete Testerwartungen untersuchen. Lokale Lösungsvorschläge mit Nutzen, Risiken und U01-Ausschlusskriterien. Keine Implementierung einer Korrektur, kein Plugin-Build, keine Source-/GUI-/Katalog-/Teständerung.

Wiederverwendete Grundlage: `docs/development/4.1/musical-painter/REMAINING_NULL_GATES.json`, die 202 betroffenen tatsächlichen Prozessoraufnahmen aus 1.649 Fällen, private Ursachenproben und ursprüngliche Tests. Neue Instrumentierung findet ausschließlich in privaten eingefrorenen Headerkopien eines eigenständigen Offline-Diagnoseprogramms statt. Dessen Noten werden gegen die bereits vorhandenen tatsächlichen Prozessoraufnahmen geprüft. Kein geändertes Plugin wird gebaut.

Branch: `research/musical-painter-4.1-null-gates`. Produkt-/Referenzbranches bleiben unverändert. Untersuchung läuft.
