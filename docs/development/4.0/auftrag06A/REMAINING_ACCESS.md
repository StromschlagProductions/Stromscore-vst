# Noch nicht vollständig abgelöste Auswahlabhängigkeiten

Stand des 06A-Produkts `1182adf`. Dies ist eine konkrete Grenze des Zwischenstands, keine erfolgreiche Reglerablösung und keine neue Implementierung.

| Verbraucher | Gegenwärtige Bedeutung | Noch notwendige fachliche Ablösung |
|---|---|---|
| `ScoreEngine.h::keepRatio`, `Generator::candidates`, `DevelopmentAdapter.h::developmentPick` | ABWECHSLUNG bestimmt weiterhin die relative harmonische XYZ-Zulassung. Die neue Verwendungsgeschichte wirkt erst danach. | Eigenständige musikalische Entscheidung für passende Auswahlbreite und Kontinuität. Keine feste Ersatzkonstante oder pauschale Poolvergrößerung. |
| `ScoreEngine.h::autoEntry`, `updateScene` | Szeneneinstieg und dazugehöriger Cache-Schlüssel benutzen neben dem Szenenwurf weiterhin Variation. | Geeigneten Einstieg als eigenen musikalischen Kontext wählen; explizite Einstiegswahl und Aufbau schützen. |
| `ScoreEngine.h::padVoicing` | In geeigneter automatischer Pop/Rock-Fläche bestimmt der bisherige Wert noch die Phase des vorhandenen Besetzungs-/Weitenzyklus. | Besetzung, Registerweite und Farbidentität eigenständig unterscheiden und sinnvoll wählen; keine bisherige Besetzungsart verlieren. |
| `ScoreEngine.h::counterTarget` | Lokale Akkordton-Stimmführung benutzt den alten Wert zur deterministischen Auflösung ähnlich guter Zieltonbewertungen. | Von Materialauswahl unabhängige Kontur-/Stimmführungsentscheidung, ohne gespeicherte Originale nachträglich zu verändern. |
| `ScoreEngine.h::hookNote` | Der freie Pop/Rock-Hook besitzt weiterhin sechs alte Variationsfiguren; ausdrücklich gebundene Katalog-Hooks haben ihren eigenen vorhandenen Rhythmus. | Alle freien Figuren über passende autonome Materialentscheidung zugänglich machen, motorische und phrasierte Funktionen erhalten. |
| `SequenceAdapter.h::prepareFigureEvent` | Die Operation eines tatsächlichen Tupfer-Echos kann noch von Variation abhängen. | Echooperation anhand tatsächlich gehörten Materials und musikalischer Funktion entscheiden; bestehende Echoidentität und Zeitfenster schützen. |
| `SequenceAdapter.h::renderSequences`, `LayerCycle::active`-Aufrufe | Quellenwahl ist bereits inhaltsbezogen. Manche Schichtaktivitäts-/Pulsphasen verwenden weiterhin alte Variationswerte als stabile Ausführungsschlüssel. | Material, stabile Zellenphase und Schichtentwicklung getrennt zuordnen. Kein willkürliches zeitliches Zurücksetzen laufender Zyklen. |
| `ScoreEngine.h::motifFor` und vorhandene Stimmenzustände | Die erste freie Einführung ist im Auto-Modus bereits quell-/kontextbezogen. Etablierte tatsächlich gespielte Originale bleiben im begrenzten gemeinsamen Katalog geschützt. | Eine später begründete Ablösung oder erneute Einführung braucht musikalische Kriterien. Nicht für Abdeckungszahlen wahllos neue Originale erzeugen. |

Die verbleibenden `s.variation`-Fundstellen sind nicht pauschal fehlende Auto-Anbindungen: `pick()` ist der ausdrücklich erhaltene Diagnosepfad; `motifFor()` und die Auswahl verfasster Motive haben bereits Auto-Zweige. `InterpretationAdapter.h::proposeInterpretation()` benutzt den alten Selektor nur für endliche explizite Vorschläge auf einer isolierten Kopie. Die tatsächliche Übernahme und Ausführung wird unter dem realen Modus erneut geprüft.

Der Zugriff auf gespeicherte Originale, konkrete Musikerlebnisse, Ausführungsphasen und vollständige Spielartidentitäten ist nicht gleichzusetzen. Die Experimente in `MATERIAL_ANALYSIS.md` zeigen verbleibende nicht belegte Zugriffe der bisherigen 16 Expertenvariationen, ohne daraus eine behauptete grundsätzliche Unerreichbarkeit abzuleiten.

Der anschließend erteilte Auftrag 06B wird erst nach erfolgreichem vollständigem Abschluss, Commit und Push von 06A begonnen. Keine Umsetzung von PRÄSENZ, Expression, Merken, Custom oder Remote im Rahmen von 06A.
