# 11b · Unabhängige Exportprüfung

Erzeugt von `werkzeuge/pruefe_export.py`. Das Skript liest ausschließlich die exportierten Dateien in `daten/` (JSON und CSV) und berechnet Tonmengen, Stimmbewegungen, Gemeinsamtöne, Dauern, Motivverträglichkeit und Querverweise **neu** – ohne die Erzeugungsmodule zu verwenden.

**Ergebnis: 0 Befunde.**

| Bereich | Anzahl geprüfter Elemente |
|---|---|
| Akkorde | 243 |
| CSV | 1056 |
| Dauern | 50 |
| IDs | 170 |
| Morphing | 26 |
| Motiv-Modell-Paare | 1600 |
| Motive | 32 |
| Querverweise | 302 |
| Rhythmus-Ereignisse | 369 |
| Stimmbewegungen | 243 |
| XY | 50 |
| Zwillinge | 158 |

## Kennzahlen aus den Exportdateien

- Harmoniemodelle: 50 · Rhythmusmodelle: 37 · Motive: 32 · Morphing-Familien: 26
- Modelle mit Y < 0,20: 18 · leere 5×5-Rasterzellen: 0
- Zwillinge (bedrohte Varianten): 16 Modelle

Keine Befunde: Alle exportierten Daten sind in sich konsistent und stimmen mit der Neuberechnung überein.
