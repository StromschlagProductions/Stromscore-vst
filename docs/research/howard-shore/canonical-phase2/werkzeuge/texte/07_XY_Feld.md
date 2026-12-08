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

{{XY_REGIONEN}}

## 6 · Verteilung

{{XY_STATISTIK}}

### Modelle je Rasterzelle (5 × 5)

{{XY_RASTER}}

### Harmoniesysteme über die X-Achse

{{XY_SYSTEME}}

*Chromatisch-dissonante Modelle bilden einen Spannungsbereich und liegen naturgemäß links. Helle Instabilität entsteht über UNRUHE auf hellen Modellen, nicht über eigene „helle Dissonanzmodelle“. Hybride Modelle (Moll → Dur auf einem Grundton) liegen in der Mitte, weil sie den Übergang selbst darstellen.*

## 7 · Bewertung des Ausgangsvorschlags

Der Ausgangsvorschlag hat sich in der Grundanordnung bestätigt. Präzisiert wurde:

- **Unten Mitte** ist doppelt besetzt: Links liegt die Lórien-Fremdheit (Hijaz, Quarten, Kleinterzen), rechts die Bruchtal-Wehmut (Großterz-Medianten, lydische Lichtung).
- **Mittlere linke Bereiche** trennen lauernde Stille (L06, Y 0,2–0,45) von Bedrohung in Bewegung (L10, Y 0,45–0,65).
- **Oben links** trennt Maschine (Rhythmus, Kleinterz-Hämmern, Quintklänge) von Übermacht (Cluster, Pyramide, Bitonalität).
- **Oben Mitte** (Konflikt/Opfer) ist hybrid: Moll-Material mit Dur-Wendungen – hier sitzt die „Wende“.
- **Rechter Rand bei Y 0,35–0,55** ist am dünnsten abgedeckt (Gewicht 0,13–0,29). Er bleibt bespielbar über die Nachbarn „Aufbruchsfanfare“ und „Ländliches Kreisen“; für eine spätere Erweiterung ist hier ein hell-bewegtes Pastoral-Modell sinnvoll.
