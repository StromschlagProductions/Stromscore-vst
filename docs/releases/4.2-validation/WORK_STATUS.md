# Veröffentlichung 4.2 – gesicherter Arbeitsstand

Produkt unverändert38851cb; Anwenderabnahme dokumentiert. Release-Texte und README vorbereitet. Screenshots-Workflow49025367713 auf release/stromscore-4.2 läuft und erzeugt echte Bilder ohne DEV.

Die vollständige Abnahme startet mit einem normalen Vorbereitungscommit auf main, ausdrücklich noch ohne Veröffentlichungsauftrag. Der endgültige Release-Commit folgt erst nach erfolgreichen Prüfungen.

Die vorhandene Windows-Veröffentlichungssperre wird für die Wiederverwendung einer vollständigen Linux-Abnahme nach ausschließlich Release-Dokumentänderungen präzisiert. Nur erfolgreiche main-Läufe mit allen elf erforderlichen Jobs (Build, acht disjunkte Sanitizer-Shards, Release- und ASan/UBSan-Prozessor) zählen. Ein fehlgeschlagener aktueller Lauf wird nicht durch ältere Erfolge übergangen. Nur eng benannte Release-Texte, Nachweise und Oberflächenbilder dürfen gegenüber der geprüften Revision abweichen; Source, Daten, Tests, Werkzeuge, Logos, CMake, Version und CI-Definitionen müssen identisch bleiben. Diese Release-Infrastruktur ändert keinen Produktcode und lässt keine Prüfung aus. Gezielte Positiv-/Negativtests in check-release-gate.cjs.

Vor Veröffentlichung alle regulären Ergebnisse prüfen, Release-Commit erstellen, Veröffentlichung ausführen, öffentliches ZIP/Prüfsumme überprüfen und vorherige Releases gegen PREVIOUS_RELEASES.json vergleichen. Keine Homepage-/Bundle-Arbeit.
