# 07 · Das Howard-Shore-XY-Feld (Phase 2)

![XY-Feld](abbildungen/xy_feld.png)

## 1 · Verbindliche Bedienlogik

- **X = Färbung** von dunkel (0) bis hell (1).
- **Y = Intensität** von ruhig (0) bis dramatisch (1).
- **UNRUHE** = unabhängige Instabilität (09). Weder X noch Y erzeugen Dissonanz im Sinne von UNRUHE.

## 2 · Was sich gegenüber Phase 1 ändert

1. **X bestimmt nicht mehr den Harmoniesystemtyp.** Diatonische, modale und chromatisch-mediantische Modelle sind über die ganze Breite verteilt (Tabelle unten). Dunkel wird es durch Moll, Leittonlosigkeit, tiefe Lage, ♭2/♭6, Halbtonreibung; hell durch Dur, ♯4, große Terzen, hohe Lage, Pentatonik.
2. **Keine starren Zonen.** Die 16 Regionen sind Beschriftungen mit einem Zentrum, keine Rechtecke. Gespielt werden **Modelle als Anziehungspunkte** mit eigenem Einflussradius σ.
3. **Unterer Bereich deutlich dichter**: 25 Modelle unter Y 0,20 (Phase 1: 8), davon 14 unter Y 0,10 (Phase 1: 0). Unten links (X < 0,33, Y < 0,33) liegen 15 Modelle.
4. **Obere Bereiche differenziert**: 20 Modelle ab Y 0,66 – Maschine, Übermacht, Konflikt, Heroik und Triumph sind getrennte Charaktere.
5. **Alle Koordinaten geprüft**: Jedes Modell liegt nachweislich in der Nähe seiner Region (Konsistenzbericht).

## 3 · Gewichtung und Spielbarkeit [ABLEITUNG]

Für eine Cursorposition (X, Y) erhält jedes Modell das Gewicht

`w_i = exp( −d_i² / (2 σ_i²) )`, d_i = Abstand zum Modell.

σ_i wird aus der lokalen Dichte berechnet (0,7 × Abstand zum drittnächsten Nachbarn, begrenzt auf 0,06–0,15). Dicht besetzte Bereiche reagieren dadurch feiner, dünn besetzte großzügiger.

Empfohlene Nutzung:

- **Langsame Bewegung:** Das Modell mit dem höchsten Gewicht bleibt aktiv, bis ein anderes Modell es um mehr als 15 % übertrifft (Hysterese). Dann folgt der Wechsel über den vorberechneten Morph-Pivot (08) an der nächsten harmonischen Feldgrenze.
- **Schnelle Bewegung:** Liegt der Cursor innerhalb von 0,25 s mehr als 0,3 Einheiten entfernt, wird direkt gewechselt (regulärer Wechsel an der nächsten Taktgrenze, bei ruhigen Modellen an der nächsten Akkordgrenze). Es entsteht keine Pause.
- **Texturdichte** folgt Y kontinuierlich über das Texturprofil des aktiven Modells (06) – auch ohne Modellwechsel.

## 4 · Warum kleine Bewegungen unten hörbar sind

Drei Mechanismen greifen schon bei ΔY ≈ 0,03–0,05:

1. **Modelldichte:** Im Band Y < 0,2 liegt der nächste Nachbar eines Modells im Mittel nur etwa 0,06 entfernt; eine kleine Bewegung wechselt den Anziehungspunkt.
2. **Texturkurven:** In den ruhigen Profilen (T_still, T_mystisch, T_lyrisch) beginnen Tupfer, Stich und Arpeggio zwischen Y 0,02 und 0,12 einzublenden – als Dichte, nicht als Schalter.
3. **Bewegte ruhige Modelle:** Kein ruhiges Modell ist ein stehender Akkord. Jedes ändert pro Feld mindestens eine Farbstimme (None, Vorhalt, Terz ein/aus, Pedal-Oberstruktur). Die harmonischen Perioden dauern 4–8 Takte.

## 5 · Regionen und Modelle

| Region | Name | Zentrum X/Y | Ausdruck | Modelle |
|---|---|---|---|---|
| L01 | Verlorene Hallen | 0.10/0.07 | Trauer, Ruinen, dunkle Stille, Einsamkeit | H01, H02, H03, H04, H05, H06, H07, H75 |
| L02 | Fremder Wald | 0.33/0.10 | Mystik, Fremdheit, alte Magie | H08, H09, H10, H11, H12, H76 |
| L03 | Mythos-Schwebe | 0.50/0.08 | Geheimnis, Archaik, harmonische Schwebe | H13, H14, H15 |
| L04 | Elbenwehmut | 0.65/0.10 | Sehnsucht, Abschied, geheimnisvolle Schönheit | H16, H17, H18, H19, H20, H21 |
| L05 | Herdfeuer | 0.88/0.09 | Heimat, Geborgenheit, Nostalgie | H22, H23, H24, H25, H26 |
| L06 | Lauernde Schatten | 0.16/0.33 | unterschwellige Bedrohung, Beklemmung, Verführung | H27, H28, H29, H30, H31, H77, H78 |
| L07 | Würde und Klage | 0.36/0.32 | Trauer, archaische Melancholie, Würde | H32, H33, H34, H35, H36 |
| L08 | Weite Lande | 0.60/0.32 | Reise, Natur, Sehnsucht, Erhabenheit | H37, H38, H39, H40 |
| L09 | Aufbruch | 0.84/0.38 | Zuversicht, Wanderschaft, Hymne | H41, H42, H43, H44 |
| L10 | Abgrund | 0.18/0.56 | Bedrohung, Tiefe, Fremdheit in Bewegung | H45, H46, H47, H48 |
| L11 | Entschlossenheit | 0.52/0.56 | Mobilisierung, Opferbereitschaft, Trotz | H49, H50, H51, H52, H53, H79, H80 |
| L12 | Heroische Entwicklung | 0.74/0.66 | Heroik, Wende zum Licht, Gemeinschaft | H54, H55, H56, H57, H58, H59 |
| L13 | Maschine | 0.07/0.82 | Industrie, Krieg, mechanische Gewalt | H60, H61, H62, H63 |
| L14 | Übermacht | 0.26/0.88 | Zerstörung, Verzweiflung, Belagerung | H64, H65, H66, H67 |
| L15 | Konflikt | 0.52/0.85 | Konflikt, Opfer, dramatische Spannung | H68, H69, H70 |
| L16 | Triumph | 0.88/0.88 | Triumph, monumentale Erhabenheit | H71, H72, H73, H74 |

## 6 · Verteilung

- Modelle gesamt: **80**
- davon Y < 0,10: **14** (Phase 1: 0)
- davon Y < 0,20: **25** (Phase 1: 8)
- unten links (X < 0,33, Y < 0,33): **15**
- obere Zone (Y ≥ 0,66): **20**
- leere Zellen im 5×5-Raster: **0**
- Feldabdeckung (Anteil der 21×21 Prüfpunkte mit maximalem Modellgewicht ≥ 0,3): **98.4 %**, mit Gewicht ≥ 0,5: **94.6 %**
- schwächer abgedeckte Prüfpunkte: (1.00/0.35), (0.95/0.40), (1.00/0.40), (1.00/0.45), (1.00/0.50), (0.00/0.55), (1.00/0.55)

### Modelle je Rasterzelle (5 × 5)

|  | X 0,0–0,2 | X 0,2–0,4 | X 0,4–0,6 | X 0,6–0,8 | X 0,8–1,0 |
|---|---|---|---|---|---|
| Y 0.8–1.0 | 2 | 2 | 2 | 1 | 3 |
| Y 0.6–0.8 | 2 | 3 | 2 | 5 | 2 |
| Y 0.4–0.6 | 3 | 3 | 4 | 3 | 2 |
| Y 0.2–0.4 | 2 | 7 | 3 | 2 | 2 |
| Y 0.0–0.2 | 4 | 7 | 6 | 5 | 3 |

### Harmoniesysteme über die X-Achse

| Harmoniesystem | X-Spanne | Anzahl |
|---|---|---|
| modal | 0.04–0.94 | 33 |
| chromatisch-mediantisch | 0.14–0.96 | 13 |
| diatonisch | 0.20–0.96 | 19 |
| chromatisch-dissonant | 0.04–0.26 | 9 |
| hybrid | 0.44–0.70 | 6 |

*Chromatisch-dissonante Modelle bilden einen Spannungsbereich und liegen naturgemäß links. Helle Instabilität entsteht über UNRUHE auf hellen Modellen, nicht über eigene „helle Dissonanzmodelle“. Hybride Modelle (Moll → Dur auf einem Grundton) liegen in der Mitte, weil sie den Übergang selbst darstellen.*

## 7 · Bewertung des Ausgangsvorschlags

Der Ausgangsvorschlag hat sich in der Grundanordnung bestätigt. Präzisiert wurde:

- **Unten Mitte** ist doppelt besetzt: Links liegt die Lórien-Fremdheit (Hijaz, Quarten, Kleinterzen), rechts die Bruchtal-Wehmut (Großterz-Medianten, lydische Lichtung).
- **Mittlere linke Bereiche** trennen lauernde Stille (L06, Y 0,2–0,45) von Bedrohung in Bewegung (L10, Y 0,45–0,65).
- **Oben links** trennt Maschine (Rhythmus, Kleinterz-Hämmern, Quintklänge) von Übermacht (Cluster, Pyramide, Bitonalität).
- **Oben Mitte** (Konflikt/Opfer) ist hybrid: Moll-Material mit Dur-Wendungen – hier sitzt die „Wende“.
- **Rechter Rand bei Y 0,35–0,55** ist am dünnsten abgedeckt (Gewicht 0,13–0,29). Er bleibt bespielbar über die Nachbarn „Aufbruchsfanfare“ und „Ländliches Kreisen“; für eine spätere Erweiterung ist hier ein hell-bewegtes Pastoral-Modell sinnvoll.
