# 07 · Das AMERICANA-XY-Feld

**X** steht für die Färbung (dunkel → hell), **Y** für die Intensität (sehr ruhig → maximal dramatisch). **UNRUHE** wirkt unabhängig davon (09). Die zwanzig Regionen dienen der dramaturgischen Orientierung und bilden **keine** starren Grenzen. Jedes Modell hat eine eigene Koordinate und einen eigenen Einflussradius σ.

![XY-Feld](abbildungen/xy_feld_americana.png)

## Regionen

{{REGIONEN}}

## Kennzahlen

{{STATISTIK}}

## Verteilung im 5×5-Raster (Anzahl Modelle)

{{RASTER}}

## Harmoniesysteme über X

{{SYSTEME}}

Kein Harmoniesystem ist an einen X-Bereich gebunden:
- Chromatische Medianten erscheinen dunkel (hexatonischer Pol in der unheimlichen Kleinstadt, Moll-Medianten im Verlust) **und** hell (Überwindung, Licht im Fenster).
- Modale Modelle reichen von der verlassenen Farm bis zum Sommernachmittag.

## Unterer Feldbereich (Y < 0,20)

Gerade bei niedriger Intensität soll sich die Musik bewegen, ohne laut zu werden. Deshalb:
- {{N_Y20}} Modelle liegen unter Y 0,20, {{N_Y10}} unter Y 0,10.
- Sie unterscheiden sich in System und Farbe: terzlose Quinten, Quartenklänge, Polyakkorde, Lamento, Pedal-Medianten, Grusin-Septnonfarben, Klischee-Linien, Folk-Plagal, Pentatonik.
- Viele untere Modelle entwickeln sich über **Farbwechsel einzelner Stimmen** statt über Akkordwechsel (z. B. {{IDN:weite_praerie}}, {{IDN:kornfeld_wind}}, {{IDN:abendlicht_fluss}}). Dadurch bleibt der untere Bereich beweglich.

## Gewichtungsvorschlag (unverbindlich)

w_i = exp(−d_i² / (2 σ_i²)). σ_i ergibt sich aus dem Abstand zum dritten Nachbarn und ist begrenzt auf 0,06–0,16. Die vorhandene STROMSCORE-Auswahlarchitektur hat Vorrang. Die Werte stehen in `daten/xy_feld_americana.json`.
