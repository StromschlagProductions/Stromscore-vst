# Auftrag 14 – Hörmaterial aus der unveränderten Produktionsengine

**Kein neuer Entwicklungsstand und keine implementierte Übergangskorrektur.** Diese MIDI-Dateien machen die aktuelle Ausgabe von `47ac36e` vergleichbar hörbar. Sie ersetzen keine musikalische Anwenderabnahme. Aufgabe 13 wurde vom Anwender grundsätzlich positiv abgenommen; dieser Stand bleibt unverändert.

## Wiedergabe in Studio One

1. MIDI-Datei in ein leeres Projekt importieren, Tempo **100 BPM**, **4/4** übernehmen. Jede Datei enthält 24 Takte, also **57,6 Sekunden**.
2. Rollen auf dieselben externen Instrumente und Einstellungen routen. Standard: LF=Kanal1, KF=2, LB=3, KB=4, AR=5, TU=6, **ST=7 fester Effekttrigger**, GS=8, HM=9. ST nicht als transponierbare Akkordspur behandeln. MIDI60 wird hier C4 genannt; die DAW kann dieselbe Nummer anders beschriften.
3. CC1/CC11 sind enthalten. Nur mit passenden Library-Zuordnungen verwenden. Für A/B dieselben Patches, Kanalbereiche, Hüllkurven und Pegel erhalten. Kein Audio liegt bei.
4. Der erste Wunschwechsel liegt bei **10,5 Sekunden** (q17,5; Takt5, zwischen zweitem/drittem Schlag). Weitere Wünsche sind MIDI-Marker. Figuren beginnen bereits vorher; nicht erst ab dem Marker abspielen.
5. Im PDF `TRANSITION_TIMELINES.pdf` zeigt Orange die Anforderungen, Magenta den beobachteten Materialwechsel. Der letzte Stop am Dateiende ist kein zu bewertender Übergang.

## Auswahl

| Datei | Hörfrage | Beobachteter erster Wechsel |
|---|---|---|
| c00-g0 | Kleine Neutral-Bewegung, geeignete Idee darf erhalten bleiben | erste folgende Harmonieänderung 19,2s; nicht zwingend kausal durch Bewegung |
| c01-g0 | Neutral, deutlicher Stimmungswechsel | 10,8s |
| c02-g0 | Dark Synth: ruhige Lage → nervöses Ostinato | Bass und erste Harmonieänderung 10,8s; gemeinsame LF/LB-Töne bleiben liegen |
| c05-g0 | Morricone: gemeinsame Oberstimmen über Harmoniegrenze | 10,8s; LF E4/A5 bleiben ohne Neuanschlag |
| c06-g0 | CUSTOM melancholischer Barry → Herrmann | 19,2s; LF A4 wird neu angeschlagen |
| c06-g3 | Dasselbe bei Wechsel „4 Takte“ | **ereignisgleich mit c06-g0**; kein kosmetischer Hörvergleich |
| c06-g0-swing | Derselbe CUSTOM-Fall mit Swing0,4 | 19,2s |
| c06-g0-melody | Derselbe CUSTOM-Fall mit Hauptmelodie EIN | 14,4s; andere tatsächlich begonnene Vordergrund-/Schichteinheiten |
| c07-g0 | CUSTOM ruhiger Williams → bewegter Goldsmith | 14,4s |
| c08-g0 | CUSTOM getragene Spielart → Dark Synth | 14,4s; LF ist dort unmittelbar vor/nach Übernahme schon stumm |
| c09-g0 | CUSTOM dramatischer Williams → ruhiger Neutral | 14,4s |
| c10-g0 | Identische gespeicherte Spielart an zwei Adressen | keine Identitätsumschaltung, positive Kontinuitätskontrolle |
| c11-g0 | Schnelle Rückbewegungen A/B | letzter Wunsch bei12,6s, Ziel bei14,4s |
| c12-g0 | HARMONIE HALTEN | kein CUSTOM-Wechsel, beabsichtigt |
| c13-g0 | Zurücknahme vor Übernahme | ursprüngliche Identität bleibt; kein veraltetes Ziel wird nachgeholt |
| c17-g0 | Drei Regionen Neutral/Herrmann/Williams | letzter Wunsch Williams bei12,6s, Ziel bei14,4s |

Alle Namen beziehen sich auf die tatsächlich aufgenommenen Materialidentitäten, nicht auf erzwungene Katalogpositionen. Nicht jede Rolle muss bei jeder Identität spielen. Hauptmelodie ist außer im ausdrücklich benannten Beispiel AUS. DICHTE=100%, keine Szene, kein Aufbau, keine Fahrt, unbegrenzte Engine-Wiedergabe; der Forschungsclip wird nach24Takten gestoppt.

## Wichtige technische Grenze

Die Dateien enthalten echte Generator-Ereignisse, werden aber durch den Forschungshelfer in Standard-MIDI geschrieben, **nicht** durch einen erneuten Test des Plugin-MIDI-Exporters. Grundlage ist die vollständige Sample-Ereignisspur in `RAW_TRACES.zip`. SMF-Auflösung960PPQ; bei100BPM höchstens0,5Tick Rundung je Zeitposition (0,3125ms). Interne Zustandsaufnahmen sind blockweise; bei den hier verwendeten480Samples höchstens10ms Beobachtungsunsicherheit außerhalb ausgerichteter Grenzen. Die MIDI-Notenzeiten selbst haben Sample-Auflösung.

Bitte Übergangskontinuität, nachvollziehbaren Zielcharakter und den Platz für Sprache bewerten, nicht möglichst wenige Neuanschläge oder möglichst kurze Pausen allein. Orchestrale und elektronische Instrumentierungen können dieselben MIDI-Daten unterschiedlich verbinden.
