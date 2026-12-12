# Veröffentlichung 4.2 – gesicherter Arbeitsstand

Produkt unverändert38851cb; Anwenderabnahme dokumentiert. Release-Texte und README vorbereitet. Screenshots-Workflow49025367713 erfolgreich: sieben echte4.2-Bilder ohne DEV, Hell und Dunkel visuell geprüft und auf main übernommen.

Die vollständige Abnahme läuft auf main, Vorbereitungscommit511255b8f7fd494ea8cc04fd737e76e62a02cece: Windows49025869412 und Linux49025869414. Noch keine Veröffentlichung, kein v4.2-Tag. Der endgültige Release-Commit folgt erst nach erfolgreichen Prüfungen. Main enthält inzwischen ausschließlich zusätzliche Screenshot-/Release-Dokumentcommits bei identischen geprüften Produkt-/Testeingaben. Siehe PROVENANCE.json.

Die vorhandene Windows-Veröffentlichungssperre wird für die Wiederverwendung einer vollständigen Linux-Abnahme nach ausschließlich Release-Dokumentänderungen präzisiert. Nur erfolgreiche main-Läufe mit allen elf erforderlichen Jobs (Build, acht disjunkte Sanitizer-Shards, Release- und ASan/UBSan-Prozessor) zählen. Ein fehlgeschlagener aktueller Lauf wird nicht durch ältere Erfolge übergangen. Nur eng benannte Release-Texte, Nachweise und Oberflächenbilder dürfen gegenüber der geprüften Revision abweichen; Source, Daten, Tests, Werkzeuge, Logos, CMake, Version und CI-Definitionen müssen identisch bleiben. Diese Release-Infrastruktur ändert keinen Produktcode und lässt keine Prüfung aus. Gezielte Positiv-/Negativtests in check-release-gate.cjs.

Vor Veröffentlichung alle regulären Ergebnisse prüfen, Release-Commit erstellen, Veröffentlichung ausführen, öffentliches ZIP/Prüfsumme überprüfen und vorherige Releases gegen PREVIOUS_RELEASES.json vergleichen. Keine Homepage-/Bundle-Arbeit.

Zwischenstand: Linux Processor Release vollständig55/55bestanden,0fehlgeschlagen/übersprungen. Heruntergeladenes Ergebnisartefakt16639101940 gegen API-SHA256 und ZIP-CRC geprüft; linux-processor-release.zip dauerhaft sichern. Alle übrigen regulären Jobs laufen noch, keine erfolgreiche Gesamtabnahme oder Veröffentlichung behauptet.
