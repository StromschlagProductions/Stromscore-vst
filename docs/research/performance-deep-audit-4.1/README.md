# Performance Deep Audit – unveränderte Runtime a2358685

Separater Research-Branch `research/musical-painter-4.1-performance-deep`. Reine Ursachenanalyse und priorisierte Vorschläge; kein Runtime-Patch, kein Pluginpaket und keine GUI-Änderung. Goldreferenz600748d, Produktbranch e23ce2fb und der geprüfte Windows-Build bleiben unverändert.

Die408 vorhandenen gepaarten Renderings und32 Ausreißerwiederholungen werden wiederverwendet. Neue uninstrumentierte Messungen verwenden die tatsächlich eingefrorene4.1-Prozessorimplementierung. Profiler-/Zählerausgaben werden gesondert behandelt und nicht als Deadline-Zeiten ausgegeben. Keine Zeitmessung parallel zu anderen Rechenjobs.
