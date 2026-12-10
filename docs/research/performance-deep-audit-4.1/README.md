# Performance Deep Audit – unveränderte Runtime a2358685

Abgeschlossen auf `research/musical-painter-4.1-performance-deep`.

[Ausführlicher deutschsprachiger Bericht](PERFORMANCE_DEEP_AUDIT.md) mit priorisiertem Maßnahmenplan. Wiederverwendet werden 408 vorhandene gepaarte Renderings und 32 Ausreißerwiederholungen. Neu: 82 uninstrumentierte Läufe mit 3.298.692 Callbacks, 24 Original-Probe-Wiederholungen, 28 getrennte Funktionsprofile und vier vollständige fokussierte Block-Replays und zwei Leerkontrollen mit zusammen zwei Millionen Intervallen ohne Plugin.

Alle Ergebnisse und Werkzeuge dauerhaft gesichert. Keine Runtime-/GUI-Änderung, kein installierbares Pluginpaket, keine Übernahme eines Caches oder einer Optimierung. Seltene hohe Linux-Userzeitspitzen bleiben teilweise ungeklärt; reproduzierbare Start- und Prüfketten sind konkret lokalisiert. Produktbranch e23ce2fb, Goldreferenz600748d und geprüfter Windows-Build bleiben unverändert.

Morphing-Ausführung, Daten-/Rollenwidersprüche und MIDI-Hörbelege werden getrennt auf `research/musical-painter-4.1-morphing-deep` dokumentiert.
