# 11b · Unabhängige Exportprüfung

Erzeugt von `werkzeuge/pruefe_export.py`. Das Skript liest ausschließlich die exportierten Dateien in `daten/` (JSON und CSV) sowie alle MIDI-Dateien (eigener Parser) und berechnet Tonmengen, Stimmbewegungen, Gemeinsamtöne, Dauern, Motivverträglichkeit, Querverweise, Verzeichnisabgleich, gehaltene Töne in Morph-Beispielen, A/B-Bedingungen, rhythmische Zwillinge und Textbehauptungen über Töne **neu** – ohne die Erzeugungsmodule zu verwenden.

**Ergebnis: 0 Befunde.**

| Bereich | Anzahl geprüfter Elemente |
|---|---|
| A/B-Vergleiche | 19 |
| Akkorde | 480 |
| Bedrohte Varianten | 6 |
| CSV | 1331 |
| Dauern | 71 |
| IDs | 199 |
| MIDI-Dateien | 275 |
| Morph-Haltetöne (MIDI) | 193 |
| Morphing | 30 |
| Motiv-Modell-Paare | 2201 |
| Motive | 31 |
| Operator-Beispiele | 18 |
| Querverweise | 423 |
| Rhythmische Zwillinge | 11 |
| Rhythmus-Ereignisse | 337 |
| Stimmbewegungen | 480 |
| Tempoempfehlungen | 40 |
| Textbehauptungen | 29 |
| Verzeichnis↔Dateien | 275 |
| XY | 71 |
| Zwillinge | 258 |

## Kennzahlen aus den Exportdateien

- Harmoniemodelle: 71 · Rhythmusmodelle: 40 · Motive: 31 · Morphing-Familien: 30
- Modelle mit Y < 0,20: 27 · leere 5×5-Rasterzellen: 0
- Zwillinge (bedrohte Varianten): 19 Modelle

Keine Befunde: Alle exportierten Daten sind in sich konsistent und stimmen mit der Neuberechnung überein.
