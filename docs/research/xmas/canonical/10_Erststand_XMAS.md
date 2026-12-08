# 10 · Priorisierter X-MAS-Erststand (Dezember 2026)

Ziel: ein musikalisch überzeugender erster Hörstand, der alle emotionalen und dramaturgischen Bereiche erschließt – von Schneestille bis Festlichkeit, einschließlich Einsamkeit, Spuk, Sturm und Rettung. Die vollständige Bibliothek bleibt erhalten.

- **35 Harmoniemodelle** (Priorität 1) – alle 17 Regionen abgedeckt, 13 davon unter Y 0,20.
- **27 Rhythmusmodelle**, die diese Modelle direkt verwenden: R01, R02, R03, R04, R05, R06, R08, R09, R11, R13, R14, R15, R17, R18, R19, R22, R23, R26, R27, R28, R29, R30, R31, R32, R34, R35, R36.
- **32 Motive**, die zu mindestens einem Erststand-Modell zeitlich verträglich sind.
- **21 Morphing-Familien** zwischen Erststand-Modellen, darunter alle acht geforderten: XF01, XF02, XF03, XF04, XF07, XF08.
- **9 Texturprofile** und **14 bedrohte Zwillinge** für UNRUHE.

## Modelle nach Region

| Region | Erststand-Modelle | später |
|---|---|---|
| W01 Schneestille | H01 Schneestille, H03 Leere Straße | H02 |
| W02 Einsame Laterne | H04 Frostlinie, H05 Offener Winterschluss, H06 Einsame Laterne | – |
| W03 Magische Nacht | H07 Magische Nacht, H08 Mondglanz | H09 |
| W04 Schneefeld im Mondlicht | H10 Funkelnder Stern, H12 Aufziehende Spieluhr | H11, H13 |
| W05 Kerzenlicht | H14 Kerzenlicht, H15 Stilles Zuhause, H17 Moll-Plagal-Seufzer, H18 Kirchenlicht | H16 |
| W06 Kaminzimmer | H19 Kaminzimmer-Kreis | H20 |
| W07 Wintermärchen | H21 Wintermärchen, H22 Eulenruf | H23 |
| W08 Spukhaus | H24 Schleichende Celesta, H25 Einbrecher-Schleichen | H26 |
| W09 Weihnachtszauber | H27 Zauberwalzer, H28 Glanzschleife, H29 Wunderwende | – |
| W10 Bittersüße Erinnerung | H31 Bittersüßer Stich, H32 Goldene Leinwand | H33 |
| W11 Vorfreude | H34 Schritt ins Licht, H35 Tin-Pan-Wärme | H30 |
| W12 Scherzo | H36 Familien-Scherzo | H37 |
| W13 Wintersturm | H38 Wintersturm | H39, H40 |
| W14 Abenteuer | H41 Nachtzug, H42 Kindliches Abenteuer | – |
| W15 Wunder und Wende | H43 Wunder über der Dominante, H44 Rettung | H45 |
| W16 Heimkehr | H46 Heimkehr, H47 Hymnenbass | – |
| W17 Festlichkeit | H48 Festliche Ankunft, H49 Carol-Tutti | H50 |

## Empfohlene Reihenfolge der Implementierung

1. Harmoniemodelle Priorität 1 mit ihren Voicings und Pedalen (Stufe A).
2. Texturprofile als Dichtekurven je Rolle; Rhythmen der Liste oben.
3. Nachbarschaften und Morph-Familien (vorberechnet).
4. Zwillinge „leicht“ und „stark“ als UNRUHE-Varianten; RISS bleibt unverändert.
5. Motive mit zeitlicher Verträglichkeitsliste; Fragmentierung (O01) bei niedriger Intensität.
6. Danach Priorität 2 und die Stufe-B-Elemente (Zyklen, CMCR-Wende, Mediantketten).

## Hörproben zum Einstieg

Die neun Szenen in `midi/szenen/` kombinieren je ein Modell mit seinen Rhythmen und einem zeitlich verträglichen Motiv; zu jedem Zwillings-Modell gibt es die bedrohte Fassung.

| Profil | Modell | Motiv | Rhythmen | Datei |
|---|---|---|---|---|
| Schneestille | H03 Leere Straße | M27 Einsame Solostimme | R01, R03, R05 | Szene_Schneestille_H03.mid |
| Spieluhr-Nacht | H10 Funkelnder Stern | M01 Schneeflocke | R08, R05 | Szene_Spieluhr-Nacht_H10.mid |
| Kerzenlicht-Klavier | H14 Kerzenlicht | M07 Kerzenlicht-Melodie | R01, R14 | Szene_Kerzenlicht-Klavier_H14.mid |
| Bittersüße Erinnerung | H17 Moll-Plagal-Seufzer | M09 Bittersüße Wendung | R14, R01 | Szene_Bittersuesse_Erinnerung_H17.mid |
| Spukhaus | H25 Einbrecher-Schleichen | M21 Schleichmotiv | R17, R18 | Szene_Spukhaus_H25.mid |
| Walzerzauber | H27 Zauberwalzer | M18 Walzerzauber (3/4-Zyklus) | R22, R08 | Szene_Walzerzauber_H27.mid |
| Familien-Scherzo | H36 Familien-Scherzo | M23 Kichern | R19, R18 | Szene_Familien-Scherzo_H36.mid |
| Lokomotive / Sturm | H38 Wintersturm | M25 Sturmmotiv | R36, R34 | Szene_Lokomotive_Sturm_H38.mid |
| Hymnus-Tutti | H46 Heimkehr | M13 Carol-Zeile | R31, R14 | Szene_Hymnus-Tutti_H46.mid |
