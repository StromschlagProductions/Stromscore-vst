# 07 · Das X-MAS-XY-Feld

![XY-Feld](abbildungen/xy_feld_xmas.png)

## Bedienlogik (verbindlich)

- **X** = Färbung von dunkel bis hell.
- **Y** = Intensität von ruhig bis dramatisch.
- **UNRUHE** ist unabhängig davon.

Harmoniesysteme sind nicht an Feldabschnitte gebunden. Diatonisch, modal und chromatisch-mediantisch kommen jeweils dunkel und hell vor (Tabelle unten).

## Landschaft

Die 17 Regionen sind Beschriftungen mit einem Zentrum, keine Zonen. Gespielt werden Modelle als **Anziehungspunkte**. Empfohlene Gewichtung (Umsetzung durch Codex):

`w_i = exp(−d_i² / (2 σ_i²))`

σ_i folgt aus der lokalen Dichte: dichte Bereiche reagieren feiner, dünne großzügiger.

**Keine Haltesperren, keine Totzonen, keine Materialschwellen.** Jede Feldposition hat eine nicht leere Gewichtsmenge. Hysterese oder Glättung sind Sache der vorhandenen Engine und werden hier nicht zusätzlich gefordert.

| Region | Name | Zentrum X/Y | Ausdruck | Modelle (★ = Erststand) |
|---|---|---|---|---|
| W01 | Schneestille | 0,08 / 0,05 | stille Winterlandschaft, Leere | H01★, H02, H03★ |
| W02 | Einsame Laterne | 0,27 / 0,11 | Einsamkeit, winterliche Melancholie | H04★, H05★, H06★ |
| W03 | Magische Nacht | 0,46 / 0,08 | magische Nacht, schwebende Winteratmosphäre | H07★, H08★, H09 |
| W04 | Schneefeld im Mondlicht | 0,63 / 0,08 | Staunen, kindliche Neugier, Schneefall | H10★, H11, H12★, H13 |
| W05 | Kerzenlicht | 0,83 / 0,06 | Geborgenheit, Kerzenlicht | H14★, H15★, H16, H17★, H18★ |
| W06 | Kaminzimmer | 0,90 / 0,22 | Kindheitserinnerung, Nostalgie, Wärme | H19★, H20 |
| W07 | Wintermärchen | 0,18 / 0,32 | geheimnisvolles Wintermärchen, unterschwellige Spannung | H21★, H22★, H23 |
| W08 | Spukhaus | 0,28 / 0,50 | Schleichen, Spuk mit Augenzwinkern | H24★, H25★, H26 |
| W09 | Weihnachtszauber | 0,50 / 0,40 | Weihnachtszauber, märchenhafte Entwicklung | H27★, H28★, H29★ |
| W10 | Bittersüße Erinnerung | 0,64 / 0,24 | Nostalgie, bittersüße Sehnsucht | H31★, H32★, H33 |
| W11 | Vorfreude | 0,85 / 0,42 | Familienidylle, Vorfreude | H30, H34★, H35★ |
| W12 | Scherzo | 0,74 / 0,58 | humorvolle Verspieltheit, Trubel | H36★, H37 |
| W13 | Wintersturm | 0,10 / 0,82 | Sturm, Gefahr | H38★, H39, H40 |
| W14 | Abenteuer | 0,32 / 0,72 | kindliches Abenteuer, Verfolgung | H41★, H42★ |
| W15 | Wunder und Wende | 0,52 / 0,85 | Aufregung, emotionale Wende, Weihnachtswunder | H43★, H44★, H45 |
| W16 | Heimkehr | 0,68 / 0,70 | emotionale Heimkehr, Versöhnung | H46★, H47★ |
| W17 | Festlichkeit | 0,88 / 0,88 | Festlichkeit, große Auflösung | H48★, H49★, H50 |

## Verteilung

- Modelle: **50** · davon Y < 0,10: **10** · Y < 0,20: **18** · unten links (X < 0,33, Y < 0,33): **8** · obere Zone (Y ≥ 0,66): **13**
- mittlerer Abstand zum nächsten Modell im Band Y < 0,20: **0,07**
- Feldabdeckung (21×21 Prüfpunkte, max, Gewicht ≥ 0,3): **99,5 %**, ≥ 0,5: **96,1 %**
- leere 5×5-Zellen: **0**
- Erststand (Priorität 1): **35** Modelle in allen **17** Regionen, **13** unter Y 0,20

### Modelle je Rasterzelle

|  | X 0–0,2 | X 0,2–0,4 | X 0,4–0,6 | X 0,6–0,8 | X 0,8–1 |
|---|---|---|---|---|---|
| Y 0,80–1,00 | 1 | 1 | 1 | 2 | 2 |
| Y 0,60–0,80 | 1 | 1 | 1 | 3 | 1 |
| Y 0,40–0,60 | 1 | 2 | 2 | 1 | 2 |
| Y 0,20–0,40 | 2 | 1 | 2 | 2 | 3 |
| Y 0,00–0,20 | 3 | 3 | 4 | 6 | 2 |

### Harmoniesysteme über X

| Harmoniesystem | X-Spanne | Anzahl |
|---|---|---|
| modal | 0,06–0,86 | 7 |
| diatonisch | 0,10–0,96 | 33 |
| chromatisch-mediantisch | 0,12–0,76 | 8 |
| chromatisch-dissonant | 0,04–0,04 | 1 |
| hybrid | 0,64–0,64 | 1 |

*Chromatisch-dissonant ist ein Spannungsbereich, kein Farbsystem. Helle Bedrohung entsteht über UNRUHE (bedrohte Zwillinge) auf hellen Modellen.*

## Bewertung des Ausgangsvorschlags

| Bereich (Vorschlag) | Umsetzung | Präzisierung |
|---|---|---|
| unten links: Winterlandschaft, Einsamkeit, Melancholie | W01 Schneestille, W02 Einsame Laterne | Stille (terzlos, Pedal) und Melancholie (Moll, Klischee-Linie) sind getrennt |
| unten Mitte: magische Nacht | W03 Magische Nacht, W04 Schneefeld im Mondlicht | Mitte ist doppelt besetzt: Nacht-Magie (Medianten über Pedal) und kindliches Staunen (Spieluhr, °7-Funkeln) |
| unten rechts: Geborgenheit, Kerzenlicht | W05 Kerzenlicht, W06 Kaminzimmer | Kerzenlicht = stehende Tonika mit Farbstimme; Kaminzimmer = Tin-Pan-Alley-Bewegung |
| Mitte links: Wintermärchen, Spannung | W07 Wintermärchen, W08 Spukhaus | Spuk mit Augenzwinkern (Pizzicato, Celesta) liegt etwas höher als das Märchen |
| Mitte: Weihnachtszauber | W09 Weihnachtszauber, W10 Bittersüße Erinnerung | Erinnerung (bittersüß) unterhalb, Zauber (Walzer, Medianten) darüber |
| Mitte rechts: Familienidylle, Vorfreude | W11 Vorfreude, W12 Scherzo | Vorfreude (steigender Bass) und Trubel (Staccato-Scherzo) getrennt |
| oben links: Wintersturm, Gefahr | W13 Wintersturm | — |
| oben Mitte: Aufregung, Wende, Wunder | W14 Abenteuer, W15 Wunder und Wende, W16 Heimkehr | Heimkehr liegt leicht rechts unterhalb, weil Rührung dramatisch, aber nicht laut ist |
| oben rechts: Festlichkeit | W17 Festlichkeit | — |

## Kleine Bewegungen im Bereich Y 0–20 %

1. **Dichte:** 18 Modelle liegen unter Y 0,20, 10 davon unter 0,10; der nächste Nachbar ist im Mittel nur etwa 0,07 entfernt.
2. **Texturkurven:** Die ruhigen Profile blenden Tupfer, Solostimme, Metallfarben und Arpeggio ab Y 0,01–0,10 ein, als Dichte und nicht als Schalter.
3. **Bewegte Ruhe:** Kein ruhiges Modell ist ein stehender Akkord. Jedes ändert pro harmonischem Feld eine Farbstimme (Sexte, Septime, None, Terz) über liegendem Pedal.
