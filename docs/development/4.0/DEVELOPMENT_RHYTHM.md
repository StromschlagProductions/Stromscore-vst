# Verbindlicher Entwicklungsrhythmus – STROMSCORE 4.0

Anwenderentscheidung vom 1. Dezember 2026, gültig für den laufenden und alle nachfolgenden Entwicklungsaufträge. Ersetzt frühere Build- und Abschlussvorgaben dieser Aufträge.

Die Umsetzung der geplanten Funktionen hat Vorrang.

- Gezielte lokale Funktions- und Regressionstests der jeweils vorgenommenen Änderungen.
- Sichere Git-Zwischenstände.
- Keine vollständigen Linux-/Windows-/Sanitizer-Prüfzyklen nach jedem einzelnen Entwicklungsauftrag.
- Keine obligatorischen Windows-Testpakete nach jedem Arbeitspaket.
- Keine unnötigen Wiederholungsprüfungen bereits unveränderter Komponenten.

Umfassende Prüfungen und Windows-Testbuilds werden an sinnvollen gemeinsamen Meilensteinen gebündelt und ausdrücklich beauftragt. Musikalische Qualitätsanforderungen, vollständiger Erhalt des musikalischen Vokabulars und technische Sicherheitsanforderungen gelten uneingeschränkt.

06A: Bereits bestandene vollständige Prüfungen und vorhandener Windows-Build bleiben gültige Nachweise. Der erneute Linuxlauf46691604695 hat den finalen Prozessor26/26 regulär+26/26 instrumentiert und zwei Kerngruppen42/42 bestanden; die beiden verbleibenden redundanten Kernvergleiche wurden gemäß neuer Vorgabe beendet. Keine ausgefallenen oder abgebrochenen Tests als bestanden ausgeben. Der unveränderte musikalische Kern ist vollständig durch84/84 Prüfungen aus46683429247 abgedeckt. Details inauftrag06A/QUALIFICATION.json.

Nach Abschlusscommit und Push von06A unmittelbar mit06B fortfahren. Dort gezielt die geänderten Auswahlmechanismen, automatischen Durchgänge, Harmony Lock, GUI/State und musikalischen Erhalt prüfen; kein neuer umfassender CI-/Windows-Zyklus ohne ausdrücklichen Meilensteinauftrag.
