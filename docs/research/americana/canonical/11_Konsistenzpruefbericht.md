# 11 · Musikalischer Konsistenzprüfbericht CINEMATIC AMERICANA

Drei Prüfstufen: (1) die Prüfung im Generator während der Erzeugung (dieser Bericht), (2) die **unabhängige Exportprüfung** `pruefe_export.py`, die nur die exportierten JSON-, CSV- und MIDI-Dateien liest und alles neu berechnet (Bericht 11b), (3) der **Mutationstest** `mutationstest.py`, der absichtlich fehlerhafte Kopien des Pakets erzeugt und nachweist, dass die Exportprüfung jeden eingebauten Fehler meldet (Bericht 11c).

## Generatorprüfung: Fehler 0 · Warnungen 0 · Hinweise 5

| Schwere | Bereich | ID | Befund |
|---|---|---|---|
| HINWEIS | Stimmführung | H02 | Übergang 4→1: Sprung 7 HT in ruhigem Modell |
| HINWEIS | Stimmführung | H21 | Übergang 8→1: Sprung 7 HT in ruhigem Modell |
| HINWEIS | Morphing | AF02 | Zustandsdauer kürzer als kleinster harmonischer Rhythmus (8) |
| HINWEIS | Morphing | AF04 | Zustandsdauer kürzer als kleinster harmonischer Rhythmus (4) |
| HINWEIS | Morphing | AF22 | Zustandsdauer kürzer als kleinster harmonischer Rhythmus (8) |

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
| Szenen | jede Szene nutzt ein laut Zeitprüfung verträgliches Motiv an einer verträglichen Taktposition; A/B mit identischer Struktur |
| MIDI | keine überlappenden Anschläge gleicher Note je Kanal; gehaltene Gemeinsamtöne in Morph-Beispielen gebunden |
| Verweise | Rhythmus-, Motiv-, Profil- und Modellverweise existieren |

## Verwandte Modellpaare (gemeinsame Akkorde, aber eigenständige Folge)

| Modell A | Modell B | Akkordmengen (Jaccard) | Übergänge (Jaccard) |
|---|---|---|---|
| H15 Brief von zuhause | H41 Erinnerung an den Sommer | 0.67 | 0.2 |
| H22 Veranda am Abend | H26 Barfuß im Gras | 0.83 | 0.22 |
| H23 Schaukelstuhl | H42 Würde | 0.67 | 0.12 |
| H23 Schaukelstuhl | H64 Heimkehr | 0.67 | 0.38 |
| H23 Schaukelstuhl | H66 Licht im Fenster | 0.67 | 0.31 |
| H26 Barfuß im Gras | H35 Auf der Landstraße | 0.62 | 0.27 |
| H35 Auf der Landstraße | H70 Hymne der Ebene | 0.75 | 0.21 |
| H42 Würde | H43 Der Veteran | 0.67 | 0.06 |
| H42 Würde | H46 Zwei Freunde | 0.62 | 0.13 |
| H42 Würde | H70 Hymne der Ebene | 0.67 | 0.2 |
| H61 Überwindung | H66 Licht im Fenster | 0.67 | 0.14 |
| H66 Licht im Fenster | H67 Staunende Ankunft | 0.6 | 0.33 |

Kritische Paare (Akkordmengen ≥ 0,75 **und** Übergänge ≥ 0,4): **0**.

## Entscheidungen gegenüber Grundlagenbericht und X-MAS-Paket

| Thema | Umsetzung im AMERICANA-Material |
|---|---|
| Symmetrische Akkorde | aug/o7 kanonisch (Grundton = Bass); o7 und ø7 getrennt; gleiche Tonmenge wird nie als Wechsel gezählt |
| Quarten- und Polyakkorde | neu: Q3/Q4 (Grundton = tiefster Quartton) und POLY (zwei Dreiklänge); Tonmengen werden in der Exportprüfung aus den Bestandteilen nachgerechnet |
| Voicing-Drift | leichter Registerzug (pull 0,35) im Voicing-Generator verhindert, dass sich Oberstimmen über eine Periode wegschieben |
| Gemeinsame Töne in Hörbeispielen | werden in Harmonik- und Morph-MIDIs gebunden; die Exportprüfung kontrolliert das in jeder Morph-Datei |
| Überlappende Anschläge | MIDI-Schreiber verhindert Überlappungen gleicher Tonhöhe je Kanal; die Exportprüfung liest alle MIDI-Dateien mit eigenem Parser |
| A/B für UNRUHE | identische Rollen, Einsätze, Dauern und Velocitys; je Rolle nur ein Rhythmusmodell |
| Westernrhythmik | nur punktuell (Prärie-Galopp, Stufe B); Grundmaterial im 4/4 ohne Country-Backbeat |
| Ähnlichkeitsprüfung | nur offline (Risikomuster), keine Echtzeit-Negativliste |

## Nicht geprüft

- **Keine Hörabnahme.** Die MIDI-Hörproben wurden erzeugt, aber nicht von Menschen angehört. Alle Wirkungsbeschreibungen sind musiktheoretisch begründet, nicht empirisch geprüft.
- **Kein Vergleich mit Originalpartituren** (nicht zugänglich); nur Risikomuster und interne Unterscheidbarkeit.
- **Gewichtungen, σ, Texturkurven, UNRUHE-Bänder** sind Empfehlungen und nicht im Spielbetrieb kalibriert.
- **Tonfunktionen NX, Q, T, A*±1** werden in den Hörproben nach den hier dokumentierten Regeln realisiert; die Engine kann eigene Regeln anwenden.
