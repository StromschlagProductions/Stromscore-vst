# Ergänzung aus dem praktischen Anwenderfeedback

- Den identifizierten GUI-Fehler bei ALTERNATIVE und ZURÜCK beheben. Die Statusaktualisierung gehört in die laufende GUI-Aktualisierung, nicht in setDrumView().
- Die vorhandene Überschrift SPIELART als kompakte Statusanzeige verwenden. Kein zusätzlicher Platzbedarf, keine neuen Textfelder. TAKT und SWING bleiben unverändert.
- ABWECHSLUNG und die nummerierte Experten-Variation sollen nach erfolgreicher musikalischer Ablösung vollständig aus der Benutzeroberfläche verschwinden. Keine weitere versteckte Bedienebene als Dauerlösung.
- Den frei werdenden Platz von ABWECHSLUNG für den späteren PRÄSENZ-Regler reservieren. Diesen noch nicht implementieren.
- Das zentrale Ziel bleibt die automatische Erschließung der musikalischen Vielfalt beim normalen XYZ-Fahren, ohne weitere Bedienhandlungen.
- Den konkreten Anwenderfall Neutral, Abwechslung 8 %, Hauptmelodie deaktiviert berücksichtigen.
- Alle Korrekturen in den regulären Abschluss von Auftrag 06A integrieren. Kein separater Zwischenbuild.

## Anschließende Klarstellung des Anwenders

Die genannten 8 % ABWECHSLUNG waren ein zufälliger Momentanwert und keine musikalische Präferenz oder Zielvorgabe. Bitte keinerlei Optimierung auf diesen Einzelwert vornehmen. Ziel ist eine eigenständige, musikalisch überzeugende Entscheidungslogik, die den Abwechslungsregler überflüssig macht. Keine weiteren Sonderuntersuchungen zu 8 %.

Umsetzung: Keine Policy- oder Runtime-Anpassung an 8 %. Bereits abgeschlossene zwölf Renderings nur als Einzelbeobachtung archiviert; weitere Motiveinstellungen, Sondertests und zusätzliche Einzelwertmessungen beendet. Die Hauptanalyse bewertet mehrere Zustände und Verläufe; Abwechslung bleibt noch eine bekannte Grenze des funktionierenden Zwischenstands, nicht die Zielarchitektur.
