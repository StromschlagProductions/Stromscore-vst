# 11 · Musikalischer Konsistenzprüfbericht

Zwei unabhängige Prüfungen: (1) die Prüfung im Generator während der Erzeugung (dieser Bericht), (2) die **unabhängige Exportprüfung** `pruefe_export.py`, die nur die exportierten JSON-/CSV-Dateien liest und alles neu berechnet (Bericht 11b).

## Generatorprüfung: Fehler 0 · Warnungen 0 · Hinweise 0

| Bereich | Prüfung |
|---|---|
| Akkorde | Tonmenge = Grundton + Qualitätsintervalle; Voicing-Tonklassen = Tonmenge; o7/ø7 getrennt |
| Symmetrische Akkorde | aug/o7 kanonisch mit Grundton = Bass; gleiche Tonmenge wird nie als Wechsel gezählt |
| Bass | Basston = Bass-Tonklasse, tiefste Stimme; bei Pedal = Pedal |
| Tonartanker | jedes Modell enthält Tonika-Grundton oder Tonika-Bass; keine dauerhafte Verschiebung |
| Dauern | Akkorddauern lückenlos, Periode taktgleich |
| Stimmführung | zyklisch optimierte Voicings; Sprünge > 5 HT in ruhigen Modellen werden gemeldet |
| Eigenständigkeit | keine identischen Folgen (auch transponiert/rotiert); verwandte Paare unten |
| Zwillinge | nur Halbtonverschiebungen, Bass unverändert, Gemeinsamtonmenge berechnet |
| Rhythmik | Perioden, Zyklen (Wiederkehr = kgV), Akzentlage je Zeitart (Triolen/6/8), Überlappungen, Funktionscodes |
| Motive | Skala, Stütze, Endungen, Qualitätskonflikte, zeitliche Verträglichkeit mit allen Modellen, Risikomuster |
| Morphing | Start im Quellmodell, Ziel im Zielmodell, Schrittanalyse aus Tonhöhen, Direktsprung, Dauern |
| XY | Region ↔ Koordinate, 5×5-Raster ohne Lücke, Abdeckung, Systemverteilung über X |
| Szenen | jede Szene nutzt ein laut Zeitprüfung verträgliches Motiv an einer verträglichen Taktposition |
| Verweise | Rhythmus-, Motiv-, Profil- und Modellverweise existieren |

## Verwandte Modellpaare (gemeinsame Akkorde, aber eigenständige Folge)

| Modell A | Modell B | Akkordmengen (Jaccard) | Übergänge (Jaccard) |
|---|---|---|---|
| H04 Frostlinie | H24 Schleichende Celesta | 0.67 | 0.43 |
| H12 Aufziehende Spieluhr | H50 Glockenjubel | 0.62 | 0.4 |
| H15 Stilles Zuhause | H17 Moll-Plagal-Seufzer | 0.67 | 0.0 |
| H21 Wintermärchen | H38 Wintersturm | 0.6 | 0.33 |
| H27 Zauberwalzer | H35 Tin-Pan-Wärme | 0.6 | 0.12 |
| H27 Zauberwalzer | H36 Familien-Scherzo | 0.6 | 0.11 |
| H27 Zauberwalzer | H42 Kindliches Abenteuer | 0.6 | 0.14 |
| H34 Schritt ins Licht | H36 Familien-Scherzo | 0.6 | 0.25 |
| H35 Tin-Pan-Wärme | H36 Familien-Scherzo | 0.6 | 0.38 |
| H36 Familien-Scherzo | H49 Carol-Tutti | 0.67 | 0.3 |
| H38 Wintersturm | H41 Nachtzug | 0.6 | 0.0 |
| H38 Wintersturm | H44 Rettung | 0.6 | 0.0 |
| H41 Nachtzug | H44 Rettung | 0.6 | 0.14 |
| H41 Nachtzug | H48 Festliche Ankunft | 0.6 | 0.12 |
| H44 Rettung | H48 Festliche Ankunft | 0.6 | 0.29 |

Kritische Paare (Akkordmengen ≥ 0,75 **und** Übergänge ≥ 0,4): **0**.

## Korrekturen gegenüber dem Grundlagenbericht

| Stelle im Bericht | Problem | Umsetzung im Material |
|---|---|---|
| Klasse 35 „Übermäßige Kette C+–E+–A♭+“ | drei Namen für **dieselbe** Tonmenge; kein harmonischer Wechsel | aug kanonisch (Grundton = Bass); Übermäßiges nur als Farbstufe (K33) und in Zwillingen (5→♯5) |
| Morph-Familie 2 „C+/Ganztonfeld → Cmaj7: C, E bleiben; G♯→G“ | Gemeinsamtonangabe nicht an konkreten Tonhöhen geprüft | XF02 neu berechnet (A♭-Klang + große Septime, alle Töne gehalten, G setzt ein) |
| Morph-Regel 4 „Rhythmen wechseln am nächsten Zyklusbeginn“ | erzwingt Wartezeit | Phasenerhalt: sofortiger Wechsel an der aktuellen Position |
| Klasse 29 „C–D♯°7(C liegt)–C“ | D♯°7 und C°7 sind dieselbe Tonmenge | kanonisch C°7 über C, Funktion ♯ii°7 nur im Text |
| Negativliste in STROMSCORE (Bericht §6, §13) | Echtzeitprüfung nicht gewünscht | nur offline bei der Erzeugung (Risikomuster) |
| Trommeln bei X-MAS bis Y 50 % meiden | pauschale Sperre nicht gewünscht | keine Sperre; Profile setzen Metall in ruhigen Zuständen, Trommeln in Abenteuer/Sturm/Fest |

## Nicht geprüft

- **Keine Hörabnahme.** Die MIDI-Hörproben wurden erzeugt, aber nicht von Menschen angehört. Alle Wirkungsbeschreibungen sind musiktheoretisch begründet, nicht empirisch geprüft.
- **Kein Vergleich mit Originalpartituren** (nicht zugänglich); nur Risikomuster und interne Unterscheidbarkeit.
- **Gewichtungen, σ, Texturkurven, UNRUHE-Bänder** sind Empfehlungen und nicht im Spielbetrieb kalibriert.
- **Tonfunktionen NX, Q, T, A*±1** werden in den Hörproben nach den hier dokumentierten Regeln realisiert; die Engine kann eigene Regeln anwenden.
